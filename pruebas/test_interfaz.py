"""Pruebas de interfaz gráfica e integración para el Optimizador de Corte.

Valida el comportamiento de la ventana principal, gestión dinámica de filas,
flujo de cálculo con el contrato de integración, manejo de errores y actualización
de gráficas y métricas.
"""
import unittest
from interfaz.ventana import VentanaPrincipal


class TestInterfazIntegracion(unittest.TestCase):
    """Casos de prueba para la interfaz gráfica y su integración con los módulos."""

    def setUp(self) -> None:
        """Inicializa una instancia de la ventana en modo oculto para pruebas."""
        self.app = VentanaPrincipal()
        self.app.withdraw()  # Ocultar ventana durante la ejecución de pruebas

    def tearDown(self) -> None:
        """Destruye la ventana y libera los recursos del bucle gráfico."""
        try:
            self.app.update_idletasks()
            self.app.update()
        except Exception:
            pass
        self.app.destroy()

    def _limpiar_filas(self) -> None:
        """Helper para remover todas las filas creadas por defecto."""
        while self.app.filas_piezas:
            fila = self.app.filas_piezas[0]
            self.app.eliminar_fila(fila["frame"])

    def test_agregar_fila(self) -> None:
        """Prueba que se puedan agregar filas de piezas dinámicamente."""
        self._limpiar_filas()
        self.assertEqual(len(self.app.filas_piezas), 0)

        fila1 = self.app.agregar_fila(longitud_def="1000", cantidad_def="2")
        self.assertEqual(len(self.app.filas_piezas), 1)
        self.assertEqual(fila1["entry_longitud"].get(), "1000")
        self.assertEqual(fila1["entry_cantidad"].get(), "2")
        self.assertEqual(fila1["lbl_num"].cget("text"), "1")

        fila2 = self.app.agregar_fila(longitud_def="2500", cantidad_def="1")
        self.assertEqual(len(self.app.filas_piezas), 2)
        self.assertEqual(fila2["lbl_num"].cget("text"), "2")

    def test_eliminar_fila(self) -> None:
        """Prueba que se pueda eliminar una fila específica y se renombren las restantes."""
        self._limpiar_filas()
        f1 = self.app.agregar_fila(longitud_def="1000", cantidad_def="1")
        f2 = self.app.agregar_fila(longitud_def="2000", cantidad_def="1")
        f3 = self.app.agregar_fila(longitud_def="3000", cantidad_def="1")
        self.assertEqual(len(self.app.filas_piezas), 3)

        # Eliminar la fila intermedia (f2)
        self.app.eliminar_fila(f2["frame"])
        self.assertEqual(len(self.app.filas_piezas), 2)

        # Comprobar re-enumeración
        self.assertEqual(self.app.filas_piezas[0]["lbl_num"].cget("text"), "1")
        self.assertEqual(self.app.filas_piezas[0]["entry_longitud"].get(), "1000")
        self.assertEqual(self.app.filas_piezas[1]["lbl_num"].cget("text"), "2")
        self.assertEqual(self.app.filas_piezas[1]["entry_longitud"].get(), "3000")

    def test_calculo_datos_validos(self) -> None:
        """Prueba el cálculo de optimización con datos válidos y el contrato de resultados."""
        self._limpiar_filas()
        self.app.entry_longitud_perfil.delete(0, "end")
        self.app.entry_longitud_perfil.insert(0, "6000")

        # Piezas: 2 de 2000 y 1 de 1500 (total = 5500 mm <= 6000 mm -> 1 perfil)
        self.app.agregar_fila(longitud_def="2000", cantidad_def="2")
        self.app.agregar_fila(longitud_def="1500", cantidad_def="1")

        self.app.calcular_corte()

        res = self.app.ultimo_resultado
        self.assertIsNotNone(res)
        self.assertIn("perfiles", res)
        self.assertIn("numero_perfiles", res)
        self.assertIn("material_disponible", res)
        self.assertIn("material_aprovechado", res)
        self.assertIn("desperdicio", res)
        self.assertIn("porcentaje_desperdicio", res)

        self.assertEqual(res["numero_perfiles"], 1)
        self.assertEqual(res["material_disponible"], 6000.0)
        self.assertEqual(res["material_aprovechado"], 5500.0)
        self.assertEqual(res["desperdicio"], 500.0)
        self.assertAlmostEqual(res["porcentaje_desperdicio"], (500.0 / 6000.0) * 100, places=2)

        # Verificar actualización de las 6 tarjetas en la interfaz
        self.assertEqual(self.app.card_perfiles["valor"].cget("text"), "1")
        self.assertEqual(self.app.card_piezas["valor"].cget("text"), "3")
        self.assertIn("6,000.0 mm", self.app.card_disponible["valor"].cget("text"))
        self.assertIn("5,500.0 mm", self.app.card_aprovechado["valor"].cget("text"))
        self.assertIn("500.0 mm", self.app.card_desperdicio["valor"].cget("text"))
        self.assertIn("8.33 %", self.app.card_pct_desperdicio["valor"].cget("text"))

    def test_actualizacion_tras_cambiar_datos(self) -> None:
        """Prueba que la interfaz actualice resultados y gráfica al modificar datos y recalcular."""
        self._limpiar_filas()
        self.app.entry_longitud_perfil.delete(0, "end")
        self.app.entry_longitud_perfil.insert(0, "6000")

        # Primer cálculo: 1 perfil
        self.app.agregar_fila(longitud_def="3000", cantidad_def="1")
        self.app.calcular_corte()
        self.assertEqual(self.app.ultimo_resultado["numero_perfiles"], 1)

        # Modificar datos: agregar más piezas para requerir 2 perfiles
        self.app.agregar_fila(longitud_def="4000", cantidad_def="1")
        self.app.calcular_corte()

        res2 = self.app.ultimo_resultado
        self.assertEqual(res2["numero_perfiles"], 2)
        self.assertEqual(res2["material_disponible"], 12000.0)
        self.assertEqual(res2["material_aprovechado"], 7000.0)
        self.assertEqual(res2["desperdicio"], 5000.0)

        # Comprobar actualización visual
        self.assertEqual(self.app.card_perfiles["valor"].cget("text"), "2")

    def test_entradas_vacias_o_invalidas(self) -> None:
        """Prueba que el sistema muestre mensajes claros y comprensibles ante datos erróneos."""
        # 1. Longitud comercial vacía
        self.app.entry_longitud_perfil.delete(0, "end")
        self.app.calcular_corte()
        self.assertTrue(len(self.app.lbl_mensaje.cget("text")) > 0)
        self.assertEqual(self.app.lbl_mensaje.cget("text_color"), "#EF4444")

        # 2. Longitud comercial no numérica
        self.app.entry_longitud_perfil.insert(0, "invalido")
        self.app.calcular_corte()
        self.assertIn("número válido", self.app.lbl_mensaje.cget("text").lower())

        # 3. Longitud comercial menor o igual a cero
        self.app.entry_longitud_perfil.delete(0, "end")
        self.app.entry_longitud_perfil.insert(0, "-100")
        self.app.calcular_corte()
        self.assertTrue(len(self.app.lbl_mensaje.cget("text")) > 0)

        # 4. Longitud comercial válida pero pieza supera el tamaño del perfil
        self.app.entry_longitud_perfil.delete(0, "end")
        self.app.entry_longitud_perfil.insert(0, "5000")
        self._limpiar_filas()
        self.app.agregar_fila(longitud_def="6000", cantidad_def="1")
        self.app.calcular_corte()
        mensaje = self.app.lbl_mensaje.cget("text").lower()
        self.assertTrue(
        "supera" in mensaje or "excede" in mensaje or "mayor" in mensaje
        )

        # 5. Cantidad de pieza vacía o inválida
        self._limpiar_filas()
        self.app.agregar_fila(longitud_def="2000", cantidad_def="abc")
        self.app.calcular_corte()
        self.assertIn("entero", self.app.lbl_mensaje.cget("text").lower())

    def test_grafica_actualizada_con_perfiles(self) -> None:
        """Comprueba que la gráfica se actualice y represente todos los perfiles calculados."""
        self._limpiar_filas()
        self.app.entry_longitud_perfil.delete(0, "end")
        self.app.entry_longitud_perfil.insert(0, "6000")

        # Configurar piezas para generar exactamente 2 perfiles
        # Perfil 1: 4000 mm + 1500 mm = 5500 mm (500 mm sobrante)
        # Perfil 2: 3500 mm (2500 mm sobrante)
        self.app.agregar_fila(longitud_def="4000", cantidad_def="1")
        self.app.agregar_fila(longitud_def="3500", cantidad_def="1")
        self.app.agregar_fila(longitud_def="1500", cantidad_def="1")

        self.app.calcular_corte()

        # Verificar etiquetas en el eje Y de la gráfica Matplotlib
        etiquetas_y = [item.get_text() for item in self.app.ax.get_yticklabels()]
        self.assertEqual(len(etiquetas_y), 2)
        self.assertTrue(any("Perfil 1" in e for e in etiquetas_y))
        self.assertTrue(any("Perfil 2" in e for e in etiquetas_y))


if __name__ == "__main__":
    unittest.main()
