"""Módulo de definición de la clase Pieza para el optimizador de corte."""


class Pieza:
    """Representa una pieza requerida para el corte, con su longitud y cantidad."""

    def __init__(self, longitud: float, cantidad: int = 1) -> None:
        """Inicializa una pieza de material.

        Args:
            longitud: Longitud de la pieza en milímetros (debe ser mayor que cero).
            cantidad: Cantidad de piezas requeridas (por defecto 1, entero >= 1).

        Raises:
            TypeError: Si la longitud no es numérica o la cantidad no es un entero.
            ValueError: Si la longitud <= 0 o la cantidad < 1.
        """
        # Validación de tipo y valor para longitud (en milímetros)
        if not isinstance(longitud, (int, float)) or isinstance(longitud, bool):
            raise TypeError("La longitud debe ser un valor numérico (int o float).")
        if longitud <= 0:
            raise ValueError("La longitud debe ser un número positivo mayor que cero.")

        # Validación de tipo y valor para cantidad
        if not isinstance(cantidad, int) or isinstance(cantidad, bool):
            raise TypeError("La cantidad debe ser un número entero.")
        if cantidad < 1:
            raise ValueError("La cantidad debe ser un entero mayor o igual a 1.")

        self.longitud = longitud
        self.cantidad = cantidad

    def __repr__(self) -> str:
        return f"Pieza(longitud={self.longitud}, cantidad={self.cantidad})"
