# Optimizador de Corte de Materiales Industriales
### Proyecto Final – Algoritmia y Programación
### Problema de corte unidimensional (1D Cutting Stock Problem)

## 1. Nombre y objetivo del proyecto

**Optimizador de Corte de Materiales Industriales** es una aplicación desarrollada en Python para planificar el corte de perfiles, barras y tubos comerciales de longitud fija.

Su objetivo es distribuir eficientemente piezas de diferentes longitudes y cantidades en perfiles comerciales, utilizando la heurística **First Fit Decreasing (FFD)**, con el propósito de reducir la cantidad de perfiles utilizados y el desperdicio de material.

## 2. Problema que resuelve

En procesos industriales como la fabricación de estructuras metálicas, carpintería metálica y manufactura, los materiales se adquieren en barras de longitud comercial fija.

Los pedidos requieren piezas de diferentes dimensiones y cantidades. Una distribución inadecuada de los cortes puede generar desperdicios de material y aumentar los costos de producción.

El proyecto aborda este problema mediante una herramienta computacional que permite ingresar los requerimientos de corte, calcular su distribución y visualizar el aprovechamiento de los perfiles.

## 3. Algoritmo de optimización: First Fit Decreasing (FFD)

El sistema implementa la heurística **First Fit Decreasing (FFD)**, cuyo funcionamiento comprende los siguientes pasos:

1. **Expansión:** convierte las cantidades solicitadas en unidades individuales.
2. **Ordenamiento decreciente:** organiza las piezas de mayor a menor longitud.
3. **Colocación (First Fit):** intenta ubicar cada pieza en el primer perfil disponible donde exista espacio suficiente.
4. **Apertura de perfiles:** si ninguna barra tiene espacio suficiente, crea un nuevo perfil comercial y coloca allí la pieza.

FFD es una heurística de optimización. No garantiza encontrar siempre la solución óptima global, pero permite obtener distribuciones eficientes mediante una estrategia voraz.

## 4. Funcionalidades principales

- Ingreso de la longitud comercial de los perfiles.
- Registro de longitudes y cantidades de piezas.
- Agregar y eliminar piezas desde la interfaz gráfica.
- Validación de los datos ingresados.
- Optimización mediante First Fit Decreasing.
- Cálculo del número de perfiles utilizados.
- Cálculo del material disponible y aprovechado.
- Cálculo del desperdicio y su porcentaje.
- Representación gráfica de la distribución de los cortes.
- Modificación de datos y ejecución de nuevos cálculos.

## 5. Estructura del repositorio

```text
Proyecto-Final_Algoritmia/
│
├── modelos/
│   ├── __init__.py
│   ├── pieza.py
│   └── perfil.py
│
├── logica/
│   ├── __init__.py
│   ├── optimizador.py
│   └── validaciones.py
│
├── interfaz/
│   ├── __init__.py
│   └── ventana.py
│
├── pruebas/
│   ├── __init__.py
│   ├── test_interfaz.py
│   ├── test_optimizador.py
│   └── test_validaciones.py
│
├── main.py
├── requirements.txt
└── README.md
```

### Responsabilidades de los módulos

- **modelos/:** contiene las clases `Pieza` y `Perfil`, encargadas de representar las piezas y los perfiles comerciales.
- **logica/:** contiene el algoritmo FFD y las funciones de validación de los datos.
- **interfaz/:** implementa la interfaz gráfica mediante CustomTkinter y la visualización de resultados con Matplotlib.
- **pruebas/:** contiene las pruebas automatizadas desarrolladas con `unittest`.
- **main.py:** constituye el punto de entrada para iniciar la aplicación.
- **requirements.txt:** especifica las dependencias necesarias para ejecutar el programa.

## 6. Unidades de medida y restricciones técnicas

- Todas las longitudes se expresan en milímetros (mm).
- La versión actual no considera el espesor del disco de corte (*kerf*).
- Se asume que el corte no genera una pérdida adicional de longitud del material.
- El algoritmo utiliza una estrategia heurística y no garantiza el óptimo global.
- La visualización puede presentar limitaciones de legibilidad cuando se utilizan grandes cantidades de perfiles.

## 7. Validaciones implementadas

El programa contempla las siguientes validaciones:

- Rechazo de longitudes negativas o iguales a cero.
- Rechazo de cantidades negativas o no enteras.
- Rechazo de campos vacíos y datos no numéricos.
- Rechazo de valores no finitos, como NaN e infinito.
- Rechazo de piezas cuya longitud supere la longitud comercial del perfil.
- Aceptación de piezas cuya longitud sea exactamente igual a la del perfil.

## 8. Resultados calculados

La aplicación presenta los siguientes indicadores:

- **Perfiles utilizados:** cantidad de barras comerciales necesarias.
- **Piezas cortadas:** número total de unidades solicitadas.
- **Material disponible:** longitud comercial multiplicada por el número de perfiles utilizados.
- **Material aprovechado:** suma de las longitudes de las piezas.
- **Desperdicio:** diferencia entre el material disponible y el aprovechado.
- **Porcentaje de desperdicio:** relación porcentual entre el desperdicio y el material disponible.

## 9. Tecnologías y dependencias

- **Python 3.10 o superior:** lenguaje de programación.
- **CustomTkinter:** desarrollo de la interfaz gráfica.
- **Matplotlib:** generación de gráficas y representación de la distribución de cortes.
- **unittest:** ejecución de pruebas automatizadas mediante la biblioteca estándar de Python.

## 10. Instalación y ejecución

### Requisitos previos

Tener instalado Python 3.10 o una versión superior.

### Descargar el repositorio

Clonar el proyecto desde GitHub:

```bash
git clone https://github.com/NixSol2003/Proyecto-Final_Algoritmia.git
```

Ingresar a la carpeta:

```bash
cd Proyecto-Final_Algoritmia
```

### Instalar las dependencias

```bash
py -m pip install -r requirements.txt
```

### Ejecutar la aplicación

```bash
py main.py
```

### Ejecutar las pruebas automatizadas

```bash
py -m unittest discover -s pruebas -v
```

## 11. Pruebas realizadas

Se desarrollaron pruebas automatizadas con `unittest` y pruebas funcionales manuales para verificar:

- Distribución normal de piezas.
- Funcionamiento del algoritmo First Fit Decreasing.
- Piezas cuya longitud coincide con la longitud comercial.
- Piezas que superan la longitud del perfil.
- Longitudes negativas y valores iguales a cero.
- Cantidades negativas y decimales.
- Campos vacíos y valores no numéricos.
- Actualización de resultados y gráficas.
- Agregar y eliminar piezas.
- Ejecuciones consecutivas con diferentes datos.

## 12. Uso de herramientas de inteligencia artificial

Durante el desarrollo se utilizaron herramientas de inteligencia artificial como apoyo para la planificación, programación, depuración y documentación del proyecto.

Se utilizó Google Antigravity como entorno de desarrollo asistido por IA y ChatGPT como herramienta de apoyo para analizar requisitos, revisar código, resolver errores y diseñar pruebas.

Los resultados generados fueron revisados y contrastados mediante pruebas manuales y automatizadas. Se verificaron los cálculos, la distribución de las piezas y el comportamiento de la aplicación.

## 13. Integrantes y responsabilidades

**Integrante 1:**
- Desarrollo de los modelos de datos.
- Implementación del algoritmo First Fit Decreasing.
- Desarrollo de las validaciones.
- Pruebas de optimización y validaciones.
- Documentación del proyecto.

**Integrante 2:**
- Desarrollo de la interfaz gráfica.
- Implementación del punto de entrada de la aplicación.
- Configuración de las dependencias.
- Pruebas de interfaz e integración.

---

**Proyecto Final – Curso de Algoritmia y Programación**
