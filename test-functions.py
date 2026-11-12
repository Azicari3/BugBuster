import unittest
from datetime import datetime
from unittest.mock import patch

import functions as f
import validations as v


class TestBugBuster(unittest.TestCase):

    # ---------- Casos validos ----------
    def test_01_telefono_valido(self):
        self.assertTrue(v.validar_telefono("1145678901"))

    def test_02_nombre_con_espacios_y_acentos(self):
        self.assertTrue(v.solo_letras("José Núñez Pérez"))

    def test_03_precio_puntual(self):
        self.assertEqual(f.calcular_precio_final(10000, "Puntual"), 10000)

    def test_04_precio_trimestral(self):
        # 10000 * 3 aplicaciones * 0.90 de descuento = 27000
        self.assertAlmostEqual(f.calcular_precio_final(10000, "Trimestral"), 27000)

    # ---------- Casos invalidos ----------
    def test_05_telefono_invalido(self):
        self.assertFalse(v.validar_telefono("11abc67890"))
        self.assertFalse(v.validar_telefono("12345"))

    def test_06_texto_vacio_o_solo_espacios(self):
        self.assertFalse(v.solo_letras(""))
        self.assertFalse(v.solo_letras("     "))

    def test_07_contrato_inexistente(self):
        with self.assertRaises(ValueError):
            f.calcular_precio_final(10000, "Anual")

    # ---------- Casos limite ----------
    def test_08_subtotal_lista_vacia(self):
        self.assertEqual(f.calcularSubtotal([]), 0)

    def test_09_vencimiento_exacto_a_los_30_dias(self):
        clientes = [{
            "number": "1145678901",
            "street": "Calle Falsa",
            "town": "Centro",
            "contract": "Puntual",
            "date": "12/10/2026",
        }]
        hoy = datetime(2026, 11, 11)  # exactamente 30 dias despues
        alertas, telefonos = f.obtener_lista_vencimientos(clientes, hoy)
        self.assertEqual(len(alertas), 1)
        self.assertIn("1145678901", telefonos)

    # ---------- Caso adicional ----------
    def test_10_todos_reemplaza_tratamientos_anteriores(self):
        # Elige 1 (Roedores), S (agregar otro), 5 (Todos)
        with patch("builtins.input", side_effect=["1", "S", "5"]), \
             patch("builtins.print"):
            resultado = f.seleccionar_tratamientos()
        self.assertEqual(resultado, ["Todos"])


if __name__ == "__main__":
    unittest.main()