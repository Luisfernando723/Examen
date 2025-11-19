"""
Evaluador - Evalúa el árbol sintáctico abstracto
Calcula resultados y soporta funciones personalizadas.
"""

import math
from typing import Dict, Callable, Any, List
from .ast_nodes import *


class EvaluationError(Exception):
    """Error durante la evaluación"""
    pass


class Evaluator:
    """
    Evaluador del AST con soporte para funciones personalizadas.
    Mantiene contexto de variables y funciones.
    """
    
    def __init__(self):
        self.variables: Dict[str, Any] = {}
        self.functions: Dict[str, Callable] = {}
        self._register_builtin_functions()
    
    def _register_builtin_functions(self):
        """Registra funciones matemáticas predefinidas"""
        # Trigonometricas
        self.register_function('sin', lambda x: math.sin(x))
        self.register_function('cos', lambda x: math.cos(x))
        self.register_function('tan', lambda x: math.tan(x))
        self.register_function('asin', lambda x: math.asin(x))
        self.register_function('acos', lambda x: math.acos(x))
        self.register_function('atan', lambda x: math.atan(x))
        
        # Hiperbólicas
        self.register_function('sinh', lambda x: math.sinh(x))
        self.register_function('cosh', lambda x: math.cosh(x))
        self.register_function('tanh', lambda x: math.tanh(x))
        
        # Exponenciales y logaritmos
        self.register_function('exp', lambda x: math.exp(x))
        self.register_function('log', lambda x: math.log(x))
        self.register_function('log10', lambda x: math.log10(x))
        self.register_function('log2', lambda x: math.log2(x))
        
        # Raíces y potencias
        self.register_function('sqrt', lambda x: math.sqrt(x))
        self.register_function('cbrt', lambda x: x ** (1/3))
        self.register_function('abs', lambda x: abs(x))
        
        # Redondeo
        self.register_function('floor', lambda x: math.floor(x))
        self.register_function('ceil', lambda x: math.ceil(x))
        self.register_function('round', lambda x: round(x))
        
        # Múltiples argumentos
        self.register_function('max', lambda *args: max(args))
        self.register_function('min', lambda *args: min(args))
        self.register_function('pow', lambda x, y: x ** y)
        
        # Constantes
        self.variables['pi'] = math.pi
        self.variables['e'] = math.e
        self.variables['inf'] = float('inf')
    
    def register_function(self, name: str, func: Callable):
        """Registra una función personalizada"""
        self.functions[name] = func
    
    def set_variable(self, name: str, value: Any):
        """Asigna valor a una variable"""
        self.variables[name] = value
    
    def get_variable(self, name: str) -> Any:
        """Obtiene el valor de una variable"""
        if name in self.variables:
            return self.variables[name]
        raise EvaluationError(f"Undefined variable: {name}")
    
    def evaluate(self, node: ASTNode) -> Any:
        """Evalúa un nodo del AST"""
        if isinstance(node, Program):
            result = None
            for stmt in node.statements:
                result = self.evaluate(stmt)
            return result
        
        elif isinstance(node, Number):
            return node.value
        
        elif isinstance(node, Variable):
            return self.get_variable(node.name)
        
        elif isinstance(node, Assignment):
            value = self.evaluate(node.value)
            self.set_variable(node.name, value)
            return value
        
        elif isinstance(node, BinaryOp):
            return self._evaluate_binary_op(node)
        
        elif isinstance(node, UnaryOp):
            return self._evaluate_unary_op(node)
        
        elif isinstance(node, FunctionCall):
            return self._evaluate_function_call(node)
        
        else:
            raise EvaluationError(f"Unknown node type: {type(node)}")
    
    def _evaluate_binary_op(self, node: BinaryOp) -> Any:
        """Evalúa operaciones binarias"""
        left = self.evaluate(node.left)
        right = self.evaluate(node.right)
        
        # Operadores aritméticos
        if node.op == '+':
            return left + right
        elif node.op == '-':
            return left - right
        elif node.op == '*':
            return left * right
        elif node.op == '/':
            if right == 0:
                raise EvaluationError("Division by zero")
            return left / right
        elif node.op in ('**', '^'):
            return left ** right
        elif node.op == '%':
            return left % right
        
        # Comparadores
        elif node.op == '==':
            return float(left == right)
        elif node.op == '!=':
            return float(left != right)
        elif node.op == '<':
            return float(left < right)
        elif node.op == '<=':
            return float(left <= right)
        elif node.op == '>':
            return float(left > right)
        elif node.op == '>=':
            return float(left >= right)
        
        # Operadores lógicos
        elif node.op in ('and', '&&'):
            return float(bool(left) and bool(right))
        elif node.op in ('or', '||'):
            return float(bool(left) or bool(right))
        
        else:
            raise EvaluationError(f"Unknown binary operator: {node.op}")
    
    def _evaluate_unary_op(self, node: UnaryOp) -> Any:
        """Evalúa operaciones unarias"""
        operand = self.evaluate(node.operand)
        
        if node.op == '-':
            return -operand
        elif node.op in ('not', '!'):
            return float(not bool(operand))
        else:
            raise EvaluationError(f"Unknown unary operator: {node.op}")
    
    def _evaluate_function_call(self, node: FunctionCall) -> Any:
        """Evalúa llamadas a funciones"""
        if node.name not in self.functions:
            raise EvaluationError(f"Undefined function: {node.name}")
        
        func = self.functions[node.name]
        args = [self.evaluate(arg) for arg in node.args]
        
        try:
            return func(*args)
        except TypeError as e:
            raise EvaluationError(f"Function {node.name} call error: {str(e)}")
        except ValueError as e:
            raise EvaluationError(f"Function {node.name} error: {str(e)}")
    
    def clear_variables(self):
        """Limpia todas las variables excepto constantes"""
        self.variables = {
            'pi': math.pi,
            'e': math.e,
            'inf': float('inf'),
        }
