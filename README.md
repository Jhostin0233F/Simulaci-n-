# 🎲 Ecosistema Integral de Simulación, Estadística y Modelos Interactivos

Este repositorio contiene una plataforma interactiva híbrida que integra generación de números pseudoaleatorios, validación de pruebas estadísticas de aleatoriedad, simulación matemática de eventos (Módulo Casino y Propagación de Virus) y entornos interactivos web. El sistema combina una interfaz frontend moderna basada en tecnologías web (HTML5, CSS3, JavaScript, Node.js) con potentes motores analíticos en Python.

---

## 🚀 Características Principales

* **Panel de Control Centralizado:** Interfaz web unificada (`index.html`) para navegar fluidamente entre todos los submódulos del sistema.
* **Generación Pseudoaleatoria Avanzada:** Implementación de algoritmos no congruenciales clásicos (Cuadrados Medios, Productos Medios y Multiplicador Constante).
* **Validación de Hipótesis Estadísticas:** Pruebas rigurosas para verificar propiedades de uniformidad e independencia en secuencias numéricas ($U(0,1)$).
* **Modelos de Simulación Interactivos:**
    * **Módulo Casino:** Entorno interactivo inmersivo con soporte sonoro personalizado.
    * **Módulo Autómata/Virus:** Simulación visual de propagación biológica o sistémica controlada por lógica matemática.
    * **Módulo Lobo:** Interfaz interactiva de simulación dedicada.
* **Compilador Central:** Orquestación y ejecución de scripts científicos mediante un punto de entrada centralizado en Python (`principal.py`).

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
