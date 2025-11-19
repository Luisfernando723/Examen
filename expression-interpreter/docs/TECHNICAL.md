# 📚 Documentación Técnica - Intérprete Extensible de Expresiones

## 📋 Tabla de Contenidos

1. [Introducción](#introducción)
2. [Arquitectura](#arquitectura)
3. [Componentes Principales](#componentes-principales)
4. [Guía de Uso](#guía-de-uso)
5. [API Reference](#api-reference)
6. [Sistema de Plugins](#sistema-de-plugins)
7. [Ejemplos Avanzados](#ejemplos-avanzados)
8. [Rendimiento](#rendimiento)
9. [Troubleshooting](#troubleshooting)

---

## Introducción

El **Intérprete Extensible de Expresiones** es una herramienta modular para evaluar expresiones matemáticas y lógicas con soporte para:

- ✅ Operadores aritméticos (+, -, *, /, ^, %)
- ✅ Operadores lógicos (and, or, not)
- ✅ Comparadores (==, !=, <, >, <=, >=)
- ✅ Funciones matemáticas predefinidas (sin, cos, sqrt, log, etc.)
- ✅ Funciones personalizadas
- ✅ Sistema extensible de plugins
- ✅ Visualización del árbol sintáctico (AST)
- ✅ Interfaz web interactiva

---

## Arquitectura

### Diagrama de Capas

```
┌─────────────────────────────────┐
│      Web Interface (Flask)       │
│     HTML/CSS/JavaScript          │
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│   InterpreterEngine (Motor)      │
│  - Plugin Management             │
│  - Function Registry             │
│  - Variable Context              │
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│  Core Interpreter Components     │
│  1. Tokenizer (Lexer)            │
│  2. Parser (Syntax Analysis)     │
│  3. Evaluator (AST Evaluation)   │
│  4. Visualizer (AST Display)     │
└─────────────────────────────────┘
```

### Flujo de Evaluación

```
Expresión String
     ↓
┌────────────────┐
│   TOKENIZER    │  → Análisis léxico
│   (Lexer)      │    [Token] → ["2", "+", "3"]
└────────────────┘
     ↓
┌────────────────┐
│    PARSER      │  → Análisis sintáctico
│  (Syntax)      │    [Token] → AST
└────────────────┘
          │
          ├──→ VISUALIZER: Mostrar árbol (opcional)
          │
          ↓
┌────────────────┐
│   EVALUATOR    │  → Evaluación recursiva
│  (Semantic)    │    AST → Resultado
└────────────────┘
     ↓
   RESULTADO FINAL (5)
```

---

## Componentes Principales

### 1. Tokenizer (`src/interpreter/tokenizer.py`)

Convierte una cadena en tokens.

**Características:**
- Reconoce números (enteros y flotantes)
- Identifica operadores y palabras clave
- Manejo de errores con posición (línea:columna)
- Soporte para comentarios (puede extenderse)

**Ejemplo:**
```python
from src.interpreter.tokenizer import Tokenizer

tokenizer = Tokenizer("sin(pi/2) + 1")
tokens = tokenizer.tokenize()
# Produce: [Token(IDENTIFIER, 'sin'), Token(LPAREN, '('), ...]
```

### 2. Parser (`src/interpreter/parser.py`)

Análisis sintáctico con **precedencia de operadores**.

**Precedencia (de menor a mayor):**
1. OR (||)
2. AND (&&)
3. Comparadores (==, !=, <, >, <=, >=)
4. Suma/Resta (+, -)
5. Multiplicación/División/Módulo (*, /, %)
6. Potencia (^, **)  [Asociatividad derecha]
7. Unarios (-, not)
8. Primarios (números, variables, paréntesis)

**Ejemplo:**
```python
from src.interpreter.parser import parse

ast = parse("2 + 3 * 4")
# AST: BinOp('+', Number(2), BinOp('*', Number(3), Number(4)))
```

### 3. Evaluator (`src/interpreter/evaluator.py`)

Evalúa recursivamente el AST con soporte de contexto (variables y funciones).

**Características:**
- Evaluación recursiva del AST
- Gestión de variables
- Registro de funciones personalizadas
- Manejo de errores semánticos

**Ejemplo:**
```python
from src.interpreter.evaluator import Evaluator

evaluator = Evaluator()
ast = parse("sin(0) + cos(pi)")
result = evaluator.evaluate(ast)  # -1.0
```

### 4. Visualizer (`src/interpreter/visualizer.py`)

Muestra el AST en formatos textual y DOT.

**Formatos soportados:**
- **Textual**: Árbol anidado con indentación
- **DOT**: Formato Graphviz para visualización gráfica

**Ejemplo:**
```python
from src.interpreter.visualizer import ASTVisualizer

visualizer = ASTVisualizer()
text = visualizer.visualize(ast)
dot = visualizer.to_dot(ast)
```

---

## Guía de Uso

### Instalación

```bash
cd expression-interpreter
pip install -r requirements.txt
```

### Ejecución Web

```bash
python src/web/app.py
```

Accede a `http://localhost:5000`

### Uso Programático

```python
from src.plugins.engine import InterpreterEngine

# Crear motor
engine = InterpreterEngine()

# Evaluar expresión
result = engine.evaluate("2 + 3 * sin(pi/4)")
print(result)  # 4.121...

# Establecer variables
engine.set_variable("x", 5)
result = engine.evaluate("x ** 2")
print(result)  # 25

# Registrar función personalizada
engine.register_function("cube", lambda x: x ** 3)
result = engine.evaluate("cube(2)")
print(result)  # 8

# Visualizar AST
print(engine.visualize_ast("2 + 3"))
```

---

## API Reference

### InterpreterEngine

```python
class InterpreterEngine:
    def evaluate(expression: str) -> Any
    def get_ast(expression: str) -> Program
    def visualize_ast(expression: str) -> str
    def get_ast_dot(expression: str) -> str
    def register_function(name: str, func: Callable) -> None
    def set_variable(name: str, value: Any) -> None
    def load_plugin(plugin: PluginBase) -> bool
    def unload_plugin(name: str) -> bool
    def get_available_functions() -> list
    def get_variables() -> dict
    def get_plugins() -> dict
    def clear() -> None
```

### Funciones Predefinidas

#### Trigonometricas
- `sin(x)`, `cos(x)`, `tan(x)`
- `asin(x)`, `acos(x)`, `atan(x)`
- `sinh(x)`, `cosh(x)`, `tanh(x)`

#### Exponenciales y Logaritmos
- `exp(x)`, `log(x)`, `log10(x)`, `log2(x)`

#### Raíces y Potencias
- `sqrt(x)`, `cbrt(x)`, `pow(x, y)`

#### Redondeo
- `floor(x)`, `ceil(x)`, `round(x)`

#### Múltiples Argumentos
- `max(...)`, `min(...)`, `sum(...)`

#### Constantes
- `pi`: π ≈ 3.14159...
- `e`: e ≈ 2.71828...
- `inf`: Infinito

### Operadores

| Operador | Descripción | Ejemplo |
|----------|-------------|---------|
| + | Suma | `2 + 3` → 5 |
| - | Resta | `5 - 2` → 3 |
| * | Multiplicación | `3 * 4` → 12 |
| / | División | `10 / 2` → 5.0 |
| ^ o ** | Potencia | `2 ** 3` → 8 |
| % | Módulo | `10 % 3` → 1 |
| == | Igual | `5 == 5` → 1 |
| != | Distinto | `5 != 3` → 1 |
| < | Menor | `3 < 5` → 1 |
| > | Mayor | `5 > 3` → 1 |
| <= | Menor o igual | `3 <= 3` → 1 |
| >= | Mayor o igual | `5 >= 3` → 1 |
| and | AND lógico | `1 and 1` → 1 |
| or | OR lógico | `0 or 1` → 1 |
| not | NOT lógico | `not 0` → 1 |

---

## Sistema de Plugins

### Crear Plugin Personalizado

```python
from src.plugins import PluginBase
from typing import Dict, Callable

class MiPlugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "MiPlugin"
        self.version = "1.0.0"
        self.description = "Mi descripción"
    
    def get_functions(self) -> Dict[str, Callable]:
        return {
            'mifunc': lambda x: x * 2,
            'cuadrado': lambda x: x ** 2,
        }
    
    def on_load(self):
        print(f"Plugin {self.name} cargado")
    
    def on_unload(self):
        print(f"Plugin {self.name} descargado")

# Usar plugin
from src.plugins.engine import InterpreterEngine

engine = InterpreterEngine()
engine.load_plugin(MiPlugin())
result = engine.evaluate("mifunc(5)")  # 10
```

### Plugins Incluidos

#### TrigonometryPlugin
Funciones trigonométricas extendidas:
- `sec(x)`, `csc(x)`, `cot(x)`
- `deg2rad(x)`, `rad2deg(x)`

#### StatisticsPlugin
Funciones estadísticas:
- `mean(...)`, `median(...)`
- `sum(...)`, `product(...)`

#### LogarithmicPlugin
Funciones logarítmicas:
- `ln(x)`, `log(x, base)`
- `antilog(x, base)`

---

## Ejemplos Avanzados

### Ejemplo 1: Cálculos Científicos

```python
engine = InterpreterEngine()

# Fórmula cuadrática
engine.set_variable("a", 1)
engine.set_variable("b", -5)
engine.set_variable("c", 6)

discriminante = engine.evaluate("b**2 - 4*a*c")
x1 = engine.evaluate("(-b + sqrt(b**2 - 4*a*c)) / (2*a)")
x2 = engine.evaluate("(-b - sqrt(b**2 - 4*a*c)) / (2*a)")

print(f"x1 = {x1}, x2 = {x2}")  # x1 = 3, x2 = 2
```

### Ejemplo 2: Expresiones Lógicas Complejas

```python
engine = InterpreterEngine()

result = engine.evaluate("(5 > 3) and (10 < 20)")  # 1
result = engine.evaluate("not (x == 5) or (y > 10)" )
        # Requiere x, y definidas
```

### Ejemplo 3: Funciones Personalizadas Complejas

```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

engine.register_function("fib", fibonacci)
result = engine.evaluate("fib(10)")  # 55
```

### Ejemplo 4: Visualización del AST

```python
engine = InterpreterEngine()

# Ver árbol textual
print(engine.visualize_ast("sin(x) + cos(y) * 2"))

# Ver en formato DOT (para Graphviz)
dot = engine.get_ast_dot("2 + 3 * 4")
# Guardar como imagen
with open("ast.dot", "w") as f:
    f.write(dot)
# Convertir: dot -Tpng ast.dot -o ast.png
```

---

## Rendimiento

### Benchmarks (Aproximados)

| Expresión | Tiempo (ms) |
|-----------|------------|
| `2 + 3` | 0.1 |
| `sin(pi/4) + cos(pi/3)` | 0.3 |
| `sqrt(16) ** 2` | 0.2 |
| `max(1,2,3,4,5,6,7,8,9,10)` | 0.1 |

### Optimizaciones

- **Tokenización**: O(n) donde n = longitud de la expresión
- **Parsing**: O(n) con precedencia
- **Evaluación**: O(nodos del AST)
- **Sin compilación** a bytecode (interpretación directa)

### Limitaciones Conocidas

- No hay optimización de ejecución
- Recursión infinita no detectada
- Límite de profundidad de recursión de Python

---

## REST API (Web)

### POST /api/evaluate

Evalúa una expresión.

**Request:**
```json
{
  "expression": "2 + 3 * 4"
}
```

**Response:**
```json
{
  "success": true,
  "result": 14,
  "expression": "2 + 3 * 4"
}
```

### POST /api/ast

Obtiene el AST de una expresión.

**Request:**
```json
{
  "expression": "2 + 3"
}
```

**Response:**
```json
{
  "success": true,
  "ast_text": "Program\n  BinOp('+')\n    Number(2)\n    Number(3)",
  "ast_dot": "digraph AST { ... }"
}
```

### GET /api/functions

Lista todas las funciones disponibles.

**Response:**
```json
{
  "functions": ["sin", "cos", "tan", "sqrt", "log", ...],
  "count": 30
}
```

### GET /api/variables

Obtiene variables actuales.

**Response:**
```json
{
  "variables": {
    "pi": 3.14159...,
    "e": 2.71828...,
    "x": 5
  }
}
```

### POST /api/variable

Establece una variable.

**Request:**
```json
{
  "name": "x",
  "value": 42
}
```

### GET /api/plugins

Lista plugins cargados.

**Response:**
```json
{
  "plugins": [
    {
      "name": "TrigonometryPlugin",
      "version": "1.0.0",
      "description": "Extended trigonometric functions"
    }
  ],
  "count": 3
}
```

---

## Troubleshooting

### Problema: "Undefined variable: x"

**Solución:** Establece la variable antes de usarla:
```python
engine.set_variable("x", 5)
result = engine.evaluate("x + 2")
```

### Problema: "Division by zero"

**Solución:** Verifica que no haya divisiones entre cero:
```python
# Incorrecto
engine.evaluate("1/0")  # Error

# Correcto
engine.evaluate("1/(2-2)")  # Mejor manejo
```

### Problema: "Undefined function: myfunc"

**Solución:** Registra la función primero:
```python
engine.register_function("myfunc", lambda x: x * 2)
result = engine.evaluate("myfunc(5)")
```

### Problema: AST muy profundo

**Solución:** Simplifica la expresión o aumenta el límite de recursión:
```python
import sys
sys.setrecursionlimit(10000)
```

---

## Contribuciones y Extensiones

Para crear nuevas extensiones:

1. **Plugin Nuevo**: Hereda de `PluginBase`
2. **Función Nueva**: Usa `engine.register_function()`
3. **Operador Nuevo**: Modifica `parser.py` y `evaluator.py`

---

## Licencia

MIT License - Libre para uso educativo y comercial.

---

**Última actualización:** Noviembre 2025
