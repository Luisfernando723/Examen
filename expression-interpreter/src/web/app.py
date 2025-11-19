"""
Flask Web Application - Interfaz web del intérprete
Proporciona una interfaz gráfica moderna y reactiva.
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import os
import sys
import json

# Añade directorio de src al path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.plugins.engine import InterpreterEngine
from src.plugins import TrigonometryPlugin, StatisticsPlugin, LogarithmicPlugin


app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)

# Inicializa el motor
engine = InterpreterEngine()

# Carga plugins por defecto
engine.load_plugin(TrigonometryPlugin())
engine.load_plugin(StatisticsPlugin())
engine.load_plugin(LogarithmicPlugin())


@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')


@app.route('/api/evaluate', methods=['POST'])
def evaluate():
    """Evalúa una expresión"""
    try:
        data = request.get_json()
        expression = data.get('expression', '')
        
        if not expression:
            return jsonify({'error': 'Empty expression'}), 400
        
        result = engine.evaluate(expression)
        
        return jsonify({
            'success': True,
            'result': result,
            'expression': expression
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/api/ast', methods=['POST'])
def get_ast():
    """Obtiene el AST de una expresión"""
    try:
        data = request.get_json()
        expression = data.get('expression', '')
        
        if not expression:
            return jsonify({'error': 'Empty expression'}), 400
        
        ast_text = engine.visualize_ast(expression)
        ast_dot = engine.get_ast_dot(expression)
        
        return jsonify({
            'success': True,
            'ast_text': ast_text,
            'ast_dot': ast_dot,
            'expression': expression
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/api/functions', methods=['GET'])
def get_functions():
    """Lista todas las funciones disponibles"""
    functions = engine.get_available_functions()
    return jsonify({
        'functions': functions,
        'count': len(functions)
    })


@app.route('/api/variables', methods=['GET'])
def get_variables():
    """Obtiene todas las variables"""
    variables = engine.get_variables()
    return jsonify({
        'variables': variables
    })


@app.route('/api/variable', methods=['POST'])
def set_variable():
    """Establece una variable"""
    try:
        data = request.get_json()
        name = data.get('name', '')
        value = data.get('value', 0)
        
        if not name:
            return jsonify({'error': 'Variable name required'}), 400
        
        engine.set_variable(name, value)
        
        return jsonify({
            'success': True,
            'name': name,
            'value': value
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/api/plugins', methods=['GET'])
def get_plugins():
    """Lista plugins cargados"""
    plugins = engine.get_plugins()
    plugin_list = [
        {
            'name': p.name,
            'version': p.version,
            'description': p.description
        }
        for p in plugins.values()
    ]
    return jsonify({
        'plugins': plugin_list,
        'count': len(plugin_list)
    })


@app.route('/api/clear', methods=['POST'])
def clear():
    """Limpia variables"""
    engine.clear()
    return jsonify({'success': True})


@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
