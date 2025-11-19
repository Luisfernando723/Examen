# 🎯 Intérprete Extensible de Expresiones

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/usuario/expression-interpreter.svg?style=social)](https://github.com/usuario/expression-interpreter)

Un intérprete modular y extensible para evaluar expresiones matemáticas y lógicas con soporte para funciones personalizadas y plugins dinámicos.

## ✨ Características Principales

- 🧮 **Operadores Completos**: Aritméticos, lógicos y comparadores
- 📚 **30+ Funciones Predefinidas**: Trigonometría, logaritmos, estadística
- 🔌 **Sistema de Plugins**: Extiende funcionalidad sin modificar el core
- 🌳 **Visualización AST**: Mira cómo se parsean tus expresiones
- 🎨 **Interfaz Web Moderna**: Interfaz intuitiva con Flask
- ⚡ **Alto Rendimiento**: Análisis léxico y sintáctico optimizado
- 📊 **API REST**: Integración fácil en aplicaciones

## 🚀 Instalación Rápida

### Requisitos

- Python 3.8 o superior
- pip

### Pasos

```bash
# Clonar repositorio
git clone https://github.com/tu-usuario/expression-interpreter.git
cd expression-interpreter

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar servidor web
python src/web/app.py

# Acceder a http://localhost:5000
```

## 📖 Uso Básico

### Interfaz Web

Abre tu navegador en `http://localhost:5000` y comienza a evaluar expresiones interactivamente.

### Programáticamente

```python
from src.plugins.engine import InterpreterEngine

# Crear motor
engine = InterpreterEngine()

# Evaluaciones simples
print(engine.evaluate("2 + 3 * 4"))           # 14
print(engine.evaluate("sin(pi/2)"))           # 1.0
print(engine.evaluate("sqrt(16)"))            # 4

# Usar variables
engine.set_variable("x", 5)
print(engine.evaluate("x ** 2"))              # 25

# Funciones personalizadas
engine.register_function("doble", lambda x: x * 2)
print(engine.evaluate("doble(10)"))           # 20

# Visualizar árbol sintáctico
print(engine.visualize_ast("2 + 3 * 4"))
```

## 📊 Ejemplos

### Operaciones Básicas

```
2 + 3                    → 5
10 - 4                   → 6
3 * 7                    → 21
20 / 4                   → 5
2 ** 3                   → 8
10 % 3                   → 1
```

### Funciones Matemáticas

```
sin(0)                   → 0
cos(pi)                  → -1
sqrt(25)                 → 5
log(10)                  → 2.302585...
exp(1)                   → 2.71828...
max(1, 5, 3)             → 5
```

### Expresiones Complejas

```
sin(pi/4) + cos(pi/4)    → 1.414... (√2)
sqrt(16) + sqrt(9)       → 7
2 * 3 + 4 * 5            → 26
(2 + 3) * (4 + 5)        → 45
```

### Lógica Booleana

```
5 > 3                    → 1 (true)
5 == 5                   → 1 (true)
not 0                    → 1 (true)
1 and 1                  → 1 (true)
0 or 1                   → 1 (true)
```

## 🔌 Plugins Incluidos

### TrigonometryPlugin
Funciones trigonométricas extendidas:
- `sec(x)`, `csc(x)`, `cot(x)`
- `deg2rad(x)`, `rad2deg(x)`

### StatisticsPlugin
Análisis estadístico:
- `mean(...)`, `median(...)`
- `sum(...)`, `product(...)`

### LogarithmicPlugin
Logaritmos personalizados:
- `ln(x)` - Logaritmo natural
- `log(x, base)` - Logaritmo base personalizada

## 🛠️ Crear Plugin Personalizado

```python
from src.plugins import PluginBase

class MiPlugin(PluginBase):
    def __init__(self):
        super().__init__()
        self.name = "MiPlugin"
        self.description = "Mi descripción"
    
    def get_functions(self):
        return {
            'mifunc': lambda x: x * 2,
        }

# Usar
engine.load_plugin(MiPlugin())
result = engine.evaluate("mifunc(5)")  # 10
```

Consulta la [Guía de Plugins](docs/PLUGIN_GUIDE.md) para más detalles.

## 🏗️ Arquitectura

```
┌─────────────────────────────────┐
│   Interfaz Web (Flask/HTML)     │
└──────────────┬──────────────────┘
               │
┌──────────────▼──────────────────┐
│  InterpreterEngine (Motor)       │
│  - Plugins                       │
│  - Funciones                     │
│  - Variables                     │
└──────────────┬──────────────────┘
               │
    ┌──────────┴──────────┐
    │                     │
┌───▼────┐          ┌────▼────┐
│Tokenizer│          │ Parser  │
│(Lexer)  │          │(Syntax) │
└───┬────┘          └────┬────┘
    │                    │
    └──────────┬─────────┘
               │
          ┌────▼────┐
          │Evaluator│
          │(Semantic│
          └────┬────┘
               │
          ┌────▼─────┐
          │Visualizer│
          │(AST View)│
          └──────────┘
```

## 📚 Documentación

- [Manual de Usuario](docs/USER_GUIDE.md) - Guía básica de uso
- [Documentación Técnica](docs/TECHNICAL.md) - Arquitectura, API, benchmarks
- [Guía de Plugins](docs/PLUGIN_GUIDE.md) - Crear extensiones personalizadas

## 🧪 Testing

```bash
# Ejecutar tests
pytest tests/ -v

# Con cobertura
pytest tests/ --cov=src --cov-report=html
```

## 📈 Rendimiento

| Expresión | Tiempo (ms) |
|-----------|-----------|
| `2 + 3` | 0.1 |
| `sin(pi/4) + cos(pi/3)` | 0.3 |
| `sqrt(16) ** 2` | 0.2 |

Ver más benchmarks en [TECHNICAL.md](docs/TECHNICAL.md#rendimiento)

## 🌐 API REST

El servidor web expone una API REST:

### Evaluar Expresión
```bash
curl -X POST http://localhost:5000/api/evaluate \
  -H "Content-Type: application/json" \
  -d '{"expression": "2 + 3"}'
```

### Obtener AST
```bash
curl -X POST http://localhost:5000/api/ast \
  -H "Content-Type: application/json" \
  -d '{"expression": "2 + 3 * 4"}'
```

### Listar Funciones
```bash
curl http://localhost:5000/api/functions
```

Ver documentación completa de API en [TECHNICAL.md#rest-api](docs/TECHNICAL.md#rest-api-web)

## 📦 Estructura del Proyecto

```
expression-interpreter/
├── src/
│   ├── interpreter/
│   │   ├── tokenizer.py      # Análisis léxico
│   │   ├── parser.py         # Análisis sintáctico
│   │   ├── evaluator.py      # Evaluación de AST
│   │   ├── ast_nodes.py      # Definición de nodos
│   │   ├── visualizer.py     # Visualización AST
│   │   └── __init__.py
│   ├── plugins/
│   │   ├── __init__.py       # Plugins incluidos
│   │   └── engine.py         # Motor del intérprete
│   └── web/
│       ├── app.py            # Servidor Flask
│       ├── templates/
│       │   └── index.html    # UI principal
│       └── static/
│           ├── style.css     # Estilos
│           └── script.js     # Lógica frontend
├── tests/
│   └── test_interpreter.py   # Suite de tests
├── docs/
│   ├── TECHNICAL.md          # Documentación técnica
│   ├── USER_GUIDE.md         # Manual de usuario
│   └── PLUGIN_GUIDE.md       # Guía de plugins
├── requirements.txt          # Dependencias
├── README.md                 # Este archivo
└── .gitignore
```

## 🤝 Contribuciones

Las contribuciones son bienvenidas! Por favor:

1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📋 Roadmap

- [ ] Soporte para variables complejas
- [ ] Análisis de errores más detallado
- [ ] Compilación a bytecode
- [ ] Aplicación móvil
- [ ] Modo oscuro en interfaz web
- [ ] Sistema de persistencia de variables
- [ ] Integración con Jupyter Notebooks

## 📄 Licencia

Este proyecto está bajo licencia MIT. Ver [LICENSE](LICENSE) para más detalles.

## 👨‍💻 Autor

**Tu Nombre**
- GitHub: [@usuario](https://github.com/usuario)
- Email: tu.email@example.com

## 🙏 Agradecimientos

- Inspirado en intérpretes como Python y JavaScript
- Comunidad educativa y científica
- Contribuidores y testers

## 📞 Contacto y Soporte

- 🐛 [Reportar Bug](https://github.com/usuario/expression-interpreter/issues)
- 💬 [Discussions](https://github.com/usuario/expression-interpreter/discussions)
- 📧 Email: support@example.com

---

**¡Disfruta del Intérprete Extensible de Expresiones! 🚀**

*Última actualización: Noviembre 2025*
