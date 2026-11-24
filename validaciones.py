"""Módulo de validaciones de entrada para el optimizador de corte."""

import math
from typing import Any, List, Tuple


def validar_datos(longitud_maxima: Any, datos_piezas: Any) -> bool:
    """Valida los parámetros de entrada para el proceso de corte de perfiles.

    Args:
        longitud_maxima: Longitud comercial del perfil disponible en milímetros.
        datos_piezas: Lista de tuplas o listas con formato (longitud, cantidad).

    Returns:
        True si todos los datos cumplen con las restricciones del sistema.

    Raises:
        ValueError: Si algún parámetro no cumple con las restricciones de tipo o valor.
    """
    # 1. Validación de la longitud comercial (longitud_maxima)
    if isinstance(longitud_maxima, bool) or not isinstance(longitud_maxima, (int, float)):
        raise ValueError("La longitud comercial debe ser un valor numérico (int o float).")

    if math.isnan(longitud_maxima) or math.isinf(longitud_maxima):
        raise ValueError("La longitud comercial no puede ser NaN ni infinito.")

    if longitud_maxima <= 0:
        raise ValueError("La longitud comercial debe ser un número estrictamente mayor que cero.")

    # 2. Validación de la lista de piezas
    if datos_piezas is None or not isinstance(datos_piezas, (list, tuple)):
        raise ValueError("El parámetro 'datos_piezas' debe ser una lista o tupla de elementos.")

    if len(datos_piezas) == 0:
        raise ValueError("La lista de piezas a cortar no puede estar vacía.")

    # 3. Validación de cada pieza individual
    for indice, item in enumerate(datos_piezas):
        # Comprobar formato de tupla (longitud, cantidad)
        if not isinstance(item, (tuple, list)) or len(item) != 2:
            raise ValueError(
                f"El elemento en la posición {indice} tiene un formato incorrecto. "
                "Se esperaba una tupla de 2 elementos: (longitud, cantidad)."
            )

        longitud, cantidad = item

        # Validación de la longitud de la pieza
        if isinstance(longitud, bool) or not isinstance(longitud, (int, float)):
            raise ValueError(
                f"La longitud de la pieza en la posición {indice} debe ser un valor numérico."
            )

        if math.isnan(longitud) or math.isinf(longitud):
            raise ValueError(
                f"La longitud de la pieza en la posición {indice} no puede ser NaN ni infinito."
            )

        if longitud <= 0:
            raise ValueError(
                f"La longitud de la pieza en la posición {indice} ({longitud}) debe ser mayor a cero."
            )

        if longitud > longitud_maxima:
            raise ValueError(
                f"La longitud de la pieza en la posición {indice} ({longitud} mm) "
                f"supera la longitud comercial del perfil ({longitud_maxima} mm)."
            )

        # Validación de la cantidad de la pieza
        if isinstance(cantidad, bool) or not isinstance(cantidad, int):
            raise ValueError(
                f"La cantidad de piezas en la posición {indice} debe ser un número entero."
            )

        if cantidad <= 0:
            raise ValueError(
                f"La cantidad de piezas en la posición {indice} ({cantidad}) debe ser mayor a cero."
            )

    return True
