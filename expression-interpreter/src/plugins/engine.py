"""
Expression Interpreter Engine
Motor principal del intérprete con soporte de plugins.
"""

from typing import Dict, Callable, Any
from ..interpreter import Tokenizer, Parser, Evaluator
from ..interpreter.visualizer import ASTVisualizer
from . import PluginManager, PluginBase


class InterpreterEngine:
    """Motor principal del intérprete"""
    
    def __init__(self):
        self.evaluator = Evaluator()
        self.visualizer = ASTVisualizer()
        self.plugin_manager = PluginManager()
    
    def load_plugin(self, plugin: PluginBase) -> bool:
        """Carga un plugin y registra sus funciones"""
        if self.plugin_manager.load_plugin(plugin):
            # Registra funciones en el evaluador
            for name, func in plugin.get_functions().items():
                self.evaluator.register_function(name, func)
            return True
        return False
    
    def unload_plugin(self, name: str) -> bool:
        """Descarga un plugin"""
        return self.plugin_manager.unload_plugin(name)
    
    def register_function(self, name: str, func: Callable):
        """Registra una función personalizada"""
        self.evaluator.register_function(name, func)
    
    def set_variable(self, name: str, value: Any):
        """Asigna una variable"""
        self.evaluator.set_variable(name, value)
    
    def evaluate(self, expression: str) -> Any:
        """Evalúa una expresión"""
        try:
            tokenizer = Tokenizer(expression)
            tokens = tokenizer.tokenize()
            parser = Parser(tokens)
            ast = parser.parse()
            result = self.evaluator.evaluate(ast)
            return result
        except Exception as e:
            raise RuntimeError(f"Evaluation error: {str(e)}")
    
    def get_ast(self, expression: str):
        """Obtiene el AST de una expresión sin evaluarla"""
        try:
            tokenizer = Tokenizer(expression)
            tokens = tokenizer.tokenize()
            parser = Parser(tokens)
            ast = parser.parse()
            return ast
        except Exception as e:
            raise RuntimeError(f"Parse error: {str(e)}")
    
    def visualize_ast(self, expression: str) -> str:
        """Obtiene la visualización textual del AST"""
        ast = self.get_ast(expression)
        return self.visualizer.visualize(ast)
    
    def get_ast_dot(self, expression: str) -> str:
        """Obtiene la representación DOT del AST"""
        ast = self.get_ast(expression)
        return self.visualizer.to_dot(ast)
    
    def get_available_functions(self) -> list:
        """Lista todas las funciones disponibles"""
        return sorted(self.evaluator.functions.keys())
    
    def get_variables(self) -> Dict[str, Any]:
        """Obtiene todas las variables"""
        return self.evaluator.variables.copy()
    
    def clear(self):
        """Limpia variables y contexto"""
        self.evaluator.clear_variables()
    
    def get_plugins(self) -> Dict[str, PluginBase]:
        """Obtiene plugins cargados"""
        return self.plugin_manager.plugins.copy()
