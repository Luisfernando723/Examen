# Expression Interpreter - Guía de Extensibilidad

## 🔌 Crear Plugins Personalizados

Los plugins permiten extender la funcionalidad del intérprete sin modificar el código core.

### Estructura Básica

```python
from src.plugins import PluginBase
from typing import Dict, Callable

class MiPlugin(PluginBase):
    """Descripción de mi plugin"""
    
    def __init__(self):
        super().__init__()
        self.name = "MiPlugin"
        self.version = "1.0.0"
        self.description = "Descripción detallada"
    
    def get_functions(self) -> Dict[str, Callable]:
        """Retorna las funciones que proporciona el plugin"""
        return {
            'func1': self._func1,
            'func2': self._func2,
        }
    
    def on_load(self):
        """Llamado cuando se carga el plugin"""
        print(f"Plugin {self.name} cargado")
        # Aquí puedes inicializar recursos
    
    def on_unload(self):
        """Llamado cuando se descarga el plugin"""
        print(f"Plugin {self.name} descargado")
        # Aquí puedes limpiar recursos
    
    def _func1(self, x):
        """Primera función del plugin"""
        return x * 2
    
    def _func2(self, x, y):
        """Segunda función del plugin"""
        return x + y
```

### Registro y Uso

```python
from src.plugins.engine import InterpreterEngine

engine = InterpreterEngine()

# Cargar plugin
plugin = MiPlugin()
engine.load_plugin(plugin)

# Usar funciones del plugin
result = engine.evaluate("func1(5)")  # 10
result = engine.evaluate("func2(3, 4)")  # 7

# Descargar plugin
engine.unload_plugin("MiPlugin")
```

---

## 📚 Ejemplo 1: Plugin de Conversiones

```python
class ConversionPlugin(PluginBase):
    """Plugin para conversiones de unidades"""
    
    def __init__(self):
        super().__init__()
        self.name = "ConversionPlugin"
        self.version = "1.0.0"
        self.description = "Conversiones de unidades (temperatura, distancia, masa)"
    
    def get_functions(self) -> Dict[str, Callable]:
        return {
            # Temperatura
            'celsius_to_fahrenheit': lambda c: c * 9/5 + 32,
            'fahrenheit_to_celsius': lambda f: (f - 32) * 5/9,
            'celsius_to_kelvin': lambda c: c + 273.15,
            
            # Distancia
            'km_to_miles': lambda km: km * 0.621371,
            'miles_to_km': lambda miles: miles * 1.60934,
            'meters_to_feet': lambda m: m * 3.28084,
            'feet_to_meters': lambda ft: ft * 0.3048,
            
            # Masa
            'kg_to_pounds': lambda kg: kg * 2.20462,
            'pounds_to_kg': lambda lb: lb * 0.453592,
        }

# Uso
engine = InterpreterEngine()
engine.load_plugin(ConversionPlugin())

print(engine.evaluate("celsius_to_fahrenheit(0)"))  # 32
print(engine.evaluate("km_to_miles(100)"))  # 62.1371
```

---

## 📚 Ejemplo 2: Plugin de Álgebra Matricial

```python
import numpy as np

class MatrixPlugin(PluginBase):
    """Plugin para operaciones matriciales"""
    
    def __init__(self):
        super().__init__()
        self.name = "MatrixPlugin"
        self.version = "1.0.0"
        self.description = "Operaciones matriciales básicas"
        self.matrices = {}
    
    def get_functions(self) -> Dict[str, Callable]:
        return {
            'matrix_create': self._create_matrix,
            'matrix_add': self._add_matrices,
            'matrix_multiply': self._multiply_matrices,
            'matrix_determinant': self._determinant,
            'matrix_transpose': self._transpose,
        }
    
    def _create_matrix(self, name, rows, cols):
        """Crea matriz de ceros"""
        self.matrices[name] = np.zeros((rows, cols))
        return f"Matrix {name} created: {rows}x{cols}"
    
    def _add_matrices(self, name1, name2):
        """Suma dos matrices"""
        result = self.matrices[name1] + self.matrices[name2]
        return result.tolist()
    
    def _multiply_matrices(self, name1, name2):
        """Multiplica dos matrices"""
        result = np.matmul(self.matrices[name1], self.matrices[name2])
        return result.tolist()
    
    def _determinant(self, name):
        """Calcula determinante"""
        return float(np.linalg.det(self.matrices[name]))
    
    def _transpose(self, name):
        """Transpuesta"""
        return self.matrices[name].T.tolist()
```

---

## 📚 Ejemplo 3: Plugin de Criptografía

```python
class CryptoPlugin(PluginBase):
    """Plugin para operaciones criptográficas"""
    
    def __init__(self):
        super().__init__()
        self.name = "CryptoPlugin"
        self.version = "1.0.0"
        self.description = "Operaciones matemáticas para criptografía"
    
    def get_functions(self) -> Dict[str, Callable]:
        return {
            'is_prime': self._is_prime,
            'mod_inverse': self._mod_inverse,
            'gcd': self._gcd,
            'mod_pow': self._mod_pow,
        }
    
    def _is_prime(self, n):
        """Verifica si es primo"""
        if n < 2:
            return 0
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return 0
        return 1
    
    def _gcd(self, a, b):
        """Máximo común divisor"""
        while b:
            a, b = b, a % b
        return a
    
    def _mod_inverse(self, a, m):
        """Inverso modular (Bezout)"""
        def extended_gcd(a, b):
            if a == 0:
                return b, 0, 1
            gcd, x1, y1 = extended_gcd(b % a, a)
            x = y1 - (b // a) * x1
            y = x1
            return gcd, x, y
        
        _, x, _ = extended_gcd(a % m, m)
        return (x % m + m) % m
    
    def _mod_pow(self, base, exp, mod):
        """Exponenciación modular rápida"""
        return pow(base, exp, mod)

# Uso
engine = InterpreterEngine()
engine.load_plugin(CryptoPlugin())

print(engine.evaluate("is_prime(17)"))  # 1 (verdadero)
print(engine.evaluate("gcd(48, 18)"))   # 6
print(engine.evaluate("mod_pow(2, 10, 1000)"))  # 24
```

---

## 📚 Ejemplo 4: Plugin con Estado Persistente

```python
class CalculatorHistoryPlugin(PluginBase):
    """Plugin que mantiene historial de cálculos"""
    
    def __init__(self):
        super().__init__()
        self.name = "HistoryPlugin"
        self.version = "1.0.0"
        self.description = "Mantiene historial de evaluaciones"
        self.history = []
    
    def get_functions(self) -> Dict[str, Callable]:
        return {
            'show_history': self._show_history,
            'clear_history': self._clear_history,
            'last_result': self._last_result,
        }
    
    def on_load(self):
        print("History Plugin loaded")
    
    def _show_history(self):
        """Muestra historial"""
        return len(self.history)
    
    def _clear_history(self):
        """Limpia historial"""
        self.history.clear()
        return 1
    
    def _last_result(self):
        """Última evaluación"""
        if not self.history:
            return 0
        return self.history[-1]
    
    def add_to_history(self, expression, result):
        """Registra evaluación (llamado manualmente)"""
        self.history.append({
            'expression': expression,
            'result': result,
            'timestamp': __import__('time').time()
        })
```

---

## 🏗️ Mejores Prácticas

### 1. Nombrado Consistente
```python
class MyFeaturePlugin(PluginBase):
    # ✅ Nombres claros y autodescriptivos
    def _calculate_fibonacci(self, n):
        pass
    
    # ❌ Evita nombres ambiguos
    def _calc_fib(self, n):
        pass
```

### 2. Manejo de Errores
```python
def get_functions(self) -> Dict[str, Callable]:
    return {
        'safe_divide': self._safe_divide,
    }

def _safe_divide(self, a, b):
    if b == 0:
        raise ValueError("Division by zero")
    return a / b
```

### 3. Documentación
```python
def _complex_function(self, x, y):
    """
    Descripción breve
    
    Args:
        x: Primer argumento
        y: Segundo argumento
    
    Returns:
        float: El resultado del cálculo
    
    Raises:
        ValueError: Si los argumentos son inválidos
    """
    return x ** y
```

### 4. Inicialización y Limpieza
```python
def on_load(self):
    """Abre recursos"""
    self.db = connect_to_database()

def on_unload(self):
    """Cierra recursos"""
    self.db.close()
```

---

## 🔧 Registrar Funciones Dinámicamente

```python
engine = InterpreterEngine()

# Función lambda
engine.register_function('triple', lambda x: x * 3)

# Función definida
def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

engine.register_function('f2c', fahrenheit_to_celsius)

# Usar
print(engine.evaluate("triple(5)"))  # 15
print(engine.evaluate("f2c(32)"))    # 0
```

---

## 📦 Distribuir Plugins

### Estructura de Directorio

```
my-plugin/
├── setup.py
├── README.md
├── my_plugin/
│   ├── __init__.py
│   └── plugin.py
└── tests/
    └── test_plugin.py
```

### setup.py

```python
from setuptools import setup

setup(
    name='expression-interpreter-my-plugin',
    version='1.0.0',
    author='Tu Nombre',
    description='Mi plugin para Expression Interpreter',
    packages=['my_plugin'],
    install_requires=[
        'expression-interpreter>=1.0.0',
    ],
    entry_points={
        'expression_interpreter.plugins': [
            'my_plugin = my_plugin:MyPlugin',
        ]
    }
)
```

---

## ✅ Testing de Plugins

```python
import pytest
from src.plugins.engine import InterpreterEngine

class TestMyPlugin:
    
    def setup_method(self):
        self.engine = InterpreterEngine()
        self.engine.load_plugin(MiPlugin())
    
    def test_func1(self):
        result = self.engine.evaluate("func1(10)")
        assert result == 20
    
    def test_func2(self):
        result = self.engine.evaluate("func2(3, 7)")
        assert result == 10
    
    def test_with_variables(self):
        self.engine.set_variable("x", 5)
        result = self.engine.evaluate("func1(x)")
        assert result == 10
```

---

## 🚀 Recursos Adicionales

- **Código fuente**: `src/plugins/__init__.py`
- **Ejemplos**: Ver plugins incluidos
- **Tests**: `tests/test_interpreter.py`
- **Documentación**: `docs/TECHNICAL.md`

---

**¡Crea tus propios plugins y extiende el intérprete! 🎉**
