import math

def ejecutar_test_promedios(numeros):
    n = len(numeros)
    if n == 0: 
        return {"paso": False, "msg": "No hay datos para analizar."}
        
    promedio = sum(numeros) / n
    # Estadístico de prueba Z0
    z0 = ((promedio - 0.5) * math.sqrt(n)) / math.sqrt(1/12)
    
    # Valor crítico de la distribución normal estándar para alpha = 0.05 (Z_alpha/2 = 1.96)
    limite_critico = 1.96
    paso = abs(z0) < limite_critico
    
    return {
        "paso": paso,
        "valor": round(promedio, 5),
        "z0": round(z0, 5),
        "msg": f"Promedio: {round(promedio,4)} | Z0: {round(z0,4)}"
    }