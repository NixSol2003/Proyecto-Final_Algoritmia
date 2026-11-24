"""Punto de entrada principal para el Optimizador de Corte de Materiales Industriales.

Inicia la ventana de la interfaz gráfica y ejecuta el bucle de eventos principal.
"""
from interfaz.ventana import VentanaPrincipal


def main() -> None:
    """Crea la aplicación principal y ejecuta el bucle de eventos."""
    app = VentanaPrincipal()
    app.mainloop()


if __name__ == "__main__":
    main()
