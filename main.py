import os
import webview

# Importaciones de los Métodos de Generación
from Calculadora.Metodos.cuadrados_medios import generar_cuadrados_medios
from Calculadora.Metodos.productos_medios import generar_productos_medios
from Calculadora.Metodos.multiplicador_constante import generar_multiplicador_constante

# Importaciones de las Pruebas Estadísticas Individuales
from Calculadora.Pruebas.promedios import ejecutar_test_promedios
from Calculadora.Pruebas.varianza import ejecutar_test_varianza
from Calculadora.Pruebas.chi_cuadrada import ejecutar_test_chi_cuadrada
from Calculadora.Pruebas.uniformidad import ejecutar_test_uniformidad

# Importación del Transformador de Distribuciones para los Gráficos
from Calculadora.Graficos.distribuciones import transformar_distribuciones

class SimulationAPI:
    """
    Clase puente (API) que expone funciones de Python hacia JavaScript.
    Permite que la interfaz web ejecute lógica matemática en el backend.
    """
    def __init__(self):
        self._window = None
        self.numeros_actuales = []  # Memoria global de los últimos Ri generados

    def set_window(self, window):
        """Asigna la instancia de la ventana de pywebview"""
        self._window = window

    def cambiar_pantalla(self, pantalla):
        """
        Cambia dinámicamente el archivo HTML que se muestra en la ventana.
        Ejemplo: cambiar_pantalla('calculadora') buscará 'calculadora.html'
        """
        ruta_html = os.path.abspath(f"Calculadora/Html_Css/{pantalla}.html")
        if os.path.exists(ruta_html):
            self._window.load_url(f"file://{ruta_html}")
            return True
        return False

    def procesar_generacion(self, metodo, p1, p2, iteraciones):
        """
        Centraliza las solicitudes de generación de los 3 métodos.
        Convierte los parámetros de la UI y ejecuta el algoritmo correspondiente.
        """
        try:
            cant_iteraciones = int(iteraciones)
            if cant_iteraciones <= 0:
                return {"error": "La cantidad de iteraciones debe ser mayor a 0"}

            resultados = []

            if metodo == 'Cuadrados Medios':
                # p1 = Semilla X0
                resultados = generar_cuadrados_medios(int(p1), cant_iteraciones)
                
            elif metodo == 'Productos Medios':
                # p1 = Semilla X0, p2 = Semilla X1
                resultados = generar_productos_medios(int(p1), int(p2), cant_iteraciones)
                
            elif metodo == 'Multiplicador Constante':
                # p1 = Constante a, p2 = Semilla X0
                resultados = generar_multiplicador_constante(int(p1), int(p2), cant_iteraciones)
            
            # Guardar los números pseudoaleatorios (Ri) en la memoria del programa para las pruebas y gráficos
            self.numeros_actuales = [x['pseudo'] for x in resultados]
            return resultados

        except ValueError:
            return {"error": "Por favor, introduce valores numéricos válidos en los campos."}
        except Exception as e:
            return {"error": f"Error en el procesamiento: {str(e)}"}

    def ejecutar_test(self, nombre_test):
        """
        Ejecuta la prueba estadística solicitada sobre el set de datos actual.
        """
        if not self.numeros_actuales:
            return {"paso": False, "msg": "Error: No has generado números en la matriz todavía."}
            
        if nombre_test == 'promedios':
            return ejecutar_test_promedios(self.numeros_actuales)
        elif nombre_test == 'varianza':
            return ejecutar_test_varianza(self.numeros_actuales)
        elif nombre_test == 'chi':
            return ejecutar_test_chi_cuadrada(self.numeros_actuales, intervalos=10)
        elif nombre_test == 'uniformidad':
            return ejecutar_test_uniformidad(self.numeros_actuales)
            
        return {"paso": False, "msg": "Test no reconocido por el sistema."}

    def obtener_datos_grafico(self, tipo_dist, bins, p1, p2):
        """
        Toma los números de la matriz activa, los transforma a la distribución elegida
        y agrupa las frecuencias en intervalos (estilo Histograma de Excel) para Chart.js.
        """
        if not self.numeros_actuales:
            return {"labels": [], "datasets": []}
            
        try:
            cantidad_bins = max(3, int(bins))
            param1 = float(p1) if p1 else 1.0
            param2 = float(p2) if p2 else 1.0
            
            # 1. Transformar los números uniformes (0,1) a la distribución destino
            valores_transformados = transformar_distribuciones(
                self.numeros_actuales, tipo_dist, param1, param2
            )
            
            # 2. Calcular rangos del Histograma
            min_v = min(valores_transformados)
            max_v = max(valores_transformados)
            rango = max_v - min_v
            
            if rango == 0: 
                rango = 1.0  # Evitar división entre cero si todos los valores son idénticos
                
            ancho_barra = rango / cantidad_bins
            conteos = [0] * cantidad_bins
            etiquetas = []
            
            # 3. Construir etiquetas de intervalos estilo Excel: [0.12 - 0.24]
            for i in range(cantidad_bins):
                inf = min_v + (i * ancho_barra)
                sup = inf + ancho_barra
                etiquetas.append(f"[{inf:.2f} - {sup:.2f}]")
                
            # 4. Clasificar valores dentro de los intervalos (frecuencias observadas)
            for val in valores_transformados:
                idx = int((val - min_v) / ancho_barra)
                if idx >= cantidad_bins: 
                    idx = cantidad_bins - 1  # Ajuste para el valor máximo absoluto
                conteos[idx] += 1
                
            # 5. Estructura JSON compatible con el objeto Chart.js de la UI
            return {
                "labels": etiquetas,
                "datasets": [{
                    "label": f"Distribución {tipo_dist.upper()}",
                    "data": conteos
                }]
            }
        except Exception as e:
            print(f"Error procesando gráfico: {e}")
            return {"labels": [], "datasets": []}

if __name__ == '__main__':
    # Instanciar la lógica de control
    api = SimulationAPI()
    
    # Resolver la ruta absoluta de la interfaz de portada
    ruta_inicial = os.path.abspath("Calculadora/Html_Css/calculadora.html")
    
    # Crear la ventana nativa del sistema operativo
    window = webview.create_window(
        title='CyberSim Premium v2.6 - Entorno de Simulación Avanzada',
        url=f"file://{ruta_inicial}",
        js_api=api,         # Expone las funciones de la clase anterior a JavaScript como window.pywebview.api
        width=1200,         # Ancho inicial de la ventana
        height=820,         # Alto inicial de la ventana
        resizable=True,     # Permite agrandar y encoger la pestaña libremente
        min_size=(900, 650) # Límites mínimos de redimensión para no romper el layout neón
    )
    
    # Guardar referencia cruzada de la ventana en la API
    api.set_window(window)
    
    # Arrancar la aplicación de manera local
    # debug=True activa la consola del desarrollador inspeccionando elementos con Click Derecho o F12
    webview.start(debug=True)