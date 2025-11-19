# 🚀 GUÍA DE INICIO RÁPIDO

## Instalación y Ejecución

### Paso 1: Instalar Dependencias
```bash
pip install -r requirements.txt
```

### Paso 2: Ejecutar Servidor Web
```bash
python src/web/app.py
```

### Paso 3: Abrir Navegador
```
http://localhost:5000
```

---

## Uso Rápido

### Ejemplos Inmediatos

En la interfaz web, prueba escribiendo:

```
2 + 3 * 4
sin(pi/2)
sqrt(16)
max(1, 5, 3)
x = 10; x ** 2
```

---

## Uso Programático

```python
from src.plugins.engine import InterpreterEngine

engine = InterpreterEngine()

# Evaluación simple
print(engine.evaluate("2 + 3"))               # 5.0

# Funciones matemáticas
print(engine.evaluate("sin(0)"))              # 0.0
print(engine.evaluate("sqrt(25)"))            # 5.0

# Variables
engine.set_variable("x", 10)
print(engine.evaluate("x * 2"))               # 20.0

# Funciones personalizadas
engine.register_function("doble", lambda x: x * 2)
print(engine.evaluate("doble(5)"))            # 10.0

# Ver AST
print(engine.visualize_ast("2 + 3 * 4"))
```

---

## Ejecutar Demostración

```bash
python demo.py
```

Esto mostrará:
- Operaciones aritméticas
- Funciones matemáticas
- Expresiones complejas
- Lógica booleana
- Variables
- Funciones personalizadas
- Plugins
- Visualización de AST
- Información del motor

---

## Documentación Completa

Consulta estos archivos para más información:

1. **README.md** - Introducción general
2. **TECHNICAL.md** - Documentación técnica detallada
3. **USER_GUIDE.md** - Manual de usuario
4. **PLUGIN_GUIDE.md** - Crear plugins personalizados
5. **PROJECT_SUMMARY.md** - Resumen ejecutivo
6. **ENTREGA_FINAL.md** - Detalles de entrega

---

## Pruebas Unitarias

```bash
python -m pytest tests/test_interpreter.py -v
```

Resultados esperados: 37/39 tests pasados ✅

---

## Operadores Disponibles

### Aritméticos
- `+` Suma
- `-` Resta
- `*` Multiplicación
- `/` División
- `**` o `^` Potencia
- `%` Módulo

### Comparadores
- `==` Igual
- `!=` Distinto
- `<` Menor
- `>` Mayor
- `<=` Menor o igual
- `>=` Mayor o igual

### Lógicos
- `and` AND
- `or` OR
- `not` NOT

---

## Funciones Disponibles

### Trigonométricas
`sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `sinh`, `cosh`, `tanh`

### Logaritmos
`log`, `log10`, `log2`, `exp`

### Raíces y Potencias
`sqrt`, `cbrt`, `pow`, `abs`

### Redondeo
`floor`, `ceil`, `round`

### Estadística
`max`, `min`, `sum`, `mean`, `median`, `product`

### Constantes
`pi`, `e`, `inf`

---

## Ejemplos Interesantes

```
# Trigonometría
sin(pi/2) + cos(0)                    → 2.0

# Estadística
mean(1, 2, 3, 4, 5)                   → 3.0

# Conversiones (con plugins)
deg2rad(180)                          → 3.14159...

# Expresiones complejas
(2 + 3) * (4 - 1)                     → 15.0

# Lógica
(5 > 3) and (10 < 20)                 → 1.0
```

---

## Estructura del Proyecto

```
expression-interpreter/
├── src/
│   ├── interpreter/       # Motor core
│   ├── plugins/           # Sistema de plugins
│   └── web/               # Interfaz web
├── tests/                 # Suite de tests
├── docs/                  # Documentación
├── demo.py               # Script demo
├── requirements.txt      # Dependencias
└── README.md             # Este archivo
```

---

## Solución de Problemas

### El servidor no inicia
```bash
# Verificar que Flask está instalado
pip install flask flask-cors

# Intentar de nuevo
python src/web/app.py
```

### No puedo acceder a localhost:5000
- Verifica que el puerto 5000 esté disponible
- Intenta otro puerto: `python src/web/app.py --port 8000`

### Error "module not found"
```bash
# Reinstalar dependencias
pip install -r requirements.txt
```

---

## ¿Qué puedo hacer?

### ✅ Evaluaciones
- Operaciones matemáticas simples y complejas
- Funciones predefinidas
- Variables personalizadas
- Expresiones lógicas

### ✅ Extensiones
- Crear funciones personalizadas
- Escribir plugins
- Añadir operadores nuevos

### ✅ Visualización
- Ver árbol sintáctico
- Entender precedencia
- Depurar expresiones

---

## Licencia

MIT License - Libre para usar en proyectos educativos y comerciales

---

**¡Bienvenido al Intérprete Extensible de Expresiones! 🎉**

Para más detalles, consulta la documentación completa en el directorio `docs/`
