"""
Script de demostración del intérprete
Muestra ejemplos de uso programático
"""

from src.plugins.engine import InterpreterEngine
from src.plugins import TrigonometryPlugin, StatisticsPlugin, LogarithmicPlugin
import math

def print_section(title):
    """Imprime un encabezado de sección"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}\n")

def demo():
    """Ejecuta una demostración del intérprete"""
    
    # Crear motor
    engine = InterpreterEngine()
    
    # =========================
    # 1. OPERACIONES BÁSICAS
    # =========================
    print_section("1. OPERACIONES ARITMÉTICAS BÁSICAS")
    
    examples = [
        ("2 + 3", "Suma"),
        ("10 - 4", "Resta"),
        ("3 * 7", "Multiplicación"),
        ("20 / 4", "División"),
        ("2 ** 3", "Potencia"),
        ("17 % 5", "Módulo"),
    ]
    
    for expr, desc in examples:
        result = engine.evaluate(expr)
        print(f"{expr:20} = {result:10.4f}  ({desc})")
    
    # =========================
    # 2. FUNCIONES MATEMÁTICAS
    # =========================
    print_section("2. FUNCIONES MATEMÁTICAS PREDEFINIDAS")
    
    examples = [
        ("sin(0)", "Seno de 0"),
        ("cos(pi)", "Coseno de π"),
        ("sin(pi/2)", "Seno de π/2"),
        ("sqrt(25)", "Raíz cuadrada"),
        ("log(10)", "Logaritmo natural de 10"),
        ("exp(1)", "e elevado a 1"),
        ("abs(-5)", "Valor absoluto"),
        ("floor(3.7)", "Piso"),
        ("ceil(3.2)", "Techo"),
    ]
    
    for expr, desc in examples:
        try:
            result = engine.evaluate(expr)
            print(f"{expr:20} = {result:10.6f}  ({desc})")
        except Exception as e:
            print(f"{expr:20} = ERROR: {e}")
    
    # =========================
    # 3. EXPRESIONES COMPLEJAS
    # =========================
    print_section("3. EXPRESIONES COMPLEJAS")
    
    examples = [
        ("2 + 3 * 4", "Respeta precedencia"),
        ("(2 + 3) * 4", "Con paréntesis"),
        ("sin(pi/4) + cos(pi/4)", "Combinación de funciones"),
        ("sqrt(16) + sqrt(9)", "Múltiples funciones"),
        ("max(1, 5, 3, 2)", "Función de múltiples args"),
    ]
    
    for expr, desc in examples:
        result = engine.evaluate(expr)
        print(f"{expr:30} = {result:10.6f}  ({desc})")
    
    # =========================
    # 4. OPERADORES LÓGICOS Y COMPARADORES
    # =========================
    print_section("4. OPERADORES LÓGICOS Y COMPARADORES")
    
    examples = [
        ("5 > 3", "5 es mayor que 3"),
        ("5 == 5", "5 igual a 5"),
        ("5 != 3", "5 distinto de 3"),
        ("5 >= 5", "5 mayor o igual a 5"),
        ("1 and 1", "AND lógico"),
        ("0 or 1", "OR lógico"),
        ("not 0", "NOT lógico"),
    ]
    
    for expr, desc in examples:
        result = engine.evaluate(expr)
        bool_val = "VERDADERO" if result else "FALSO"
        print(f"{expr:20} = {result}  ({bool_val:10} - {desc})")
    
    # =========================
    # 5. VARIABLES
    # =========================
    print_section("5. VARIABLES PERSONALIZADAS")
    
    print("Asignando variables...")
    engine.set_variable("x", 10)
    engine.set_variable("y", 20)
    engine.set_variable("z", 3.14)
    
    print("x = 10")
    print("y = 20")
    print("z = 3.14\n")
    
    examples = [
        "x + y",
        "x * y",
        "z ** 2",
        "sin(z)",
    ]
    
    for expr in examples:
        result = engine.evaluate(expr)
        print(f"{expr:20} = {result:10.6f}")
    
    # =========================
    # 6. FUNCIONES PERSONALIZADAS
    # =========================
    print_section("6. FUNCIONES PERSONALIZADAS")
    
    print("Registrando funciones personalizadas...")
    engine.register_function("doble", lambda x: x * 2)
    engine.register_function("cuadrado", lambda x: x ** 2)
    engine.register_function("cubo", lambda x: x ** 3)
    engine.register_function("hipotenusa", lambda a, b: (a**2 + b**2) ** 0.5)
    
    print("doble(x) = 2x")
    print("cuadrado(x) = x^2")
    print("cubo(x) = x^3")
    print("hipotenusa(a, b) = sqrt(a^2 + b^2)\n")
    
    examples = [
        ("doble(5)", "Doble de 5"),
        ("cuadrado(4)", "Cuadrado de 4"),
        ("cubo(3)", "Cubo de 3"),
        ("hipotenusa(3, 4)", "Hipotenusa de 3, 4"),
    ]
    
    for expr, desc in examples:
        result = engine.evaluate(expr)
        print(f"{expr:25} = {result:10.6f}  ({desc})")
    
    # =========================
    # 7. PLUGINS
    # =========================
    print_section("7. PLUGINS EXTENDIDOS")
    
    print("Cargando plugins...")
    engine.load_plugin(TrigonometryPlugin())
    engine.load_plugin(StatisticsPlugin())
    engine.load_plugin(LogarithmicPlugin())
    
    plugins = engine.get_plugins()
    for name, plugin in plugins.items():
        print(f"  ✓ {name}: {plugin.description}")
    
    print("\nFunciones del plugin de trigonometría:")
    examples = [
        ("deg2rad(180)", "Grados a radianes"),
        ("rad2deg(pi)", "Radianes a grados"),
        ("sec(0)", "Secante de 0"),
    ]
    
    for expr, desc in examples:
        result = engine.evaluate(expr)
        print(f"  {expr:25} = {result:10.6f}  ({desc})")
    
    print("\nFunciones del plugin de estadística:")
    examples = [
        ("max(1, 5, 3, 2)", "Máximo"),
        ("min(1, 5, 3, 2)", "Mínimo"),
        ("sum(1, 2, 3, 4, 5)", "Suma"),
        ("mean(2, 4, 6)", "Promedio"),
    ]
    
    for expr, desc in examples:
        result = engine.evaluate(expr)
        print(f"  {expr:25} = {result:10.6f}  ({desc})")
    
    # =========================
    # 8. VISUALIZACIÓN DE AST
    # =========================
    print_section("8. VISUALIZACIÓN DEL ÁRBOL SINTÁCTICO (AST)")
    
    expr = "2 + 3 * 4"
    print(f"Expresión: {expr}\n")
    print("Árbol Sintáctico Textual:")
    print("-" * 40)
    print(engine.visualize_ast(expr))
    
    print("\n" + "-" * 40)
    print("Formato DOT (Graphviz):")
    print("-" * 40)
    print(engine.get_ast_dot(expr))
    
    # =========================
    # 9. INFORMACIÓN DEL MOTOR
    # =========================
    print_section("9. INFORMACIÓN DEL MOTOR")
    
    functions = engine.get_available_functions()
    print(f"Funciones disponibles: {len(functions)}")
    print(f"Funciones: {', '.join(functions[:10])}...")
    
    variables = engine.get_variables()
    print(f"\nVariables en contexto: {len(variables)}")
    for name, value in list(variables.items())[:5]:
        print(f"  {name:15} = {value}")
    
    plugins = engine.get_plugins()
    print(f"\nPlugins cargados: {len(plugins)}")
    for name in plugins:
        print(f"  ✓ {name}")
    
    # =========================
    # FIN
    # =========================
    print_section("DEMOSTRACION COMPLETADA")
    print("¡Gracias por usar el Intérprete Extensible de Expresiones!\n")

if __name__ == "__main__":
    try:
        demo()
    except Exception as e:
        print(f"\nError en demostracion: {e}")
        import traceback
        traceback.print_exc()
