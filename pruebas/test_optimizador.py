"""Pruebas unitarias para el módulo del optimizador First Fit Decreasing."""

import unittest
from modelos.pieza import Pieza
from logica.optimizador import OptimizadorCorte


class TestOptimizador(unittest.TestCase):
    """Casos de prueba para OptimizadorCorte y su método first_fit_decreasing()."""

    def test_un_perfil_suficiente(self) -> None:
        """Comprueba que piezas cuya suma <= longitud_maxima quepan en 1 solo perfil."""
        piezas = [
            Pieza(longitud=2000, cantidad=1),
            Pieza(longitud=1500, cantidad=1),
            Pieza(longitud=1000, cantidad=1),
        ]
        optimizador = OptimizadorCorte(longitud_maxima=6000, piezas=piezas)
        resultado = optimizador.first_fit_decreasing()

        self.assertEqual(resultado["numero_perfiles"], 1)
        self.assertEqual(len(resultado["perfiles"]), 1)
        self.assertEqual(resultado["material_disponible"], 6000)
        self.assertEqual(resultado["material_aprovechado"], 4500)
        self.assertEqual(resultado["desperdicio"], 1500)
        self.assertAlmostEqual(resultado["porcentaje_desperdicio"], 25.0, places=2)

    def test_varios_perfiles(self) -> None:
        """Comprueba el empaquetamiento cuando se requieren múltiples perfiles."""
        piezas = [
            Pieza(longitud=4000, cantidad=1),
            Pieza(longitud=3000, cantidad=1),
            Pieza(longitud=2500, cantidad=1),
            Pieza(longitud=2000, cantidad=1),
        ]
        optimizador = OptimizadorCorte(longitud_maxima=6000, piezas=piezas)
        resultado = optimizador.first_fit_decreasing()

        # En FFD: orden [4000, 3000, 2500, 2000]
        # Perfil 1: 4000 + 2000 = 6000
        # Perfil 2: 3000 + 2500 = 5500
        self.assertEqual(resultado["numero_perfiles"], 2)
        self.assertEqual(resultado["material_disponible"], 12000)
        self.assertEqual(resultado["material_aprovechado"], 11500)
        self.assertEqual(resultado["desperdicio"], 500)
        self.assertAlmostEqual(resultado["porcentaje_desperdicio"], (500 / 12000) * 100, places=2)

    def test_pieza_longitud_igual_al_perfil(self) -> None:
        """Comprueba que una pieza del tamaño exacto del perfil ocupe 1 perfil entero sin desperdicio."""
        piezas = [Pieza(longitud=6000, cantidad=1)]
        optimizador = OptimizadorCorte(longitud_maxima=6000, piezas=piezas)
        resultado = optimizador.first_fit_decreasing()

        self.assertEqual(resultado["numero_perfiles"], 1)
        self.assertEqual(resultado["material_disponible"], 6000)
        self.assertEqual(resultado["material_aprovechado"], 6000)
        self.assertEqual(resultado["desperdicio"], 0)
        self.assertEqual(resultado["porcentaje_desperdicio"], 0.0)
        self.assertEqual(resultado["perfiles"][0].calcular_espacio_sobrante(), 0)

    def test_cantidades_repetidas_expansion(self) -> None:
        """Verifica que una pieza con cantidad > 1 se expanda en unidades individuales."""
        piezas = [Pieza(longitud=2000, cantidad=5)]
        optimizador = OptimizadorCorte(longitud_maxima=6000, piezas=piezas)
        resultado = optimizador.first_fit_decreasing()

        # 5 piezas de 2000 mm en perfiles de 6000 mm:
        # Perfil 1: 3 piezas = 6000 mm
        # Perfil 2: 2 piezas = 4000 mm (sobrante 2000 mm)
        self.assertEqual(resultado["numero_perfiles"], 2)
        self.assertEqual(len(resultado["perfiles"][0].piezas), 3)
        self.assertEqual(len(resultado["perfiles"][1].piezas), 2)
        self.assertEqual(resultado["material_aprovechado"], 10000)

    def test_conservacion_numero_total_piezas(self) -> None:
        """Verifica que ninguna pieza se pierda ni se duplique tras la optimización."""
        piezas = [
            Pieza(longitud=1200, cantidad=4),
            Pieza(longitud=2500, cantidad=3),
            Pieza(longitud=800, cantidad=2),
        ]
        total_esperado = (4 * 1) + (3 * 1) + (2 * 1)  # 9 piezas individuales

        optimizador = OptimizadorCorte(longitud_maxima=6000, piezas=piezas)
        resultado = optimizador.first_fit_decreasing()

        total_ubicadas = sum(len(perfil.piezas) for perfil in resultado["perfiles"])
        self.assertEqual(total_ubicadas, total_esperado)

    def test_ningun_perfil_sobrellenado(self) -> None:
        """Garantiza que la longitud ocupada de cada perfil nunca supere su longitud máxima."""
        piezas = [
            Pieza(longitud=3100, cantidad=2),
            Pieza(longitud=2900, cantidad=3),
            Pieza(longitud=1500, cantidad=4),
        ]
        longitud_maxima = 6000
        optimizador = OptimizadorCorte(longitud_maxima=longitud_maxima, piezas=piezas)
        resultado = optimizador.first_fit_decreasing()

        for indice, perfil in enumerate(resultado["perfiles"]):
            longitud_ocupada = perfil.calcular_longitud_ocupada()
            espacio_sobrante = perfil.calcular_espacio_sobrante()

            self.assertLessEqual(
                longitud_ocupada,
                longitud_maxima,
                f"El perfil {indice} superó la capacidad máxima.",
            )
            self.assertGreaterEqual(
                espacio_sobrante,
                0,
                f"El perfil {indice} tiene espacio sobrante negativo.",
            )
            self.assertEqual(longitud_ocupada + espacio_sobrante, longitud_maxima)

    def test_calculos_metricas_globales(self) -> None:
        """Verifica la consistencia matemática de las métricas devueltas."""
        piezas = [
            Pieza(longitud=3500, cantidad=2),
            Pieza(longitud=1500, cantidad=1),
        ]
        optimizador = OptimizadorCorte(longitud_maxima=6000, piezas=piezas)
        res = optimizador.first_fit_decreasing()

        self.assertEqual(
            res["material_disponible"],
            res["numero_perfiles"] * 6000,
        )
        self.assertEqual(
            res["desperdicio"],
            res["material_disponible"] - res["material_aprovechado"],
        )
        self.assertAlmostEqual(
            res["porcentaje_desperdicio"],
            (res["desperdicio"] / res["material_disponible"]) * 100,
            places=4,
        )

    def test_lista_vacia(self) -> None:
        """Verifica que sin piezas no se generen perfiles ni haya división por cero."""
        optimizador = OptimizadorCorte(longitud_maxima=6000, piezas=[])
        resultado = optimizador.first_fit_decreasing()

        self.assertEqual(resultado["numero_perfiles"], 0)
        self.assertEqual(resultado["material_disponible"], 0)
        self.assertEqual(resultado["material_aprovechado"], 0)
        self.assertEqual(resultado["desperdicio"], 0)
        self.assertEqual(resultado["porcentaje_desperdicio"], 0.0)


if __name__ == "__main__":
    unittest.main()
