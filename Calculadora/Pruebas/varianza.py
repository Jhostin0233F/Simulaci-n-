import math

def ejecutar_test_varianza(numeros):
    n = len(numeros)
    if n <= 1: 
        return {"paso": False, "msg": "Se necesitan al menos 2 números."}
        
    promedio = sum(numeros) / n
    varianza = sum((x - promedio) ** 2 for x in numeros) / (n - 1)
    
    # Cálculo de límites utilizando aproximación Chi-Cuadrada para muestras normales/grandes
    # Al 95% de confianza
    lim_inf = (n - 1) - 1.96 * math.sqrt(2 * (n - 1))
    lim_sup = (n - 1) + 1.96 * math.sqrt(2 * (n - 1))
    validador = 12 * (n - 1) * varianza
    
    paso = lim_inf <= validador <= lim_sup
    
    return {
        "paso": paso,
        "valor": round(varianza, 5),
        "msg": f"Varianza: {round(varianza,4)} (Rango Validador: {round(lim_inf,1)} a {round(lim_sup,1)})"
    }