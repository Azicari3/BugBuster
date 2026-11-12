from datetime import datetime

import functions as f
import validations as v


# Las pruebas son funciones comunes con assert; no se usan clases ni módulos de testing.

def verificar(funcion, datos, esperado, obtenido):
    """Muestra función, datos, esperado, obtenido y resultado; luego valida."""
    aprobada = obtenido == esperado
    print(f"\n  Función : {funcion}")
    print(f"  Datos   : {datos}")
    print(f"  Esperado: {esperado}")
    print(f"  Obtenido: {obtenido}")
    print(f"  Resultado: {'APROBADA' if aprobada else 'NO APROBADA'}")
    assert aprobada, f"Esperado {esperado}; obtenido {obtenido}"


def simular_entradas(entradas):
    """Reemplaza input() y print() solo dentro de functions.py (sin importar módulos extra)."""
    cola = list(entradas)
    f.input = lambda mensaje="": cola.pop(0)
    f.print = lambda *args, **kwargs: None


def restaurar_entradas():
    """Vuelve a usar el input() y print() reales de Python."""
    del f.input
    del f.print


# ---------------- 4 casos válidos ----------------

def prueba_01_precio_trimestral_valido():
    """Función: calcular_precio_final | Datos: 10000, 'Trimestral' | Esperado: 27000.0"""
    obtenido = f.calcular_precio_final(10000, "Trimestral")
    verificar("calcular_precio_final", "10000, 'Trimestral'", 27000.0, obtenido)


def prueba_02_presupuesto_valido():
    """Función: armarPresupuesto | Datos: ['Roedores', 'Cucarachas'], 2 unidades | Esperado: Subtotales y totales correctos"""
    p = f.armarPresupuesto(["Roedores", "Cucarachas"], 2)
    obtenido = (p["subtotal_unidad"], p["puntual_total"],
                p["trimestral_total"], p["trimestral_por_aplicacion"])
    verificar("armarPresupuesto", "['Roedores', 'Cucarachas'], 2 unidades",
              (22000, 44000, 118800.0, 19800.0), obtenido)


def prueba_03_vencimientos_validos():
    """Función: obtener_lista_vencimientos | Datos: 2 clientes, fecha 11/11/2026 | Esperado: 1 alerta, teléfono '2222222222'"""
    clientes = [
        {"number": "1111111111", "street": "A", "town": "Centro",
         "contract": "Trimestral", "date": "27/09/2026"},
        {"number": "2222222222", "street": "B", "town": "Centro",
         "contract": "Puntual", "date": "27/09/2026"},
    ]
    alertas, telefonos = f.obtener_lista_vencimientos(clientes, datetime(2026, 11, 11))
    verificar("obtener_lista_vencimientos",
              "Trimestral y Puntual iniciados el 27/09/2026, consulta 11/11/2026",
              (1, {"2222222222"}), (len(alertas), telefonos))


def prueba_04_telefono_valido():
    """Función: validar_telefono | Datos: '1145678901' | Esperado: True"""
    obtenido = v.validar_telefono("1145678901")
    verificar("validar_telefono", "'1145678901'", True, obtenido)


# ---------------- 3 casos inválidos ----------------

def prueba_05_nombre_invalido():
    """Función: solo_letras | Datos: 'Juan123' | Esperado: False"""
    obtenido = v.solo_letras("Juan123")
    verificar("solo_letras", "'Juan123'", False, obtenido)


def prueba_06_contrato_invalido():
    """Función: calcular_precio_final | Datos: 10000, 'Anual' | Esperado: ValueError"""
    obtenido = "No lanzó excepción"
    try:
        f.calcular_precio_final(10000, "Anual")
    except ValueError:
        obtenido = "ValueError"
    verificar("calcular_precio_final", "10000, 'Anual'", "ValueError", obtenido)


def prueba_07_fechas_invalidas():
    """Función: pedir_fecha_inicio | Datos: '31/02/2026', '2026-11-05', '11/11/2026' | Esperado: '11/11/2026' tras reintentos"""
    simular_entradas(["31/02/2026", "2026-11-05", "11/11/2026"])
    try:
        obtenido = f.pedir_fecha_inicio()
    finally:
        restaurar_entradas()
    verificar("pedir_fecha_inicio", "'31/02/2026', '2026-11-05', '11/11/2026'",
              "11/11/2026", obtenido)


# ---------------- 2 casos límite ----------------

def prueba_08_precio_cero_limite():
    """Función: calcular_precio_final | Datos: precio 0, ambos contratos | Esperado: (0.0, 0)"""
    obtenido = (f.calcular_precio_final(0, "Trimestral"), f.calcular_precio_final(0, "Puntual"))
    verificar("calcular_precio_final", "0 con 'Trimestral' y con 'Puntual'", (0.0, 0), obtenido)


def prueba_09_presupuesto_vacio_limite():
    """Función: armarPresupuesto | Datos: lista vacía, 3 unidades | Esperado: totales en 0"""
    p = f.armarPresupuesto([], 3)
    obtenido = (p["subtotal_unidad"], p["puntual_total"], p["trimestral_total"])
    verificar("armarPresupuesto", "[], 3 unidades", (0, 0, 0.0), obtenido)


# ---------------- 1 caso de la problemática ----------------

def prueba_10_todos_reemplaza_anteriores():
    """Función: seleccionar_tratamientos | Datos: '1', 'S', '5' | Esperado: ['Todos']"""
    simular_entradas(["1", "S", "5"])
    try:
        obtenido = f.seleccionar_tratamientos()
    finally:
        restaurar_entradas()
    verificar("seleccionar_tratamientos", "Roedores, agregar otro, luego 'Todos' (5)",
              ["Todos"], obtenido)


PRUEBAS = (
    prueba_01_precio_trimestral_valido,
    prueba_02_presupuesto_valido,
    prueba_03_vencimientos_validos,
    prueba_04_telefono_valido,
    prueba_05_nombre_invalido,
    prueba_06_contrato_invalido,
    prueba_07_fechas_invalidas,
    prueba_08_precio_cero_limite,
    prueba_09_presupuesto_vacio_limite,
    prueba_10_todos_reemplaza_anteriores,
)


def ejecutar_pruebas():
    """Ejecuta todas las pruebas, muestra cada resultado y un resumen final."""
    aprobadas = 0
    for prueba in PRUEBAS:
        print("\n" + "=" * 60)
        print(prueba.__name__)
        try:
            prueba()
            aprobadas += 1
        except AssertionError:
            pass  # verificar() ya informó el esperado, el obtenido y NO APROBADA
    print("\n" + "=" * 60)
    print(f"RESUMEN: {aprobadas} de {len(PRUEBAS)} pruebas aprobadas.")


if __name__ == "__main__":
    ejecutar_pruebas()
