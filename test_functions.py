import unittest
from datetime import datetime
from unittest.mock import patch

import functions as f
import validations as v


# Las pruebas son funciones comunes: la consigna prohíbe declarar clases propias.
def prueba_01_precio_trimestral_valido():
    """Función: calcular_precio_final | Datos: 10000, 'Trimestral' | Esperado: 27000.0"""
    obtenido = f.calcular_precio_final(10000, "Trimestral")
    assert obtenido == 27000.0, f"Esperado 27000.0; obtenido {obtenido}"


def prueba_02_presupuesto_valido():
    """Función: armarPresupuesto | Datos: ['Roedores', 'Cucarachas'], 2 unidades | Esperado: Subtotales y totales correctos"""
    obtenido = f.armarPresupuesto(["Roedores", "Cucarachas"], 2)
    assert obtenido["subtotal_unidad"] == 22000
    assert obtenido["puntual_total"] == 44000
    assert obtenido["trimestral_total"] == 118800.0
    assert obtenido["trimestral_por_aplicacion"] == 19800.0


def prueba_03_vencimientos_validos():
    """Función: obtener_lista_vencimientos | Datos: Lista de 2 clientes, fecha 11/11/2026 | Esperado: 1 alerta, teléfono '2222222222'"""
    clientes = [
        {"number": "1111111111", "street": "A", "town": "Centro",
         "contract": "Trimestral", "date": "27/09/2026"},
        {"number": "2222222222", "street": "B", "town": "Centro",
         "contract": "Puntual", "date": "27/09/2026"},
    ]
    alertas, telefonos = f.obtener_lista_vencimientos(
        clientes, datetime(2026, 11, 11)
    )
    assert len(alertas) == 1
    assert telefonos == {"2222222222"}


def prueba_04_telefono_valido():
    """Función: validar_telefono | Datos: '1145678901' | Esperado: True"""
    obtenido = v.validar_telefono("1145678901")
    assert obtenido is True, f"Esperado True; obtenido {obtenido}"


def prueba_05_nombre_invalido():
    """Función: solo_letras | Datos: 'Juan123' | Esperado: False"""
    obtenido = v.solo_letras("Juan123")
    assert obtenido is False, f"Esperado False; obtenido {obtenido}"


def prueba_06_contrato_invalido():
    """Función: calcular_precio_final | Datos: 10000, 'Anual' | Esperado: Excepción ValueError"""
    try:
        f.calcular_precio_final(10000, "Anual")
    except ValueError:
        return
    raise AssertionError("Se esperaba ValueError para un contrato inexistente")


def prueba_07_fechas_invalidas():
    """Función: pedir_fecha_inicio | Datos: Fechas inválidas seguidas de '11/11/2026' | Esperado: Retorna '11/11/2026' tras reintentos"""
    entradas = ["31/02/2026", "2026-11-05", "11/11/2026"]
    with patch("builtins.input", side_effect=entradas) as entrada, \
         patch("builtins.print") as salida:
        obtenido = f.pedir_fecha_inicio()
    assert obtenido == "11/11/2026"
    assert entrada.call_count == 3
    assert salida.call_count == 10


def prueba_08_precio_cero_limite():
    """Función: calcular_precio_final | Datos: Precio 0, ambos contratos | Esperado: 0.0 y 0"""
    assert f.calcular_precio_final(0, "Trimestral") == 0.0
    assert f.calcular_precio_final(0, "Puntual") == 0


def prueba_09_presupuesto_vacio_limite():
    """Función: armarPresupuesto | Datos: Lista vacía [], 3 unidades | Esperado: Totales en 0"""
    obtenido = f.armarPresupuesto([], 3)
    assert obtenido["subtotal_unidad"] == 0
    assert obtenido["puntual_total"] == 0
    assert obtenido["trimestral_total"] == 0.0


def prueba_10_todos_reemplaza_anteriores():
    """Función: seleccionar_tratamientos | Datos: Selecciones previas seguidas de opción 'Todos' (5) | Esperado: ['Todos']"""
    with patch("builtins.input", side_effect=["1", "S", "5"]), \
         patch("builtins.print"):
        obtenido = f.seleccionar_tratamientos()
    assert obtenido == ["Todos"], f"Esperado ['Todos']; obtenido {obtenido}"


def load_tests(loader, tests, pattern):
    funciones = (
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
    return unittest.TestSuite(unittest.FunctionTestCase(funcion) for funcion in funciones)


if __name__ == "__main__":
    unittest.main(verbosity=2)
