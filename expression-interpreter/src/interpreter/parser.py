"""
Parser - Análisis sintáctico con precedencia de operadores
Genera un árbol sintáctico abstracto (AST) desde tokens.
"""

from typing import List, Optional
from .tokenizer import Token, TokenType, Tokenizer
from .ast_nodes import *


class Parser:
    """
    Parser recursivo descendente con precedencia de operadores.
    Respeta el orden de precedencia matemático estándar.
    """
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
    
    def error(self, message: str):
        """Lanza excepción de error de parsing"""
        token = self.current_token()
        raise SyntaxError(f"Parse error at {token.line}:{token.column}: {message}")
    
    def current_token(self) -> Token:
        """Retorna el token actual"""
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return self.tokens[-1]  # EOF
    
    def peek_token(self, offset: int = 1) -> Token:
        """Observa un token adelante"""
        pos = self.pos + offset
        if pos < len(self.tokens):
            return self.tokens[pos]
        return self.tokens[-1]  # EOF
    
    def advance(self) -> Token:
        """Avanza al siguiente token"""
        token = self.current_token()
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
        return token
    
    def expect(self, token_type: TokenType) -> Token:
        """Espera un tipo de token específico"""
        token = self.current_token()
        if token.type != token_type:
            self.error(f"Expected {token_type.name}, got {token.type.name}")
        return self.advance()
    
    def match(self, *token_types: TokenType) -> bool:
        """Verifica si el token actual es uno de los especificados"""
        return self.current_token().type in token_types
    
    def parse(self) -> Program:
        """Inicia el parsing"""
        statements = []
        while not self.match(TokenType.EOF):
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
        return Program(statements)
    
    def parse_statement(self) -> Optional[ASTNode]:
        """Parsea una declaración (asignación o expresión)"""
        # Intenta parsear asignación
        if self.match(TokenType.IDENTIFIER) and self.peek_token().type == TokenType.ASSIGN:
            return self.parse_assignment()
        
        # Si no, parsea como expresión
        return self.parse_expression()
    
    def parse_assignment(self) -> Assignment:
        """Parsea una asignación: var = expr"""
        name_token = self.expect(TokenType.IDENTIFIER)
        self.expect(TokenType.ASSIGN)
        value = self.parse_expression()
        return Assignment(name_token.value, value, name_token.line, name_token.column)
    
    def parse_expression(self) -> ASTNode:
        """Parsea una expresión completa (ej: a + b * c)"""
        return self.parse_or()
    
    def parse_or(self) -> ASTNode:
        """Parsea OR lógico (precedencia baja)"""
        left = self.parse_and()
        
        while self.match(TokenType.OR):
            op_token = self.advance()
            right = self.parse_and()
            left = BinaryOp(op_token.value, left, right, op_token.line, op_token.column)
        
        return left
    
    def parse_and(self) -> ASTNode:
        """Parsea AND lógico"""
        left = self.parse_comparison()
        
        while self.match(TokenType.AND):
            op_token = self.advance()
            right = self.parse_comparison()
            left = BinaryOp(op_token.value, left, right, op_token.line, op_token.column)
        
        return left
    
    def parse_comparison(self) -> ASTNode:
        """Parsea comparadores (==, !=, <, >, <=, >=)"""
        left = self.parse_additive()
        
        while self.match(TokenType.EQ, TokenType.NE, TokenType.LT, 
                         TokenType.LE, TokenType.GT, TokenType.GE):
            op_token = self.advance()
            right = self.parse_additive()
            left = BinaryOp(op_token.value, left, right, op_token.line, op_token.column)
        
        return left
    
    def parse_additive(self) -> ASTNode:
        """Parsea suma y resta"""
        left = self.parse_multiplicative()
        
        while self.match(TokenType.PLUS, TokenType.MINUS):
            op_token = self.advance()
            right = self.parse_multiplicative()
            left = BinaryOp(op_token.value, left, right, op_token.line, op_token.column)
        
        return left
    
    def parse_multiplicative(self) -> ASTNode:
        """Parsea multiplicación, división y módulo"""
        left = self.parse_power()
        
        while self.match(TokenType.MULTIPLY, TokenType.DIVIDE, TokenType.MODULO):
            op_token = self.advance()
            right = self.parse_power()
            left = BinaryOp(op_token.value, left, right, op_token.line, op_token.column)
        
        return left
    
    def parse_power(self) -> ASTNode:
        """Parsea potencia (mayor precedencia, asociatividad derecha)"""
        left = self.parse_unary()
        
        if self.match(TokenType.POWER):
            op_token = self.advance()
            # Asociatividad derecha: a ^ b ^ c = a ^ (b ^ c)
            right = self.parse_power()
            return BinaryOp(op_token.value, left, right, op_token.line, op_token.column)
        
        return left
    
    def parse_unary(self) -> ASTNode:
        """Parsea operaciones unarias (-a, not a)"""
        if self.match(TokenType.MINUS, TokenType.NOT):
            op_token = self.advance()
            operand = self.parse_unary()
            return UnaryOp(op_token.value, operand, op_token.line, op_token.column)
        
        return self.parse_postfix()
    
    def parse_postfix(self) -> ASTNode:
        """Parsea expresiones postfijas (llamadas a funciones)"""
        left = self.parse_primary()
        
        # Llamadas a funciones
        while self.match(TokenType.LPAREN) and isinstance(left, Variable):
            # Convierte Variable en FunctionCall
            var = left
            self.advance()  # consume (
            args = self.parse_arguments()
            self.expect(TokenType.RPAREN)
            left = FunctionCall(var.name, args, var.line, var.column)
        
        return left
    
    def parse_arguments(self) -> List[ASTNode]:
        """Parsea argumentos de función"""
        args = []
        
        if not self.match(TokenType.RPAREN):
            args.append(self.parse_expression())
            while self.match(TokenType.COMMA):
                self.advance()  # consume ,
                args.append(self.parse_expression())
        
        return args
    
    def parse_primary(self) -> ASTNode:
        """Parsea expresiones primarias (números, variables, paréntesis)"""
        token = self.current_token()
        
        # Números
        if self.match(TokenType.NUMBER):
            self.advance()
            return Number(token.value, token.line, token.column)
        
        # Identificadores (variables o funciones)
        elif self.match(TokenType.IDENTIFIER):
            self.advance()
            return Variable(token.value, token.line, token.column)
        
        # Expresiones entre paréntesis
        elif self.match(TokenType.LPAREN):
            self.advance()  # consume (
            expr = self.parse_expression()
            self.expect(TokenType.RPAREN)
            return expr
        
        else:
            self.error(f"Unexpected token: {token.type.name}")


def parse(expression: str) -> Program:
    """Función de conveniencia para tokenizar y parsear"""
    tokenizer = Tokenizer(expression)
    tokens = tokenizer.tokenize()
    parser = Parser(tokens)
    return parser.parse()
