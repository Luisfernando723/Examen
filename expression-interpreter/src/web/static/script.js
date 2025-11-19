/* ========================================
   JAVASCRIPT - Script Principal
   ======================================== */

// Estado global
const state = {
    expression: '',
    result: null,
    ast: null
};

// Elementos del DOM
const elements = {
    expression: document.getElementById('expression'),
    evaluateBtn: document.getElementById('evaluateBtn'),
    resultContainer: document.getElementById('resultContainer'),
    errorContainer: document.getElementById('errorContainer'),
    variablesList: document.getElementById('variablesList'),
    varName: document.getElementById('varName'),
    varValue: document.getElementById('varValue'),
    setVarBtn: document.getElementById('setVarBtn'),
    functionsList: document.getElementById('functionsList'),
    refreshFunctionsBtn: document.getElementById('refreshFunctionsBtn'),
    astTextContainer: document.getElementById('astTextContainer'),
    astDotContainer: document.getElementById('astDotContainer'),
    pluginsList: document.getElementById('pluginsList'),
    refreshPluginsBtn: document.getElementById('refreshPluginsBtn')
};

// Event Listeners
document.addEventListener('DOMContentLoaded', () => {
    elements.expression.focus();
    loadFunctions();
    loadVariables();
    loadPlugins();
    
    // Enter en input
    elements.expression.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') evaluate();
    });
    
    elements.expression.addEventListener('input', (e) => {
        state.expression = e.target.value;
    });
    
    elements.evaluateBtn.addEventListener('click', evaluate);
    elements.refreshFunctionsBtn.addEventListener('click', loadFunctions);
    elements.setVarBtn.addEventListener('click', setVariable);
    elements.refreshPluginsBtn.addEventListener('click', loadPlugins);
    
    // Tabs
    document.querySelectorAll('.tab-button').forEach(btn => {
        btn.addEventListener('click', switchTab);
    });
});

// ========================================
// API CALLS
// ========================================

async function evaluate() {
    const expression = elements.expression.value.trim();
    
    if (!expression) {
        showError('Introduce una expresión');
        return;
    }
    
    try {
        // Evalúa expresión
        const response = await fetch('/api/evaluate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ expression })
        });
        
        const data = await response.json();
        
        if (!data.success) {
            showError(data.error || 'Error en evaluación');
            return;
        }
        
        showResult(data.result);
        
        // Obtiene AST
        const astResponse = await fetch('/api/ast', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ expression })
        });
        
        const astData = await astResponse.json();
        if (astData.success) {
            displayAST(astData.ast_text, astData.ast_dot);
        }
        
    } catch (error) {
        showError('Error de conexión: ' + error.message);
    }
}

async function loadFunctions() {
    try {
        const response = await fetch('/api/functions');
        const data = await response.json();
        
        if (!data.functions || data.functions.length === 0) {
            elements.functionsList.innerHTML = '<p class="placeholder">Sin funciones disponibles</p>';
            return;
        }
        
        const html = data.functions
            .map(func => `
                <div class="list-item">
                    <span class="list-item-name">${func}</span>
                </div>
            `)
            .join('');
        
        elements.functionsList.innerHTML = html;
    } catch (error) {
        elements.functionsList.innerHTML = '<p class="placeholder">Error cargando funciones</p>';
    }
}

async function loadVariables() {
    try {
        const response = await fetch('/api/variables');
        const data = await response.json();
        
        if (!data.variables || Object.keys(data.variables).length === 0) {
            elements.variablesList.innerHTML = '<p class="placeholder">Sin variables personalizadas</p>';
            return;
        }
        
        const html = Object.entries(data.variables)
            .map(([name, value]) => `
                <div class="list-item">
                    <span class="list-item-name">${name}</span>
                    <span class="list-item-value">${formatValue(value)}</span>
                </div>
            `)
            .join('');
        
        elements.variablesList.innerHTML = html;
    } catch (error) {
        elements.variablesList.innerHTML = '<p class="placeholder">Error cargando variables</p>';
    }
}

async function setVariable() {
    const name = elements.varName.value.trim();
    const value = parseFloat(elements.varValue.value);
    
    if (!name) {
        showError('Nombre de variable requerido');
        return;
    }
    
    if (isNaN(value)) {
        showError('Valor numérico requerido');
        return;
    }
    
    try {
        const response = await fetch('/api/variable', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name, value })
        });
        
        const data = await response.json();
        
        if (data.success) {
            elements.varName.value = '';
            elements.varValue.value = '';
            loadVariables();
        } else {
            showError(data.error || 'Error asignando variable');
        }
    } catch (error) {
        showError('Error: ' + error.message);
    }
}

async function loadPlugins() {
    try {
        const response = await fetch('/api/plugins');
        const data = await response.json();
        
        if (!data.plugins || data.plugins.length === 0) {
            elements.pluginsList.innerHTML = '<p class="placeholder">Sin plugins cargados</p>';
            return;
        }
        
        const html = data.plugins
            .map(plugin => `
                <div class="list-item">
                    <div>
                        <div class="list-item-name">${plugin.name}</div>
                        <div class="list-item-value" style="font-size: 0.9em; margin-top: 4px;">
                            ${plugin.description}
                        </div>
                    </div>
                    <span class="list-item-badge">v${plugin.version}</span>
                </div>
            `)
            .join('');
        
        elements.pluginsList.innerHTML = html;
    } catch (error) {
        elements.pluginsList.innerHTML = '<p class="placeholder">Error cargando plugins</p>';
    }
}

// ========================================
// FUNCIONES AUXILIARES
// ========================================

function showResult(result) {
    elements.errorContainer.style.display = 'none';
    state.result = result;
    
    const resultText = typeof result === 'number' 
        ? (Number.isInteger(result) ? result : result.toFixed(10))
        : result;
    
    elements.resultContainer.innerHTML = `<div class="result-value">${resultText}</div>`;
}

function showError(message) {
    elements.resultContainer.innerHTML = '<p class="placeholder">Error en evaluación</p>';
    elements.errorContainer.textContent = '❌ ' + message;
    elements.errorContainer.style.display = 'block';
}

function formatValue(value) {
    if (typeof value === 'number') {
        return Number.isInteger(value) 
            ? value 
            : parseFloat(value.toFixed(10));
    }
    return value;
}

function displayAST(astText, astDot) {
    elements.astTextContainer.textContent = astText;
    elements.astDotContainer.textContent = astDot;
}

function switchTab(e) {
    const tabName = e.target.dataset.tab;
    
    // Desactiva todos los botones y contenido
    document.querySelectorAll('.tab-button').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });
    
    // Activa el seleccionado
    e.target.classList.add('active');
    document.getElementById(tabName).classList.add('active');
}

console.log('✅ Expression Interpreter cargado correctamente');
