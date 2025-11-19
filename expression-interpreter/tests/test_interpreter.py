"""
Tests para el intérprete de expresiones
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import pytest
import math
from src.interpreter.tokenizer import Tokenizer, TokenType
from src.interpreter.parser import Parser, parse
from src.interpreter.evaluator import Evaluator
from src.plugins.engine import InterpreterEngine
from src.plugins import TrigonometryPlugin, StatisticsPlugin


class TestTokenizer:
    """Tests para el tokenizador"""
    
    def test_simple_number(self):
        tokenizer = Tokenizer("42")
        tokens = tokenizer.tokenize()
        assert len(tokens) == 2  # Number + EOF
        assert tokens[0].type == TokenType.NUMBER
        assert tokens[0].value == 42
    
    def test_float_number(self):
        tokenizer = Tokenizer("3.14")
        tokens = tokenizer.tokenize()
        assert tokens[0].value == 3.14
    
    def test_operators(self):
        tokenizer = Tokenizer("+ - * / ** %")
        tokens = tokenizer.tokenize()
        types = [t.type for t in tokens[:-1]]  # Exclude EOF
        assert TokenType.PLUS in types
        assert TokenType.MINUS in types
        assert TokenType.MULTIPLY in types
        assert TokenType.DIVIDE in types
        assert TokenType.POWER in types
        assert TokenType.MODULO in types
    
    def test_identifier(self):
        tokenizer = Tokenizer("sin")
        tokens = tokenizer.tokenize()
        assert tokens[0].type == TokenType.IDENTIFIER
        assert tokens[0].value == "sin"
    
    def test_comparison_operators(self):
        tokenizer = Tokenizer("== != < > <= >=")
        tokens = tokenizer.tokenize()
        types = [t.type for t in tokens[:-1]]
        assert TokenType.EQ in types
        assert TokenType.NE in types
        assert TokenType.LT in types
        assert TokenType.GT in types
        assert TokenType.LE in types
        assert TokenType.GE in types


class TestParser:
    """Tests para el parser"""
    
    def test_simple_number(self):
        ast = parse("42")
        assert str(ast.statements[0]) == "Number(42.0)"
    
    def test_binary_operation(self):
        ast = parse("2 + 3")
        stmt = ast.statements[0]
        assert str(stmt) == "BinOp('+')"
    
    def test_precedence(self):
        ast = parse("2 + 3 * 4")
        stmt = ast.statements[0]
        # Should be: 2 + (3 * 4)
        assert str(stmt) == "BinOp('+')"
        assert str(stmt.right) == "BinOp('*')"
    
    def test_parentheses(self):
        ast = parse("(2 + 3) * 4")
        stmt = ast.statements[0]
        assert str(stmt) == "BinOp('*')"
    
    def test_function_call(self):
        ast = parse("sin(0)")
        stmt = ast.statements[0]
        assert str(stmt) == "Call(sin)"
    
    def test_multiple_arguments(self):
        ast = parse("max(1, 2, 3)")
        stmt = ast.statements[0]
        assert str(stmt) == "Call(max)"
        assert len(stmt.args) == 3


class TestEvaluator:
    """Tests para el evaluador"""
    
    def setup_method(self):
        self.evaluator = Evaluator()
    
    def test_simple_number(self):
        result = self.evaluator.evaluate(parse("42").statements[0])
        assert result == 42
    
    def test_addition(self):
        result = self.evaluator.evaluate(parse("2 + 3").statements[0])
        assert result == 5
    
    def test_multiplication(self):
        result = self.evaluator.evaluate(parse("2 * 3").statements[0])
        assert result == 6
    
    def test_power(self):
        result = self.evaluator.evaluate(parse("2 ** 3").statements[0])
        assert result == 8
    
    def test_precedence(self):
        result = self.evaluator.evaluate(parse("2 + 3 * 4").statements[0])
        assert result == 14
    
    def test_parentheses(self):
        result = self.evaluator.evaluate(parse("(2 + 3) * 4").statements[0])
        assert result == 20
    
    def test_sin_function(self):
        result = self.evaluator.evaluate(parse("sin(0)").statements[0])
        assert result == 0
    
    def test_cos_function(self):
        result = self.evaluator.evaluate(parse("cos(0)").statements[0])
        assert result == 1
    
    def test_sqrt_function(self):
        result = self.evaluator.evaluate(parse("sqrt(16)").statements[0])
        assert result == 4
    
    def test_pi_constant(self):
        result = self.evaluator.evaluate(parse("pi").statements[0])
        assert result == math.pi
    
    def test_comparison_eq(self):
        result = self.evaluator.evaluate(parse("5 == 5").statements[0])
        assert result == 1.0
    
    def test_comparison_ne(self):
        result = self.evaluator.evaluate(parse("5 != 3").statements[0])
        assert result == 1.0
    
    def test_logical_and(self):
        result = self.evaluator.evaluate(parse("1 and 1").statements[0])
        assert result == 1.0
    
    def test_logical_or(self):
        result = self.evaluator.evaluate(parse("0 or 1").statements[0])
        assert result == 1.0
    
    def test_unary_minus(self):
        result = self.evaluator.evaluate(parse("-5").statements[0])
        assert result == -5
    
    def test_variable_assignment(self):
        self.evaluator.evaluate(parse("x = 42").statements[0])
        result = self.evaluator.evaluate(parse("x").statements[0])
        assert result == 42
    
    def test_division_by_zero(self):
        with pytest.raises(Exception):
            self.evaluator.evaluate(parse("1 / 0").statements[0])


class TestInterpreterEngine:
    """Tests para el motor del intérprete"""
    
    def setup_method(self):
        self.engine = InterpreterEngine()
    
    def test_basic_evaluation(self):
        result = self.engine.evaluate("2 + 3")
        assert result == 5
    
    def test_complex_expression(self):
        result = self.engine.evaluate("sin(0) + cos(0) * 2")
        assert result == 2
    
    def test_register_custom_function(self):
        self.engine.register_function("double", lambda x: x * 2)
        result = self.engine.evaluate("double(5)")
        assert result == 10
    
    def test_plugin_loading(self):
        plugin = TrigonometryPlugin()
        assert self.engine.load_plugin(plugin)
        assert len(self.engine.get_plugins()) > 0
    
    def test_plugin_function(self):
        plugin = TrigonometryPlugin()
        self.engine.load_plugin(plugin)
        result = self.engine.evaluate("deg2rad(180)")
        assert abs(result - math.pi) < 0.0001
    
    def test_variable_management(self):
        self.engine.set_variable("x", 5)
        result = self.engine.evaluate("x * 2")
        assert result == 10
    
    def test_get_ast(self):
        ast = self.engine.get_ast("2 + 3")
        assert ast is not None
    
    def test_visualize_ast(self):
        vis = self.engine.visualize_ast("2 + 3")
        assert "BinaryOp" in vis
        assert "+" in vis


class TestStatisticsPlugin:
    """Tests para plugin de estadísticas"""
    
    def setup_method(self):
        self.engine = InterpreterEngine()
        self.engine.load_plugin(StatisticsPlugin())
    
    def test_max_function(self):
        result = self.engine.evaluate("max(1, 5, 3)")
        assert result == 5
    
    def test_min_function(self):
        result = self.engine.evaluate("min(1, 5, 3)")
        assert result == 1
    
    def test_sum_function(self):
        result = self.engine.evaluate("sum(1, 2, 3)")
        assert result == 6


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
