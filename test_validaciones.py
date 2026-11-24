"""Pruebas unitarias para el módulo de validaciones."""

import math
import unittest
from logica.validaciones import validar_datos


class TestValidaciones(unittest.TestCase):
    """Casos de prueba para validar_datos()."""

    def test_entrada_valida_correcta(self) -> None:
        """Verifica que una entrada bien formada pase la validación."""
        longitud_maxima = 6000.0
        piezas = [(2000.0, 2), (1500.0, 1), (500.0, 3)]
        self.assertTrue(validar_datos(longitud_maxima, piezas))

    def test_pieza_exactamente_igual_a_longitud_comercial(self) -> None:
        """Una pieza con longitud exactamente igual a la barra comercial debe ser válida."""
        self.assertTrue(validar_datos(6000, [(6000, 1)]))
        self.assertTrue(validar_datos(6000.0, [(6000.0, 2)]))

    def test_lista_piezas_vacia_o_invalida(self) -> None:
        """Rechaza si la lista de piezas está vacía o no es una colección."""
        with self.assertRaises(ValueError):
            validar_datos(6000, [])
        with self.assertRaises(ValueError):
            validar_datos(6000, None)
        with self.assertRaises(ValueError):
            validar_datos(6000, 123)

    def test_longitud_comercial_invalida(self) -> None:
        """Rechaza longitud comercial cero, negativa, texto, booleano, NaN o infinito."""
        piezas_validas = [(1000, 1)]

        # Cero o negativa
        with self.assertRaises(ValueError):
            validar_datos(0, piezas_validas)
        with self.assertRaises(ValueError):
            validar_datos(-500, piezas_validas)

        # No numérica o booleana
        with self.assertRaises(ValueError):
            validar_datos("6000", piezas_validas)
        with self.assertRaises(ValueError):
            validar_datos(True, piezas_validas)
        with self.assertRaises(ValueError):
            validar_datos(False, piezas_validas)

        # NaN o infinito
        with self.assertRaises(ValueError):
            validar_datos(float("nan"), piezas_validas)
        with self.assertRaises(ValueError):
            validar_datos(float("inf"), piezas_validas)
        with self.assertRaises(ValueError):
            validar_datos(float("-inf"), piezas_validas)

    def test_longitud_pieza_invalida(self) -> None:
        """Rechaza longitud de pieza cero, negativa, texto, booleano, NaN o infinito."""
        # Cero o negativa
        with self.assertRaises(ValueError):
            validar_datos(6000, [(0, 1)])
        with self.assertRaises(ValueError):
            validar_datos(6000, [(-200, 1)])

        # No numérica o booleana
        with self.assertRaises(ValueError):
            validar_datos(6000, [("1500", 1)])
        with self.assertRaises(ValueError):
            validar_datos(6000, [(True, 1)])
        with self.assertRaises(ValueError):
            validar_datos(6000, [(False, 1)])

        # NaN o infinito
        with self.assertRaises(ValueError):
            validar_datos(6000, [(float("nan"), 1)])
        with self.assertRaises(ValueError):
            validar_datos(6000, [(float("inf"), 1)])

    def test_pieza_mayor_que_perfil(self) -> None:
        """Rechaza piezas con longitud mayor que la longitud comercial."""
        with self.assertRaises(ValueError):
            validar_datos(6000, [(6001, 1)])
        with self.assertRaises(ValueError):
            validar_datos(6000.0, [(6000.1, 1)])

    def test_cantidad_invalida(self) -> None:
        """Rechaza cantidades no enteras, cero, negativas, booleanas o strings."""
        # Cero o negativas
        with self.assertRaises(ValueError):
            validar_datos(6000, [(1000, 0)])
        with self.assertRaises(ValueError):
            validar_datos(6000, [(1000, -3)])

        # Decimal (float)
        with self.assertRaises(ValueError):
            validar_datos(6000, [(1000, 2.5)])

        # Booleana
        with self.assertRaises(ValueError):
            validar_datos(6000, [(1000, True)])
        with self.assertRaises(ValueError):
            validar_datos(6000, [(1000, False)])

        # Texto
        with self.assertRaises(ValueError):
            validar_datos(6000, [(1000, "5")])

    def test_formato_tupla_incorrecto(self) -> None:
        """Rechaza elementos que no sean tuplas de longitud 2."""
        with self.assertRaises(ValueError):
            validar_datos(6000, [(1000,)])
        with self.assertRaises(ValueError):
            validar_datos(6000, [(1000, 2, 500)])
        with self.assertRaises(ValueError):
            validar_datos(6000, ["no_es_tupla"])


if __name__ == "__main__":
    unittest.main()
