"""
AST Visualizer - Visualiza el árbol sintáctico
Proporciona representación textual y gráfica del AST.
"""

from typing import Optional
from .ast_nodes import *


class ASTVisualizer:
    """Visualiza el árbol sintáctico en formato de texto"""
    
    def __init__(self):
        self.indent = "  "
    
    def visualize(self, node: ASTNode, indent: int = 0) -> str:
        """Genera una representación textual del AST"""
        lines = []
        prefix = self.indent * indent
        
        if isinstance(node, Program):
            lines.append(f"{prefix}Program")
            for stmt in node.statements:
                lines.append(self.visualize(stmt, indent + 1))
        
        elif isinstance(node, Number):
            lines.append(f"{prefix}Number({node.value})")
        
        elif isinstance(node, Variable):
            lines.append(f"{prefix}Variable({node.name})")
        
        elif isinstance(node, BinaryOp):
            lines.append(f"{prefix}BinaryOp({node.op!r})")
            lines.append(self.visualize(node.left, indent + 1))
            lines.append(self.visualize(node.right, indent + 1))
        
        elif isinstance(node, UnaryOp):
            lines.append(f"{prefix}UnaryOp({node.op!r})")
            lines.append(self.visualize(node.operand, indent + 1))
        
        elif isinstance(node, FunctionCall):
            lines.append(f"{prefix}FunctionCall({node.name!r})")
            for arg in node.args:
                lines.append(self.visualize(arg, indent + 1))
        
        elif isinstance(node, Assignment):
            lines.append(f"{prefix}Assignment({node.name!r})")
            lines.append(self.visualize(node.value, indent + 1))
        
        else:
            lines.append(f"{prefix}{node}")
        
        return "\n".join(lines)
    
    def to_string(self, node: ASTNode) -> str:
        """Alias para visualize"""
        return self.visualize(node)
    
    def to_dot(self, node: ASTNode) -> str:
        """Genera representación en formato DOT (para Graphviz)"""
        lines = ["digraph AST {", "    rankdir=TB;"]
        self._to_dot_recursive(node, 0, lines)
        lines.append("}")
        return "\n".join(lines)
    
    def _to_dot_recursive(self, node: ASTNode, node_id: int, lines: list) -> int:
        """Recursivamente genera nodos DOT"""
        node_id_str = f"node_{node_id}"
        
        if isinstance(node, Program):
            lines.append(f"    {node_id_str} [label=\"Program\"];")
            next_id = node_id + 1
            for stmt in node.statements:
                child_id = next_id
                lines.append(f"    {node_id_str} -> node_{child_id};")
                next_id = self._to_dot_recursive(stmt, child_id, lines)
            return next_id
        
        elif isinstance(node, Number):
            lines.append(f"    {node_id_str} [label=\"{node.value}\"];")
            return node_id + 1
        
        elif isinstance(node, Variable):
            lines.append(f"    {node_id_str} [label=\"{node.name}\"];")
            return node_id + 1
        
        elif isinstance(node, BinaryOp):
            lines.append(f"    {node_id_str} [label=\"{node.op}\"];")
            left_id = node_id + 1
            lines.append(f"    {node_id_str} -> node_{left_id};")
            next_id = self._to_dot_recursive(node.left, left_id, lines)
            right_id = next_id
            lines.append(f"    {node_id_str} -> node_{right_id};")
            next_id = self._to_dot_recursive(node.right, right_id, lines)
            return next_id
        
        elif isinstance(node, UnaryOp):
            lines.append(f"    {node_id_str} [label=\"{node.op}\"];")
            operand_id = node_id + 1
            lines.append(f"    {node_id_str} -> node_{operand_id};")
            return self._to_dot_recursive(node.operand, operand_id, lines)
        
        elif isinstance(node, FunctionCall):
            lines.append(f"    {node_id_str} [label=\"{node.name}\"];")
            next_id = node_id + 1
            for arg in node.args:
                arg_id = next_id
                lines.append(f"    {node_id_str} -> node_{arg_id};")
                next_id = self._to_dot_recursive(arg, arg_id, lines)
            return next_id
        
        elif isinstance(node, Assignment):
            lines.append(f"    {node_id_str} [label=\"= {node.name}\"];")
            value_id = node_id + 1
            lines.append(f"    {node_id_str} -> node_{value_id};")
            return self._to_dot_recursive(node.value, value_id, lines)
        
        else:
            lines.append(f"    {node_id_str} [label=\"{str(node)}\"];")
            return node_id + 1
