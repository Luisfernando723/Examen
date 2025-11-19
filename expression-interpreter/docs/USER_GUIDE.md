# Expression Interpreter - Manual de Usuario

## 🎯 Inicio Rápido

### Instalación

```bash
git clone https://github.com/tu-usuario/expression-interpreter
cd expression-interpreter
pip install -r requirements.txt
```

### Ejecución

```bash
python src/web/app.py
```

Accede a `http://localhost:5000`

---

## 📝 Ejemplos Básicos

### Operaciones Aritméticas

```
2 + 3
→ 5

10 - 4
→ 6

3 * 7
→ 21

20 / 4
→ 5.0

2 ** 3
→ 8

17 % 5
→ 2
```

### Funciones Matemáticas

```
sin(0)
→ 0

cos(pi/2)
→ 0 (aprox)

sqrt(25)
→ 5

log(10)
→ 2.302585...

exp(1)
→ 2.71828... (e)

max(1, 5, 3)
→ 5
```

### Expresiones Complejas

```
sin(pi/4) + cos(pi/4)
→ 1.414... (√2)

sqrt(16) + sqrt(9)
→ 7

2 * 3 + 4 * 5
→ 26  [Respeta precedencia]

(2 + 3) * (4 + 5)
→ 45
```

### Expresiones Lógicas

```
5 > 3
→ 1 (verdadero)

5 == 5
→ 1 (verdadero)

5 != 3
→ 1 (verdadero)

1 and 1
→ 1 (verdadero)

0 or 1
→ 1 (verdadero)

not 0
→ 1 (verdadero)
```

---

## 🔧 Variables

Puedes definir y usar variables personalizadas:

```
x = 10
y = 20
x + y
→ 30

a = 3.14
b = 2.71
a * b
→ 8.5094
```

### Variables Predefinidas

- `pi` = 3.14159265358979...
- `e` = 2.71828182845904...
- `inf` = infinito

---

## 📊 Interfaz Web

### Panel de Entrada
- Escribe tu expresión en el campo de texto
- Presiona **Enter** o haz clic en "Evaluar"
- Obtén el resultado instantáneamente

### Panel de Resultado
- Muestra el valor calculado
- En caso de error, muestra el mensaje de error

### Panel de Variables
- Asigna nuevas variables
- Nombre: variable name
- Valor: número real
- Haz clic en "Asignar"

### Árbol Sintáctico (AST)
- Dos pestañas: Textual y DOT
- Visualiza cómo se analiza la expresión
- Útil para entender la precedencia

### Funciones Disponibles
- Lista completa de funciones predefinidas
- Incluye funciones de plugins cargados
- Actualiza con "Actualizar"

### Plugins
- Muestra plugins activos
- Versión y descripción
- Amplían funcionalidad

---

## 🎓 Casos de Uso

### Educativo

Aprende sobre:
- Operadores matemáticos
- Precedencia de operadores
- Funciones trigonométricas
- Evaluación de expresiones

### Científico

Cálculos rápidos:
- Ecuaciones cuadráticas
- Conversiones de unidades (con plugins)
- Operaciones estadísticas (con StatisticsPlugin)

### Ingeniería

- Validación de fórmulas
- Prototipos rápidos de cálculos
- Testing de ecuaciones

---

## 🔌 Plugins

Los plugins extienden la funcionalidad. Actualmente incluimos:

### TrigonometryPlugin
- `sec(x)` - Secante
- `csc(x)` - Cosecante
- `cot(x)` - Cotangente
- `deg2rad(x)` - Grados a radianes
- `rad2deg(x)` - Radianes a grados

### StatisticsPlugin
- `mean(a, b, c, ...)` - Promedio
- `median(...)` - Mediana
- `sum(...)` - Suma
- `product(...)` - Producto

### LogarithmicPlugin
- `ln(x)` - Logaritmo natural
- `log(x, base)` - Logaritmo base personalizada
- `antilog(x, base)` - Antilogaritmo

---

## 📋 Cheat Sheet

```
# Suma/Resta
2 + 3 - 1

# Multiplicación/División
4 * 5 / 2

# Potencia (dos opciones)
2 ** 3
2 ^ 3

# Paréntesis (para cambiar precedencia)
(2 + 3) * 4

# Funciones
sin(x), cos(x), tan(x)
sqrt(x), exp(x), log(x)
abs(x), floor(x), ceil(x)
max(a, b, c), min(a, b, c)

# Comparadores
==, !=, <, >, <=, >=

# Operadores lógicos
and, or, not

# Constantes
pi, e, inf

# Variables
x = 5
x + 2
```

---

## ⚠️ Errores Comunes

### "Empty expression"
- **Problema:** No escribiste nada
- **Solución:** Escribe una expresión válida

### "Division by zero"
- **Problema:** Intentaste dividir por cero
- **Solución:** Verifica que el divisor no sea cero

### "Undefined variable: x"
- **Problema:** Usaste x sin definirla
- **Solución:** Primero asigna: `x = 5`

### "Undefined function: myfunc"
- **Problema:** Función no existe
- **Solución:** Usa una función válida de la lista

### "Unexpected token"
- **Problema:** Sintaxis inválida
- **Solución:** Revisa paréntesis y operadores

---

## 💡 Tips y Trucos

1. **Precisión**: Los decimales se muestran hasta 10 dígitos
2. **Booleanos**: Los valores lógicos se representan como 1 (verdadero) y 0 (falso)
3. **Radianes**: Las funciones trigonométricas usan radianes, no grados
4. **Variables Persistentes**: Las variables se mantienen hasta que limpies con "Limpiar"

---

## 🚀 Características Avanzadas

### Usando la API Python

```python
from src.plugins.engine import InterpreterEngine

engine = InterpreterEngine()

# Evaluación simple
print(engine.evaluate("2 + 3"))  # 5

# Variables
engine.set_variable("x", 10)
print(engine.evaluate("x ** 2"))  # 100

# Funciones personalizadas
engine.register_function("doble", lambda x: x * 2)
print(engine.evaluate("doble(5)"))  # 10

# Visualizar AST
print(engine.visualize_ast("2 + 3 * 4"))
```

---

## 📖 Documentación Completa

Consulta `docs/TECHNICAL.md` para:
- Referencia completa de API
- Arquitectura interna
- Guía de plugins
- Benchmarks

---

## 📞 Soporte

- 🐛 Reporta bugs en GitHub Issues
- 💬 Preguntas en Discussions
- 📧 Email: support@expressioninterpreter.com

---

**Happy Computing! 🎉**
