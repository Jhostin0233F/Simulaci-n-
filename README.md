# 🎲 Proyecto de Simulación, Calculadora Estadística y Módulo Casino

Este repositorio contiene un sistema interactivo e híbrido diseñado para la generación de números pseudoaleatorios, la aplicación de pruebas estadísticas de validación y una simulación interactiva de casino. El ecosistema combina una interfaz web moderna con la potencia de scripts en Python para el procesamiento matemático y gráfico.

## 🚀 Características Principales

* **Generación Pseudoaleatoria:** Implementación de algoritmos clásicos como Cuadrados Medios, Productos Medios y Multiplicador Constante.
* **Pruebas Estadísticas:** Validación de aleatoriedad mediante pruebas de Promedios, Varianza, Uniformidad y Chi-Cuadrada.
* **Módulo Casino:** Un entorno interactivo con soporte multimedia (efectos de sonido como *Caperuza.mp3*, *Casino.mp3*, entre otros).
* **Visualización de Datos:** Gráficos estadísticos y de distribución generados dinámicamente.

---

## 📁 Estructura del Repositorio

El proyecto mantiene la siguiente organización de archivos y directorios:

```text
Simulacion/
├── app.js                          # Servidor principal en Node.js
├── Calculadora/                    # Módulo analítico y matemático
│   ├── Graficos/
│   │   └── distribuciones.py       # Renderizado de gráficos de distribución
│   ├── Html_Css/
│   │   ├── calculadora.html        # Interfaz de usuario para la calculadora
│   │   ├── estilos_globales.css    # Estilos del ecosistema web
│   │   └── animaciones.js          # Lógica interactiva del frontend
│   ├── Metodos/
│   │   ├── cuadrados_medios.py     # Algoritmo de Cuadrados Medios
│   │   ├── multiplicador_constante.py # Algoritmo de Multiplicador Constante
│   │   └── productos_medios.py     # Algoritmo de Productos Medios
│   └── Pruebas/
│       ├── chi_cuadrada.py         # Validación por Chi-Cuadrada
│       ├── promedios.py            # Validación por Promedios
│       ├── pruebas_estadisticas.py # Controlador central de pruebas
│       ├── uniformidad.py          # Validación de Uniformidad
│       └── varianza.py             # Validación de Varianza
└── Casino/                         # Módulo de entretenimiento y simulación
|    └── assets/
|       └── audio/                  # Recursos de audio integrados
|           ├── Caperuza.mp3
|           ├── Casino.mp3
|           └── Ciencia De La Lluvia.mp3
└── Image/                         # Módulo de entretenimiento y simulación
|    └── calculadora.png
|    └── casino.png
|    └── lobo.png
|    └── virus.png
└── lobo/ 
|    └── lobo.html
└── virus/ 
|    └── index.html
|    └── virus.py
├── index.html
├── main.py
├── principal.py   #Compilador principal
├── style.css
🛠️ Requisitos del SistemaAntes de iniciar el proyecto localmente, asegúrate de tener instaladas las siguientes herramientas:Node.js (Versión 16.x o superior)Python (Versión 3.9 o superior)Gestor de paquetes pip (incluido con Python)🔧 Instalación y DespliegueSigue estos pasos detallados para configurar tu entorno local:1. Clonar el repositorioBashgit clone [https://github.com/Jhostin0233F/Simulaci-n-.git](https://github.com/Jhostin0233F/Simulaci-n-.git)
cd Simulaci-n-/Simulacion
2. Configuración del Servidor Backend (Node.js)Instala los módulos y dependencias de Node.js requeridos por la aplicación web:Bashnpm install
3. Configuración del Entorno Matemático (Python)Se recomienda utilizar un entorno virtual para aislar las librerías científicas y evitar conflictos:Bash# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/macOS:
source venv/bin/activate

# Instalar librerías necesarias para gráficos y análisis
pip install matplotlib numpy
💻 Instrucciones de UsoIniciar la Plataforma WebPara levantar el servidor local e interactuar con la interfaz gráfica (Calculadora y Casino):Bashnode app.js
Una vez iniciado, abre tu navegador web favorito e ingresa a: http://localhost:3000 (o el puerto que determine tu archivo app.js).Ejecución de Scripts en ConsolaSi deseas evaluar los algoritmos de simulación de manera directa desde la terminal sin usar la interfaz web:Bash# Ejecutar un método de generación específico
python Calculadora/Metodos/cuadrados_medios.py

# Ejecutar una prueba estadística
python Calculadora/Pruebas/chi_cuadrada.py
🧠 Modelos Matemáticos EvaluadosCuadrados Medios: Generador de números pseudoaleatorios no congruencial que extrae los dígitos centrales del cuadrado de una semilla previa.Productos Medios: Similar al anterior, pero utiliza el producto de dos semillas distintas para su núcleo operativo.Multiplicador Constante: Utiliza una constante multiplicativa fija ($a$) junto a una semilla para iterar la secuencia matemática.Pruebas Estadísticas: Diseñadas bajo estándares de ingeniería de software para verificar la hipótesis de que los números generados provienen de una distribución Uniforme $U(0,1)$ y son estadísticamente independientes.
