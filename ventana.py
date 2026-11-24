"""Módulo de interfaz gráfica para el Optimizador de Corte de Materiales Industriales.

Utiliza CustomTkinter para la ventana interactiva y Matplotlib para representar
visualmente el corte de piezas en los perfiles comerciales.
"""
from typing import Any, Dict, List, Optional, Tuple
import customtkinter
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from modelos.pieza import Pieza
from logica.optimizador import OptimizadorCorte
from logica.validaciones import validar_datos


class VentanaPrincipal(customtkinter.CTk):
    """Ventana principal de la aplicación de optimización de corte."""

    # Paleta de colores para distinguir piezas consecutivas en la gráfica
    COLORES_PIEZAS = [
        "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd",
        "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22", "#17becf"
    ]

    def __init__(self) -> None:
        """Inicializa la ventana principal y todos sus componentes visuales."""
        super().__init__()

        # Configuración básica de la ventana
        self.title("Optimizador de Corte de Materiales Industriales")
        self.geometry("1180x740")
        self.minsize(980, 620)

        # Estado interno
        self.filas_piezas: List[Dict[str, Any]] = []
        self.ultimo_resultado: Optional[Dict[str, Any]] = None

        # Configurar grid principal (2 columnas: entradas y resultados)
        self.grid_columnconfigure(0, weight=0, minsize=420)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Construcción de los paneles
        self._construir_panel_izquierdo()
        self._construir_panel_derecho()

        # Insertar 2 filas de ejemplo para facilitar la interacción inicial
        self.agregar_fila(longitud_def="1500", cantidad_def="3")
        self.agregar_fila(longitud_def="2200", cantidad_def="2")

    # =========================================================================
    # CONSTRUCCIÓN DE LA INTERFAZ
    # =========================================================================

    def _construir_panel_izquierdo(self) -> None:
        """Construye el panel lateral izquierdo con las entradas y controles."""
        self.panel_izq = customtkinter.CTkFrame(self, corner_radius=12)
        self.panel_izq.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)
        self.panel_izq.grid_rowconfigure(4, weight=1)
        self.panel_izq.grid_columnconfigure(0, weight=1)

        # Título del panel
        lbl_titulo = customtkinter.CTkLabel(
            self.panel_izq,
            text="Configuración de Corte",
            font=customtkinter.CTkFont(size=20, weight="bold")
        )
        lbl_titulo.grid(row=0, column=0, padx=16, pady=(16, 6), sticky="w")

        lbl_subtitulo = customtkinter.CTkLabel(
            self.panel_izq,
            text="Defina la longitud comercial y las piezas a cortar.",
            font=customtkinter.CTkFont(size=12),
            text_color="gray"
        )
        lbl_subtitulo.grid(row=1, column=0, padx=16, pady=(0, 12), sticky="w")

        # Entrada de longitud comercial del perfil
        frame_perfil = customtkinter.CTkFrame(self.panel_izq, fg_color="transparent")
        frame_perfil.grid(row=2, column=0, sticky="ew", padx=16, pady=6)
        frame_perfil.grid_columnconfigure(1, weight=1)

        lbl_longitud = customtkinter.CTkLabel(
            frame_perfil,
            text="Longitud Perfil (mm):",
            font=customtkinter.CTkFont(size=13, weight="bold")
        )
        lbl_longitud.grid(row=0, column=0, padx=(0, 10), sticky="w")

        self.entry_longitud_perfil = customtkinter.CTkEntry(
            frame_perfil,
            placeholder_text="Ej: 6000",
            width=140
        )
        self.entry_longitud_perfil.grid(row=0, column=1, sticky="ew")
        self.entry_longitud_perfil.insert(0, "6000")

        # Encabezado de la lista de piezas
        frame_encabezado_piezas = customtkinter.CTkFrame(self.panel_izq, fg_color="transparent")
        frame_encabezado_piezas.grid(row=3, column=0, sticky="ew", padx=16, pady=(14, 4))
        frame_encabezado_piezas.grid_columnconfigure(1, weight=1)
        frame_encabezado_piezas.grid_columnconfigure(2, weight=1)

        customtkinter.CTkLabel(
            frame_encabezado_piezas,
            text="#",
            width=26,
            font=customtkinter.CTkFont(size=12, weight="bold")
        ).grid(row=0, column=0, padx=2)
        customtkinter.CTkLabel(
            frame_encabezado_piezas,
            text="Longitud (mm)",
            font=customtkinter.CTkFont(size=12, weight="bold")
        ).grid(row=0, column=1, padx=4)
        customtkinter.CTkLabel(
            frame_encabezado_piezas,
            text="Cantidad",
            font=customtkinter.CTkFont(size=12, weight="bold")
        ).grid(row=0, column=2, padx=4)
        customtkinter.CTkLabel(
            frame_encabezado_piezas,
            text="Quitar",
            width=32,
            font=customtkinter.CTkFont(size=12, weight="bold")
        ).grid(row=0, column=3, padx=2)

        # Contenedor desplazable para las filas de piezas
        self.scroll_piezas = customtkinter.CTkScrollableFrame(self.panel_izq, corner_radius=8)
        self.scroll_piezas.grid(row=4, column=0, sticky="nsew", padx=16, pady=4)
        self.scroll_piezas.grid_columnconfigure(1, weight=1)
        self.scroll_piezas.grid_columnconfigure(2, weight=1)

        # Botón para añadir una nueva fila
        self.btn_agregar = customtkinter.CTkButton(
            self.panel_izq,
            text="+ Agregar Pieza",
            fg_color="#3B82F6",
            hover_color="#2563EB",
            command=self.agregar_fila
        )
        self.btn_agregar.grid(row=5, column=0, sticky="ew", padx=16, pady=(8, 8))

        # Botón para calcular/optimizar
        self.btn_optimizar = customtkinter.CTkButton(
            self.panel_izq,
            text="⚡ Optimizar Corte",
            font=customtkinter.CTkFont(size=15, weight="bold"),
            fg_color="#10B981",
            hover_color="#059669",
            height=38,
            command=self.calcular_corte
        )
        self.btn_optimizar.grid(row=6, column=0, sticky="ew", padx=16, pady=(4, 6))

        # Etiqueta para mensajes de validación y estado
        self.lbl_mensaje = customtkinter.CTkLabel(
            self.panel_izq,
            text="",
            font=customtkinter.CTkFont(size=12),
            wraplength=380,
            justify="left"
        )
        self.lbl_mensaje.grid(row=7, column=0, sticky="ew", padx=16, pady=(4, 12))

    def _construir_panel_derecho(self) -> None:
        """Construye el panel derecho para métricas y la gráfica de corte."""
        self.panel_der = customtkinter.CTkFrame(self, corner_radius=12)
        self.panel_der.grid(row=0, column=1, sticky="nsew", padx=(0, 15), pady=15)
        self.panel_der.grid_rowconfigure(2, weight=1)
        self.panel_der.grid_columnconfigure(0, weight=1)

        # Título del panel de resultados
        lbl_titulo_res = customtkinter.CTkLabel(
            self.panel_der,
            text="Resultados y Esquema de Corte",
            font=customtkinter.CTkFont(size=20, weight="bold")
        )
        lbl_titulo_res.grid(row=0, column=0, padx=16, pady=(16, 10), sticky="w")

        # Tarjetas de resumen de métricas (6 métricas del resultado)
        self.frame_metricas = customtkinter.CTkFrame(self.panel_der, fg_color="transparent")
        self.frame_metricas.grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 10))

        for col in range(6):
            self.frame_metricas.grid_columnconfigure(col, weight=1)

        self.card_perfiles = self._crear_tarjeta_metrica(
            self.frame_metricas, 0, "Perfiles Usados", "0", "barras"
        )
        self.card_piezas = self._crear_tarjeta_metrica(
            self.frame_metricas, 1, "Piezas Cortadas", "0", "unidades"
        )
        self.card_disponible = self._crear_tarjeta_metrica(
            self.frame_metricas, 2, "Mat. Disponible", "0 mm", "total"
        )
        self.card_aprovechado = self._crear_tarjeta_metrica(
            self.frame_metricas, 3, "Mat. Aprovechado", "0 mm", "utilizado"
        )
        self.card_desperdicio = self._crear_tarjeta_metrica(
            self.frame_metricas, 4, "Desperdicio", "0 mm", "sobrante"
        )
        self.card_pct_desperdicio = self._crear_tarjeta_metrica(
            self.frame_metricas, 5, "% Desperdicio", "0.0 %", "porcentaje"
        )

        # Área del gráfico Matplotlib
        self.frame_grafico = customtkinter.CTkFrame(self.panel_der, corner_radius=8)
        self.frame_grafico.grid(row=2, column=0, sticky="nsew", padx=16, pady=(0, 16))
        self.frame_grafico.grid_rowconfigure(0, weight=1)
        self.frame_grafico.grid_columnconfigure(0, weight=1)

        self.figura = Figure(figsize=(6.5, 4.5), dpi=100)
        self.ax = self.figura.add_subplot(111)
        self._estilizar_eje_vacio()

        self.canvas_grafico = FigureCanvasTkAgg(self.figura, master=self.frame_grafico)
        self.canvas_grafico.get_tk_widget().grid(row=0, column=0, sticky="nsew", padx=6, pady=6)

    def _crear_tarjeta_metrica(
        self, padre: customtkinter.CTkFrame, columna: int, titulo: str, valor: str, subtitulo: str
    ) -> Dict[str, Any]:
        """Crea una tarjeta estilizada para visualizar una métrica del resultado."""
        frame = customtkinter.CTkFrame(padre, corner_radius=8)
        frame.grid(row=0, column=columna, padx=4, pady=4, sticky="ew")

        lbl_tit = customtkinter.CTkLabel(
            frame, text=titulo, font=customtkinter.CTkFont(size=11), text_color="gray"
        )
        lbl_tit.pack(padx=6, pady=(6, 2))

        lbl_val = customtkinter.CTkLabel(
            frame, text=valor, font=customtkinter.CTkFont(size=15, weight="bold")
        )
        lbl_val.pack(padx=6, pady=(0, 2))

        lbl_sub = customtkinter.CTkLabel(
            frame, text=subtitulo, font=customtkinter.CTkFont(size=10), text_color="gray"
        )
        lbl_sub.pack(padx=6, pady=(0, 6))

        return {"frame": frame, "titulo": lbl_tit, "valor": lbl_val, "subtitulo": lbl_sub}

    def _estilizar_eje_vacio(self) -> None:
        """Configura un mensaje de espera en la gráfica antes de realizar cálculos."""
        self.ax.clear()
        self.ax.set_title("Esquema de Corte de Perfiles", fontsize=11, fontweight="bold")
        self.ax.text(
            0.5, 0.5,
            "Ingrese las piezas y presione 'Optimizar Corte'\npara visualizar la distribución de perfiles.",
            ha="center", va="center", transform=self.ax.transAxes,
            fontsize=10, color="gray"
        )
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        self.figura.tight_layout()

    # =========================================================================
    # GESTIÓN DE FILAS DE PIEZAS
    # =========================================================================

    def agregar_fila(self, longitud_def: str = "", cantidad_def: str = "1") -> Dict[str, Any]:
        """Agrega una nueva fila de entrada de piezas en el contenedor desplazable.

        Args:
            longitud_def: Valor por defecto para la longitud en milímetros.
            cantidad_def: Valor por defecto para la cantidad de piezas.

        Returns:
            Dict con las referencias a los widgets de la fila creada.
        """
        fila_idx = len(self.filas_piezas)

        frame_fila = customtkinter.CTkFrame(self.scroll_piezas, fg_color="transparent")
        frame_fila.grid(row=fila_idx, column=0, columnspan=4, sticky="ew", pady=3)
        frame_fila.grid_columnconfigure(1, weight=1)
        frame_fila.grid_columnconfigure(2, weight=1)

        lbl_num = customtkinter.CTkLabel(
            frame_fila,
            text=str(fila_idx + 1),
            width=26,
            font=customtkinter.CTkFont(size=11, weight="bold")
        )
        lbl_num.grid(row=0, column=0, padx=2)

        entry_longitud = customtkinter.CTkEntry(
            frame_fila,
            placeholder_text="Longitud mm",
            width=110
        )
        entry_longitud.grid(row=0, column=1, padx=4, sticky="ew")
        if longitud_def:
            entry_longitud.insert(0, longitud_def)

        entry_cantidad = customtkinter.CTkEntry(
            frame_fila,
            placeholder_text="Cant.",
            width=70
        )
        entry_cantidad.grid(row=0, column=2, padx=4, sticky="ew")
        if cantidad_def:
            entry_cantidad.insert(0, cantidad_def)

        btn_eliminar = customtkinter.CTkButton(
            frame_fila,
            text="✕",
            width=30,
            fg_color="#EF4444",
            hover_color="#DC2626",
            command=lambda: self.eliminar_fila(frame_fila)
        )
        btn_eliminar.grid(row=0, column=3, padx=2)

        datos_fila = {
            "frame": frame_fila,
            "lbl_num": lbl_num,
            "entry_longitud": entry_longitud,
            "entry_cantidad": entry_cantidad,
            "btn_eliminar": btn_eliminar
        }
        self.filas_piezas.append(datos_fila)
        return datos_fila

    def eliminar_fila(self, frame_fila: customtkinter.CTkFrame) -> None:
        """Elimina la fila seleccionada y renombra secuencialmente las restantes.

        Args:
            frame_fila: Frame contenedor de la fila a eliminar.
        """
        fila_encontrada = None
        for fila in self.filas_piezas:
            if fila["frame"] == frame_fila:
                fila_encontrada = fila
                break

        if fila_encontrada:
            fila_encontrada["frame"].destroy()
            self.filas_piezas.remove(fila_encontrada)

            # Re-enumerar las filas existentes
            for i, fila in enumerate(self.filas_piezas):
                fila["lbl_num"].configure(text=str(i + 1))
                fila["frame"].grid(row=i, column=0, columnspan=4, sticky="ew", pady=3)

    # =========================================================================
    # LÓGICA DE CÁLCULO E INTEGRACIÓN
    # =========================================================================

    def obtener_datos_entradas(self) -> Tuple[float, List[Tuple[float, int]]]:
        """Extrae y parsea los datos brutos de la interfaz gráfica.

        Returns:
            Tuple con (longitud_maxima, datos_piezas).

        Raises:
            ValueError: Si algún campo está vacío o contiene formato no numérico.
        """
        long_str = self.entry_longitud_perfil.get().strip()
        if not long_str:
            raise ValueError("Por favor introduzca la longitud comercial del perfil.")

        try:
            longitud_maxima = float(long_str)
        except ValueError:
            raise ValueError("La longitud del perfil debe ser un número válido.")

        if not self.filas_piezas:
            raise ValueError("Debe agregar al menos una fila de piezas requeridas.")

        datos_piezas: List[Tuple[float, int]] = []
        for idx, fila in enumerate(self.filas_piezas, start=1):
            l_str = fila["entry_longitud"].get().strip()
            c_str = fila["entry_cantidad"].get().strip()

            if not l_str or not c_str:
                raise ValueError(f"Fila {idx}: Complete ambos campos (longitud y cantidad).")

            try:
                longitud = float(l_str)
            except ValueError:
                raise ValueError(f"Fila {idx}: La longitud debe ser un número válido.")

            try:
                cantidad = int(c_str)
            except ValueError:
                raise ValueError(f"Fila {idx}: La cantidad debe ser un entero positivo.")

            datos_piezas.append((longitud, cantidad))

        return longitud_maxima, datos_piezas

    def calcular_corte(self) -> None:
        """Punto de integración central: valida, optimiza y actualiza la interfaz."""
        # 1. Extraer entradas del usuario
        try:
            longitud_maxima, datos_piezas = self.obtener_datos_entradas()
        except ValueError as err:
            self.mostrar_mensaje(str(err), es_error=True)
            return

        # 2. Llamar a validar_datos de la lógica externa
        try:
            validar_datos(longitud_maxima, datos_piezas)
        except (ValueError, TypeError) as err:
            self.mostrar_mensaje(str(err), es_error=True)
            return

        # 3. Crear objetos Pieza con los datos ya validados
        piezas = [
            Pieza(longitud=longitud, cantidad=cantidad)
            for longitud, cantidad in datos_piezas
        ]

        # 4. Ejecutar el optimizador de corte
        optimizador = OptimizadorCorte(longitud_maxima, piezas)
        resultado = optimizador.first_fit_decreasing()
        self.ultimo_resultado = resultado

        # 5. Actualizar los resultados en las tarjetas métricas
        self._actualizar_metricas(resultado)

        # 6. Actualizar la gráfica con los perfiles obtenidos
        self.actualizar_grafica(resultado["perfiles"], longitud_maxima)

        self.mostrar_mensaje("Optimización completada exitosamente.", es_error=False)

    def _actualizar_metricas(self, resultado: Dict[str, Any]) -> None:
        """Actualiza el texto de las 6 tarjetas de métricas con el resultado del cálculo.

        Args:
            resultado: Diccionario con las claves contractuales de salida.
        """
        total_piezas = sum(len(perfil.piezas) for perfil in resultado["perfiles"])

        self.card_perfiles["valor"].configure(text=str(resultado["numero_perfiles"]))
        self.card_piezas["valor"].configure(text=str(total_piezas))
        self.card_disponible["valor"].configure(text=f"{resultado['material_disponible']:,.1f} mm")
        self.card_aprovechado["valor"].configure(text=f"{resultado['material_aprovechado']:,.1f} mm")
        self.card_desperdicio["valor"].configure(text=f"{resultado['desperdicio']:,.1f} mm")
        self.card_pct_desperdicio["valor"].configure(text=f"{resultado['porcentaje_desperdicio']:.2f} %")

    def actualizar_grafica(self, perfiles: List[Any], longitud_maxima: float) -> None:
        """Dibuja barras horizontales segmentadas para cada perfil comercial.

        Cada segmento representa una pieza cortada y el tramo final representa
        el espacio sobrante del perfil.

        Args:
            perfiles: Lista de objetos Perfil resultantes de la optimización.
            longitud_maxima: Longitud total de cada perfil comercial en mm.
        """
        self.ax.clear()

        if not perfiles:
            self._estilizar_eje_vacio()
            self.canvas_grafico.draw()
            return

        num_perfiles = len(perfiles)
        y_posiciones = list(range(num_perfiles))
        nombres_perfiles = [
            f"Perfil {i + 1} ({perfiles[i].calcular_longitud_ocupada():g}/{perfiles[i].longitud_maxima:g} mm)"
            for i in range(num_perfiles)
        ]

        # Altura de cada barra horizontal
        alto_barra = 0.55

        for i, perfil in enumerate(perfiles):
            x_actual = 0.0

            # Dibujar cada pieza en el perfil
            for idx_pieza, pieza in enumerate(perfil.piezas):
                color = self.COLORES_PIEZAS[(idx_pieza + i) % len(self.COLORES_PIEZAS)]
                ancho = pieza.longitud

                self.ax.barh(
                    i,
                    ancho,
                    left=x_actual,
                    height=alto_barra,
                    color=color,
                    edgecolor="white",
                    linewidth=1.2
                )

                # Etiqueta de la pieza si cabe dentro del segmento
                if ancho >= (longitud_maxima * 0.07):
                    texto_pieza = f"{ancho:g} mm"
                    self.ax.text(
                        x_actual + ancho / 2.0,
                        i,
                        texto_pieza,
                        ha="center",
                        va="center",
                        color="white",
                        fontweight="bold",
                        fontsize=8
                    )

                x_actual += ancho

            # Dibujar segmento de sobrante/desperdicio
            sobrante = perfil.calcular_espacio_sobrante()
            if sobrante > 0:
                self.ax.barh(
                    i,
                    sobrante,
                    left=x_actual,
                    height=alto_barra,
                    color="#D1D5DB",
                    edgecolor="#9CA3AF",
                    hatch="///",
                    linewidth=1.0,
                    alpha=0.8
                )
                if sobrante >= (longitud_maxima * 0.12):
                    self.ax.text(
                        x_actual + sobrante / 2.0,
                        i,
                        f"Sob: {sobrante:g} mm",
                        ha="center",
                        va="center",
                        color="#374151",
                        fontsize=8
                    )

        # Configuración estética de ejes y título
        self.ax.set_yticks(y_posiciones)
        self.ax.set_yticklabels(nombres_perfiles, fontsize=9)
        self.ax.invert_yaxis()  # Perfil 1 arriba

        self.ax.set_xlim(0, longitud_maxima * 1.02)
        self.ax.set_xlabel("Longitud (mm)", fontsize=10, fontweight="bold")
        self.ax.set_ylabel("Perfiles Requeridos", fontsize=10, fontweight="bold")
        self.ax.set_title(
            f"Distribución de Corte en {num_perfiles} Perfil(es) ({longitud_maxima:g} mm c/u)",
            fontsize=11,
            fontweight="bold",
            pad=10
        )
        self.ax.grid(axis="x", linestyle="--", alpha=0.4)

        self.figura.tight_layout()
        self.canvas_grafico.draw()

    # =========================================================================
    # MENSAJES Y NOTIFICACIONES
    # =========================================================================

    def mostrar_mensaje(self, mensaje: str, es_error: bool = False) -> None:
        """Muestra un mensaje informativo o de error comprensible para el usuario.

        Args:
            mensaje: Texto explicativo a presentar.
            es_error: True si es error (rojo), False si es éxito (verde).
        """
        color = "#EF4444" if es_error else "#10B981"
        self.lbl_mensaje.configure(text=mensaje, text_color=color)
