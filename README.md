🎲 Suite de Simulación Estocástica

Suite interactiva que reúne cuatro simuladores construidos sobre una misma base de generación de números pseudoaleatorios (Cuadrados Medios, Productos Medios y Multiplicador Constante), validados con pruebas estadísticas (Promedios, Varianza, Chi-Cuadrada y Uniformidad/Kolmogórov-Smirnov) y aplicados a distintos escenarios: una calculadora académica, un casino de ruleta, un rastreador epidemiológico y un modelo económico depredador-presa.

El proyecto combina HTML/CSS/JavaScript para la interfaz visual con Python (a través de pywebview) como motor matemático en el backend.


📸 Vista previa

Página principal (carrusel de acceso a los 4 módulos):

---

## 🚀 Características Principales

🧩 Módulos incluidos

1. 🧮 Calculadora 

Generador de números pseudoaleatorios (Ri) con tres métodos clásicos:


Cuadrados Medios
Productos Medios
Multiplicador Constante


Incluye pruebas estadísticas de validación (Promedios, Varianza, Chi-Cuadrada, Uniformidad) y transformación de los números generados a distintas distribuciones de probabilidad (uniforme, exponencial, entre otras) graficadas con Chart.js.

📂 Ruta: Calculadora/Html_Css/calculadora.html

2. 🎰 Casino — Ruleta

Ruleta funcional en JavaScript y CSS donde se gestionan fondos virtuales y apuestas, pensada para observar el comportamiento estadístico del azar en un tablero interactivo.

📂 Ruta: Casino/index.html

3. 🦠 Virus — Rastreador epidemiológico

Simulador de propagación de un brote (inspirado en la cronología del COVID-19) sobre una cuadrícula geográfica, con control de infección, fases de alerta y contador de fallecidos/infectados en tiempo real.


Versión web interactiva: virus/index.html
Versión de escritorio (Tkinter): virus/virus.py


4. 🐺 Lobo — Modelo macroeconómico (Lotka-Volterra)

Modelo interactivo de la dinámica de dólares y presión cambiaria en Bolivia, aplicando las ecuaciones depredador-presa de Lotka-Volterra como analogía económica, graficado con Chart.js.

📂 Ruta: lobo/lobo.html


🛠️ Tecnologías utilizadas

CapaTecnologíaInterfazHTML5, CSS3, JavaScriptGráficosChart.jsBackend / motor matemáticoPython 3Puente Python ↔ JavaScriptpywebviewSimulación de escritorioTkinter


📋 Requisitos previos


Python 3.10 o superior (descargar aquí)
pip (incluido con Python)
Un navegador web moderno (Chrome, Edge o Firefox) para los módulos que se ejecutan directamente en HTML
En Linux, Tkinter no viene incluido con Python por defecto y debe instalarse aparte (ver más abajo)



⚙️ Instalación


Clona el repositorio


bash   git clone https://github.com/Jhostin0233F/Simulaci-n-.git
   cd Simulaci-n-


Instala las dependencias de Python


bash   pip install pywebview


(Solo Linux) Instala Tkinter, necesario para el módulo virus/virus.py:


bash   sudo apt-get install python3-tk


(Solo Linux) Dependencias adicionales de pywebview, si la ventana nativa no abre:


bash   sudo apt-get install python3-gi gir1.2-gtk-3.0 gir1.2-webkit2-4.0


▶️ Cómo ejecutar el proyecto

Opción A — Suite completa con ventana nativa (recomendado)

Abre el menú principal con los 4 módulos dentro de una ventana de escritorio, con el puente Python activo para la Calculadora:

bashpython principal.py

Opción B — Solo el módulo Calculadora con motor Python

bashpython main.py

Opción C — Simulador de virus en escritorio (Tkinter)

bashpython virus/virus.py

Opción D — Navegar los módulos directamente en el navegador

Sin backend de Python, simplemente abre en tu navegador:

index.html

y navega al módulo que quieras probar (Casino, Virus o Lobo funcionan de forma autónoma en el navegador; la Calculadora requiere el backend de Python para procesar los cálculos).
---

## 📁 Estructura Completa del Repositorio

El proyecto mantiene la siguiente organización detallada de directorios y componentes:

```text
Simulacion/
├── app.js                          # Servidor backend principal en Node.js
├── index.html                      # Panel de control / Landing page global del ecosistema
├── style.css                       # Hoja de estilos para el panel central
├── main.py                         # Script secundario de soporte en Python
├── principal.py                    # Compilador y ejecutor maestro del sistema Python
├── Calculadora/                    # Módulo analítico y matemático de simulación
│   ├── Graficos/
│   │   └── distribuciones.py       # Renderizado dinámico de gráficos de distribución
│   ├── Html_Css/
│   │   ├── calculadora.html        # Interfaz de usuario para la calculadora estadística
│   │   ├── estilos_globales.css    # Estilos del ecosistema de la calculadora
│   │   └── animaciones.js          # Controladores y efectos dinámicos del frontend
│   ├── Metodos/
│   │   ├── cuadrados_medios.py     # Algoritmo de generación por Cuadrados Medios
│   │   ├── multiplicador_constante.py # Algoritmo de Multiplicador Constante
│   │   └── productos_medios.py     # Algoritmo de generación por Productos Medios
│   └── Pruebas/
│       ├── chi_cuadrada.py         # Prueba de bondad de ajuste Chi-Cuadrada ($\chi^2$)
│       ├── promedios.py            # Validación estadística de la Media
│       ├── pruebas_estadisticas.py # Controlador y orquestador central de pruebas
│       ├── uniformidad.py          # Análisis de distribución uniforme
│       └── varianza.py             # Validación estadística de la Varianza
├── Casino/                         # Módulo de entretenimiento y simulación de azar
│   └── assets/
│       └── audio/                  # Recursos de audio inmersivos integrados
│           ├── Caperuza.mp3
│           ├── Casino.mp3
│           └── Ciencia De La Lluvia.mp3
├── lobo/                           # Submódulo interactivo "Lobo"
│   └── lobo.html                   # Interfaz de simulación específica del juego/modelo Lobo
├── virus/                          # Submódulo de simulación de brotes / contagio
│   ├── index.html                  # Panel visual de la simulación de propagación
│   └── virus.py                    # Motor lógico y matemático del avance del virus
└── Image/                          # Galería de recursos visuales e interfaces
    ├── calculadora.png             # Preview de la calculadora estadística
    ├── casino.png                  # Preview del módulo casino
    ├── lobo.png                    # Assets/Visual del submódulo lobo
    └── virus.png                   # Visual de la simulación de virus
📸 Vista Previa del SistemaA continuación se detallan los módulos principales incorporados en la interfaz visual:ComponenteDescripción VisualCalculadora EstadísticaPanel analítico que procesa algoritmos pseudoaleatorios con retroalimentación de gráficos generados en Python.Módulo CasinoSimulador gráfico interactivo integrado con efectos de audio en tiempo real.Simulador VirusCanvas visual que modela dinámicamente el comportamiento de variables de dispersión en tiempo real.🛠️ Requisitos del SistemaPara el correcto despliegue e interactividad total del sistema completo, asegúrate de contar con:Node.js (Versión 16.x o superior)Python (Versión 3.9 o superior)Gestor de dependencias pip (incluido nativamente con Python)🔧 Instalación y Despliegue LocalSigue paso a paso estas instrucciones en tu terminal para clonar y ejecutar el entorno:1. Clonación del RepositorioBashgit clone [https://github.com/Jhostin0233F/Simulaci-n-.git](https://github.com/Jhostin0233F/Simulaci-n-.git)
cd Simulaci-n-/Simulacion
2. Configuración del Servidor Web (Node.js)Instala los paquetes y módulos esenciales requeridos por el backend:Bashnpm install
3. Configuración del Núcleo Matemático (Python)Se recomienda aislar las librerías utilizando un entorno virtual para garantizar la compatibilidad de dependencias de graficación:Bash# Crear entorno virtual local
python -m venv venv

# Activación del entorno virtual
# En Windows (CMD / PowerShell):
venv\Scripts\activate
# En Linux / macOS:
source venv/bin/activate

# Instalar librerías de análisis y trazado gráfico
pip install matplotlib numpy
💻 Instrucciones de UsoEjecutar la Plataforma Web CompletaPara arrancar el servidor backend local y desplegar la landing page con todos los submódulos integrados:Bashnode app.js
Una vez activo, abre tu navegador e ingresa a la siguiente URL:👉 http://localhost:3000Ejecutar el Compilador Principal de PythonSi deseas invocar las pruebas matemáticas u orquestar ejecuciones algorítmicas de forma nativa desde consola:Bashpython principal.py
Ejecutar Simulaciones Individuales desde TerminalPuedes invocar componentes aislados tanto de la calculadora como de la lógica del virus de la siguiente forma:Bash# Ejecutar simulación matemática de propagación de virus
python virus/virus.py

# Comprobación aislada de un algoritmo de generación
python Calculadora/Metodos/cuadrados_medios.py
🧠 Modelos Matemáticos y Estadísticos IncluidosAlgoritmo de Cuadrados Medios: Método no congruencial que eleva al cuadrado la semilla previa y extrae los $D$ dígitos centrales para generar el próximo número de la serie.Algoritmo de Productos Medios: Utiliza la interacción multiplicativa de dos semillas ($X_0$ y $X_1$) para obtener la sección central del resultado como base del generador.Algoritmo de Multiplicador Constante: Requiere un factor constante ($a$) inmutable que multiplica consecutivamente a la semilla iterada.Pruebas Estadísticas ($\alpha = 0.05$): Implementación de criterios de aceptación/rechazo basados en las tablas estadísticas de distribución normal y $\chi^2$ para garantizar propiedades óptimas de aleatoriedad antes de aplicar los números a los simuladores de Casino y Virus.✒️ AutoresJhostin0233F - Desarrollo de Arquitectura de Software e Ingeniería de Simulación - @Jhostin0233F
