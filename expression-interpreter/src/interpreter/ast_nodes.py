"""
AST Nodes - Nodos del árbol sintáctico abstracto
Define la estructura del árbol de sintaxis para expresiones.
"""

from typing import List, Optional, Any


class ASTNode:
    """Nodo base del AST"""
    
    def __init__(self, line: int = 1, column: int = 1):
        self.line = line
        self.column = column
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(...)"


class Number(ASTNode):
    """Nodo para literales numéricos"""
    
    def __init__(self, value: float = 0.0, line: int = 1, column: int = 1):
        super().__init__(line, column)
        self.value = value
    
    def __repr__(self) -> str:
        return f"Number({self.value})"


class Variable(ASTNode):
    """Nodo para variables/identificadores"""
    
    def __init__(self, name: str = "", line: int = 1, column: int = 1):
        super().__init__(line, column)
        self.name = name
    
    def __repr__(self) -> str:
        return f"Var({self.name})"


class BinaryOp(ASTNode):
    """Nodo para operaciones binarias (a + b, a * b, etc.)"""
    
    def __init__(self, op: str = "", left: Optional[ASTNode] = None, 
                 right: Optional[ASTNode] = None, line: int = 1, column: int = 1):
        super().__init__(line, column)
        self.op = op
        self.left = left
        self.right = right
    
    def __repr__(self) -> str:
        return f"BinOp({self.op!r})"


class UnaryOp(ASTNode):
    """Nodo para operaciones unarias (-a, not a, etc.)"""
    
    def __init__(self, op: str = "", operand: Optional[ASTNode] = None, 
                 line: int = 1, column: int = 1):
        super().__init__(line, column)
        self.op = op
        self.operand = operand
    
    def __repr__(self) -> str:
        return f"UnaryOp({self.op!r})"


class FunctionCall(ASTNode):
    """Nodo para llamadas a funciones"""
    
    def __init__(self, name: str = "", args: List[ASTNode] = None, line: int = 1, column: int = 1):
        super().__init__(line, column)
        self.name = name
        self.args = args if args is not None else []
    
    def __repr__(self) -> str:
        return f"Call({self.name})"


class Assignment(ASTNode):
    """Nodo para asignación de variables"""
    
    def __init__(self, name: str = "", value: Optional[ASTNode] = None, 
                 line: int = 1, column: int = 1):
        super().__init__(line, column)
        self.name = name
        self.value = value
    
    def __repr__(self) -> str:
        return f"Assign({self.name})"


class Program(ASTNode):
    """Nodo raíz del programa"""
    
    def __init__(self, statements: List[ASTNode] = None, line: int = 1, column: int = 1):
        super().__init__(line, column)
        self.statements = statements if statements is not None else []
    
    def __repr__(self) -> str:
        return f"Program({len(self.statements)} stmts)"

