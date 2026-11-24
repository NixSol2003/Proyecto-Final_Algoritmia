"""Módulo del algoritmo de optimización de corte de perfiles 1D."""

from typing import Any, Dict, List
from modelos.pieza import Pieza
from modelos.perfil import Perfil


class OptimizadorCorte:
    """Implementa la optimización de corte de barras y perfiles utilizando First Fit Decreasing."""

    def __init__(self, longitud_maxima: float, piezas: List[Pieza]) -> None:
        """Inicializa el optimizador con la longitud de barra y la lista de piezas.

        Args:
            longitud_maxima: Longitud estándar de cada barra comercial en milímetros (> 0).
            piezas: Lista de objetos Pieza con sus longitudes y cantidades.
        """
        self.longitud_maxima = longitud_maxima
        self.piezas = piezas if piezas is not None else []

    def first_fit_decreasing(self) -> Dict[str, Any]:
        """Aplica el algoritmo First Fit Decreasing (FFD) para empaquetar piezas en perfiles.

        Pasos del algoritmo:
        1. Expande cada Pieza según su cantidad en unidades individuales con cantidad=1.
        2. Ordena las unidades individuales de mayor a menor longitud.
        3. Para cada unidad, busca el primer perfil abierto donde quepa su longitud.
        4. Si no cabe en ningún perfil existente, abre un perfil nuevo.

        Returns:
            Diccionario con las claves:
                - perfiles: Lista de objetos Perfil resultantes.
                - numero_perfiles: Cantidad total de perfiles utilizados.
                - material_disponible: Longitud total de material adquirido (mm).
                - material_aprovechado: Suma de las longitudes de piezas cortadas (mm).
                - desperdicio: Material sobrante no aprovechado (mm).
                - porcentaje_desperdicio: Porcentaje de desperdicio respecto al disponible.
        """
        # 1. Expandir las cantidades a unidades individuales
        unidades_individuales: List[Pieza] = []
        for p in self.piezas:
            for _ in range(p.cantidad):
                unidades_individuales.append(Pieza(longitud=p.longitud, cantidad=1))

        # 2. Ordenar las unidades de mayor a menor longitud (Decreasing)
        unidades_individuales.sort(key=lambda item: item.longitud, reverse=True)

        # 3. Empaquetar usando First Fit
        perfiles: List[Perfil] = []
        for pieza in unidades_individuales:
            colocada = False
            for perfil in perfiles:
                if perfil.calcular_espacio_sobrante() >= pieza.longitud:
                    perfil.agregar_pieza(pieza)
                    colocada = True
                    break

            if not colocada:
                nuevo_perfil = Perfil(self.longitud_maxima)
                nuevo_perfil.agregar_pieza(pieza)
                perfiles.append(nuevo_perfil)

        # 4. Cálculos y métricas globales
        numero_perfiles = len(perfiles)
        material_disponible = self.longitud_maxima * numero_perfiles
        material_aprovechado = sum(p.longitud for p in unidades_individuales)
        desperdicio = material_disponible - material_aprovechado

        if material_disponible > 0:
            porcentaje_desperdicio = (desperdicio / material_disponible) * 100.0
        else:
            porcentaje_desperdicio = 0.0

        return {
            "perfiles": perfiles,
            "numero_perfiles": numero_perfiles,
            "material_disponible": material_disponible,
            "material_aprovechado": material_aprovechado,
            "desperdicio": desperdicio,
            "porcentaje_desperdicio": porcentaje_desperdicio,
        }
