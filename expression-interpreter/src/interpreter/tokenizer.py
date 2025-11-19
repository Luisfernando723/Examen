"""
Tokenizer (Lexer) - Análisis léxico de expresiones
Convierte una cadena de caracteres en una secuencia de tokens.
"""

import re
from enum import Enum, auto
from dataclasses import dataclass
from typing import List, Optional


class TokenType(Enum):
    """Tipos de tokens reconocidos"""
    # Literales
    NUMBER = auto()
    IDENTIFIER = auto()
    
    # Operadores
    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()
    POWER = auto()
    MODULO = auto()
    
    # Comparadores
    EQ = auto()
    NE = auto()
    LT = auto()
    LE = auto()
    GT = auto()
    GE = auto()
    
    # Lógicos
    AND = auto()
    OR = auto()
    NOT = auto()
    
    # Delimitadores
    LPAREN = auto()
    RPAREN = auto()
    COMMA = auto()
    
    # Asignación
    ASSIGN = auto()
    
    # Fin
    EOF = auto()


@dataclass
class Token:
    """Representa un token individual"""
    type: TokenType
    value: any
    line: int
    column: int
    
    def __repr__(self) -> str:
        return f"Token({self.type.name}, {self.value!r}, {self.line}:{self.column})"


class Tokenizer:
    """
    Tokenizador (Lexer) para expresiones matemáticas y lógicas.
    Soporta números, identificadores, operadores y funciones.
    """
    
    # Palabras reservadas
    KEYWORDS = {
        'and': TokenType.AND,
        'or': TokenType.OR,
        'not': TokenType.NOT,
    }
    
    def __init__(self, expression: str):
        self.expression = expression
        self.pos = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
    
    def error(self, message: str):
        """Lanza excepción de error de tokenización"""
        raise SyntaxError(f"Tokenizer error at {self.line}:{self.column}: {message}")
    
    def peek(self, offset: int = 0) -> Optional[str]:
        """Observa un carácter sin avanzar"""
        pos = self.pos + offset
        return self.expression[pos] if pos < len(self.expression) else None
    
    def advance(self) -> Optional[str]:
        """Avanza un carácter y actualiza posición"""
        if self.pos < len(self.expression):
            char = self.expression[self.pos]
            self.pos += 1
            if char == '\n':
                self.line += 1
                self.column = 1
            else:
                self.column += 1
            return char
        return None
    
    def skip_whitespace(self):
        """Salta espacios en blanco"""
        while self.peek() and self.peek().isspace():
            self.advance()
    
    def read_number(self) -> float:
        """Lee un número (entero o flotante)"""
        num_str = ''
        while self.peek() and (self.peek().isdigit() or self.peek() == '.'):
            num_str += self.advance()
        
        try:
            if '.' in num_str:
                return float(num_str)
            else:
                return float(int(num_str))  # Siempre retorna float
        except ValueError:
            self.error(f"Invalid number: {num_str}")
    
    def read_identifier(self) -> str:
        """Lee un identificador o palabra clave"""
        ident = ''
        while self.peek() and (self.peek().isalnum() or self.peek() == '_'):
            ident += self.advance()
        return ident
    
    def tokenize(self) -> List[Token]:
        """Tokeniza la expresión completa"""
        while self.pos < len(self.expression):
            self.skip_whitespace()
            
            if self.pos >= len(self.expression):
                break
            
            char = self.peek()
            start_line = self.line
            start_column = self.column
            
            # Números
            if char.isdigit():
                value = self.read_number()
                self.tokens.append(Token(TokenType.NUMBER, value, start_line, start_column))
            
            # Identificadores y palabras clave
            elif char.isalpha() or char == '_':
                ident = self.read_identifier()
                token_type = self.KEYWORDS.get(ident, TokenType.IDENTIFIER)
                self.tokens.append(Token(token_type, ident, start_line, start_column))
            
            # Operadores de dos caracteres
            elif char == '=' and self.peek(1) == '=':
                self.advance()
                self.advance()
                self.tokens.append(Token(TokenType.EQ, '==', start_line, start_column))
            
            elif char == '!' and self.peek(1) == '=':
                self.advance()
                self.advance()
                self.tokens.append(Token(TokenType.NE, '!=', start_line, start_column))
            
            elif char == '<' and self.peek(1) == '=':
                self.advance()
                self.advance()
                self.tokens.append(Token(TokenType.LE, '<=', start_line, start_column))
            
            elif char == '>' and self.peek(1) == '=':
                self.advance()
                self.advance()
                self.tokens.append(Token(TokenType.GE, '>=', start_line, start_column))
            
            elif char == '&' and self.peek(1) == '&':
                self.advance()
                self.advance()
                self.tokens.append(Token(TokenType.AND, '&&', start_line, start_column))
            
            elif char == '|' and self.peek(1) == '|':
                self.advance()
                self.advance()
                self.tokens.append(Token(TokenType.OR, '||', start_line, start_column))
            
            elif char == '*' and self.peek(1) == '*':
                self.advance()
                self.advance()
                self.tokens.append(Token(TokenType.POWER, '**', start_line, start_column))
            
            # Operadores de un carácter
            elif char == '+':
                self.advance()
                self.tokens.append(Token(TokenType.PLUS, '+', start_line, start_column))
            
            elif char == '-':
                self.advance()
                self.tokens.append(Token(TokenType.MINUS, '-', start_line, start_column))
            
            elif char == '*':
                self.advance()
                self.tokens.append(Token(TokenType.MULTIPLY, '*', start_line, start_column))
            
            elif char == '/':
                self.advance()
                self.tokens.append(Token(TokenType.DIVIDE, '/', start_line, start_column))
            
            elif char == '^':
                self.advance()
                self.tokens.append(Token(TokenType.POWER, '^', start_line, start_column))
            
            elif char == '%':
                self.advance()
                self.tokens.append(Token(TokenType.MODULO, '%', start_line, start_column))
            
            elif char == '=':
                self.advance()
                self.tokens.append(Token(TokenType.ASSIGN, '=', start_line, start_column))
            
            elif char == '<':
                self.advance()
                self.tokens.append(Token(TokenType.LT, '<', start_line, start_column))
            
            elif char == '>':
                self.advance()
                self.tokens.append(Token(TokenType.GT, '>', start_line, start_column))
            
            elif char == '(':
                self.advance()
                self.tokens.append(Token(TokenType.LPAREN, '(', start_line, start_column))
            
            elif char == ')':
                self.advance()
                self.tokens.append(Token(TokenType.RPAREN, ')', start_line, start_column))
            
            elif char == ',':
                self.advance()
                self.tokens.append(Token(TokenType.COMMA, ',', start_line, start_column))
            
            else:
                self.error(f"Unexpected character: {char}")
        
        self.tokens.append(Token(TokenType.EOF, None, self.line, self.column))
        return self.tokens
