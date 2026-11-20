"""Módulo de definición de la clase Perfil para el optimizador de corte."""

from typing import List
from modelos.pieza import Pieza


class Perfil:
    """Representa un perfil o barra industrial donde se ubican las piezas cortadas."""

    def __init__(self, longitud_maxima: float) -> None:
        """Inicializa un perfil con una longitud máxima disponible.

        Args:
            longitud_maxima: Longitud total del perfil en milímetros (debe ser mayor que cero).

        Raises:
            TypeError: Si longitud_maxima no es numérica.
            ValueError: Si longitud_maxima <= 0.
        """
        if not isinstance(longitud_maxima, (int, float)) or isinstance(longitud_maxima, bool):
            raise TypeError("La longitud máxima debe ser un valor numérico (int o float).")
        if longitud_maxima <= 0:
            raise ValueError("La longitud máxima debe ser un número positivo mayor que cero.")

        self.longitud_maxima = longitud_maxima
        self.piezas: List[Pieza] = []

    def agregar_pieza(self, pieza: Pieza) -> None:
        """Agrega una pieza individual a la lista de piezas del perfil.

        Args:
            pieza: Objeto Pieza que representa una pieza individual.

        Raises:
            TypeError: Si el argumento no es una instancia de Pieza o carece de longitud numérica.
        """
        if not hasattr(pieza, "longitud") or not isinstance(getattr(pieza, "longitud"), (int, float)):
            raise TypeError("Se debe agregar una instancia válida de Pieza con atributo 'longitud' numérico.")

        self.piezas.append(pieza)

    def calcular_longitud_ocupada(self) -> float:
        """Devuelve la suma de las longitudes de las piezas individuales agregadas."""
        return sum(p.longitud for p in self.piezas)

    def calcular_espacio_sobrante(self) -> float:
        """Devuelve la longitud máxima del perfil menos la longitud ocupada."""
        return self.longitud_maxima - self.calcular_longitud_ocupada()

    def __repr__(self) -> str:
        return (
            f"Perfil(longitud_maxima={self.longitud_maxima}, "
            f"piezas={len(self.piezas)}, "
            f"ocupado={self.calcular_longitud_ocupada()}, "
            f"sobrante={self.calcular_espacio_sobrante()})"
        )
