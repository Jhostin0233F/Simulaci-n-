# principal.py
import os
import sys
import webview  # Librería nativa para conectar HTML/JS con Python

# CORRECCIÓN DE RUTAS: Indicarle a Python que busque dentro de la carpeta 'Calculadora'
base_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(base_dir)
sys.path.append(os.path.join(base_dir, 'Calculadora'))

# Ahora Python sí encontrará las carpetas perfectamente
from Metodos.cuadrados_medios import generar_cuadrados_medios
from Metodos.productos_medios import generar_productos_medios
from Metodos.multiplicador_constante import generar_multiplicador_constante

# Importación de distribuciones analíticas
from Graficos.distribuciones import transformar_distribuciones

# Importaciones de tus pruebas estadísticas
from Pruebas.promedios import ejecutar_test_promedios
from Pruebas.chi_cuadrada import ejecutar_test_chi_cuadrada
from Pruebas.uniformidad import ejecutar_test_uniformidad

class PuenteJavascriptPython:
    """
    Esta clase expone sus funciones directamente a JavaScript.
    Cualquier método aquí dentro puede ser llamado desde tu HTML/JS.
    """
    def __init__(self):
        self.ultimo_resultados = []
        self.ultimo_ri = []

    def _ejecutar_generador_por_metodo(self, metodo, semilla, semilla2, constante, iteraciones):
        resultados_metodo = []
        if metodo == 'Cuadrados Medios':
            resultados_metodo = generar_cuadrados_medios(semilla, iteraciones)
        elif metodo == 'Productos Medios':
            resultados_metodo = generar_productos_medios(semilla, semilla2, iteraciones)
        elif metodo == 'Multiplicador Constante':
            resultados_metodo = generar_multiplicador_constante(constante, semilla, iteraciones)
        return resultados_metodo

    def procesar_generacion(self, metodo, semilla1, semilla2, iteraciones):
        try:
            iteraciones = int(iteraciones or 10)
            semilla1 = str(semilla1 or '').strip()
            semilla2 = str(semilla2 or '').strip()

            if not metodo:
                return {"error": "No se seleccionó un método de generación."}

            if metodo == 'Cuadrados Medios' and not semilla1:
                return {"error": "Ingrese una semilla válida para Cuadrados Medios."}
            if metodo == 'Productos Medios' and (not semilla1 or not semilla2):
                return {"error": "Ingrese ambas semillas para Productos Medios."}
            if metodo == 'Multiplicador Constante' and (not semilla1 or not semilla2):
                return {"error": "Ingrese el multiplicador y la semilla para Multiplicador Constante."}

            resultados_metodo = []
            if metodo == 'Cuadrados Medios':
                resultados_metodo = self._ejecutar_generador_por_metodo(metodo, semilla1, '', '', iteraciones)
            elif metodo == 'Productos Medios':
                resultados_metodo = self._ejecutar_generador_por_metodo(metodo, semilla1, semilla2, '', iteraciones)
            elif metodo == 'Multiplicador Constante':
                resultados_metodo = self._ejecutar_generador_por_metodo(metodo, semilla2, '', semilla1, iteraciones)

            if not resultados_metodo:
                return {"error": "No se pudieron generar números con los parámetros provistos."}

            self.ultimo_resultados = resultados_metodo
            self.ultimo_ri = [item['pseudo'] for item in resultados_metodo]
            return resultados_metodo
        except Exception as e:
            return {"error": f"Error en el motor de Python: {str(e)}"}

    def ejecutar_simulacion_estocastica(self, data):
        try:
            if isinstance(data, dict):
                metodo = data.get('metodo')
                iteraciones = int(data.get('iteraciones', 100))
                semilla = data.get('semilla')
                semilla2 = data.get('semilla2')
                constante = data.get('constante')
                tipo_distribucion = data.get('distribucion', 'uniforme')
                param1 = float(data.get('param1', 1.0))
                param2 = float(data.get('param2', 1.0))
            else:
                metodo = data
                iteraciones = 100
                semilla = None
                semilla2 = None
                constante = None
                tipo_distribucion = 'uniforme'
                param1 = 1.0
                param2 = 1.0

            resultados_metodo = self._ejecutar_generador_por_metodo(
                metodo,
                semilla,
                semilla2,
                constante,
                iteraciones,
            )

            numeros_ri = [item['pseudo'] for item in resultados_metodo]
            if not numeros_ri:
                return {"error": "No se pudieron generar números con los parámetros provistos."}

            self.ultimo_resultados = resultados_metodo
            self.ultimo_ri = numeros_ri

            numeros_transformados = transformar_distribuciones(numeros_ri, tipo_distribucion, param1, param2)

            test_p = ejecutar_test_promedios(numeros_ri)
            test_chi = ejecutar_test_chi_cuadrada(numeros_ri)
            test_uni = ejecutar_test_uniformidad(numeros_ri)
            test_v = {"paso": True, "msg": "Varianza: En espera de tu archivo varianza.py..."}

            return {
                "tabla_metodo": resultados_metodo,
                "numeros_ri": numeros_ri,
                "numeros_transformados": numeros_transformados,
                "pruebas": {
                    "promedios": test_p,
                    "chi_cuadrada": test_chi,
                    "uniformidad": test_uni,
                    "varianza": test_v
                }
            }
        except Exception as e:
            return {"error": f"Error en el motor de Python: {str(e)}"}

    def ejecutar_test(self, tipo):
        if not self.ultimo_ri:
            return {"paso": False, "msg": "Primero construya una matriz para poder ejecutar las pruebas."}

        tipo = str(tipo or '').lower()
        if tipo in ('promedios', 'promedio', 'media'):
            return ejecutar_test_promedios(self.ultimo_ri)
        if tipo in ('chi', 'chi_cuadrada', 'chi2'):
            return ejecutar_test_chi_cuadrada(self.ultimo_ri)
        if tipo in ('uniformidad', 'ks', 'kolmogorov'):
            return ejecutar_test_uniformidad(self.ultimo_ri)
        return {"paso": False, "msg": f"La prueba '{tipo}' no está soportada."}


if __name__ == '__main__':
    api_puente = PuenteJavascriptPython()
    
    # Ruta de tu menú principal interactivo (index.html de los 4 fondos)
    ruta_menu_html = os.path.join(base_dir, 'index.html')
    
    print("Iniciando suite de simulación...")
    
    webview.create_window(
        title='Suite de Simulación Estocástica',
        url=ruta_menu_html,
        js_api=api_puente,
        width=1366,
        height=768,
        resizable=True
    )
    
    # CAMBIA ESTO agregando debug=True
    webview.start(debug=True)