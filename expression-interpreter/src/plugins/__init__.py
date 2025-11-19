"""
Plugin System - Sistema extensible de plugins
Permite cargar funciones y extensiones de manera modular.
"""

import importlib
import os
from typing import Dict, Callable, Any, Optional
from pathlib import Path


class PluginBase:
    """Clase base para plugins"""
    
    def __init__(self):
        self.name = self.__class__.__name__
        self.version = "1.0.0"
        self.description = "Base plugin"
    
    def get_functions(self) -> Dict[str, Callable]:
        """Retorna un diccionario de funciones que proporciona el plugin"""
        return {}
    
    def on_load(self):
        """Hook llamado cuando el plugin se carga"""
        pass
    
    def on_unload(self):
        """Hook llamado cuando el plugin se descarga"""
        pass


class PluginManager:
    """Gestor de plugins para el intérprete"""
    
    def __init__(self):
        self.plugins: Dict[str, PluginBase] = {}
        self.functions: Dict[str, Callable] = {}
    
    def load_plugin(self, plugin: PluginBase) -> bool:
        """Carga un plugin"""
        try:
            plugin.on_load()
            self.plugins[plugin.name] = plugin
            
            # Registra funciones del plugin
            functions = plugin.get_functions()
            self.functions.update(functions)
            
            return True
        except Exception as e:
            print(f"Error loading plugin {plugin.name}: {e}")
            return False
    
    def unload_plugin(self, name: str) -> bool:
        """Descarga un plugin"""
        if name not in self.plugins:
            return False
        
        try:
            plugin = self.plugins[name]
            plugin.on_unload()
            del self.plugins[name]
            
            # Elimina funciones del plugin
            for func_name in plugin.get_functions():
                if func_name in self.functions:
                    del self.functions[func_name]
            
            return True
        except Exception as e:
            print(f"Error unloading plugin {name}: {e}")
            return False
    
    def get_functions(self) -> Dict[str, Callable]:
        """Retorna todas las funciones de plugins"""
        return self.functions.copy()
    
    def list_plugins(self):
        """Lista plugins cargados"""
        for name, plugin in self.plugins.items():
            print(f"  {name}: {plugin.description} (v{plugin.version})")


# Plugins de ejemplo
class TrigonometryPlugin(PluginBase):
    """Plugin con funciones trigonométricas adicionales"""
    
    def __init__(self):
        super().__init__()
        self.name = "TrigonometryPlugin"
        self.version = "1.0.0"
        self.description = "Extended trigonometric functions"
    
    def get_functions(self) -> Dict[str, Callable]:
        import math
        return {
            'sec': lambda x: 1 / math.cos(x),
            'csc': lambda x: 1 / math.sin(x),
            'cot': lambda x: 1 / math.tan(x),
            'deg2rad': lambda x: math.radians(x),
            'rad2deg': lambda x: math.degrees(x),
        }


class StatisticsPlugin(PluginBase):
    """Plugin con funciones estadísticas"""
    
    def __init__(self):
        super().__init__()
        self.name = "StatisticsPlugin"
        self.version = "1.0.0"
        self.description = "Statistical functions"
    
    def get_functions(self) -> Dict[str, Callable]:
        return {
            'mean': lambda *args: sum(args) / len(args) if args else 0,
            'median': self._median,
            'sum': lambda *args: sum(args),
            'product': lambda *args: self._product(args),
        }
    
    @staticmethod
    def _product(args):
        result = 1
        for arg in args:
            result *= arg
        return result
    
    @staticmethod
    def _median(args):
        if not args:
            return 0
        sorted_args = sorted(args)
        n = len(sorted_args)
        if n % 2 == 0:
            return (sorted_args[n // 2 - 1] + sorted_args[n // 2]) / 2
        return sorted_args[n // 2]


class LogarithmicPlugin(PluginBase):
    """Plugin con funciones logarítmicas"""
    
    def __init__(self):
        super().__init__()
        self.name = "LogarithmicPlugin"
        self.version = "1.0.0"
        self.description = "Logarithmic and exponential functions"
    
    def get_functions(self) -> Dict[str, Callable]:
        import math
        return {
            'ln': lambda x: math.log(x),
            'log': lambda x, base=10: math.log(x, base),
            'antilog': lambda x, base=10: base ** x,
        }
