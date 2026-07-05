import math

def test_promedios(numeros):
    n = len(numeros)
    if n == 0: return {"paso": False, "msg": "Sin datos"}
    promedio = sum(numeros) / n
    # Estadístico Z0
    z0 = ((promedio - 0.5) * math.sqrt(n)) / math.sqrt(1/12)
    paso = abs(z0) < 1.96 # Al 95% de confianza (Alpha = 0.05)
    return {"paso": paso, "valor": round(promedio, 4), "z0": round(z0, 4), "limite": 1.96}

def test_varianza(numeros):
    n = len(numeros)
    if n <= 1: return {"paso": False, "msg": "Muestra insuficiente"}
    promedio = sum(numeros) / n
    varianza = sum((x - promedio) ** 2 for x in numeros) / (n - 1)
    
    # Límites aceptables aproximados para el test de varianza al 95%
    lim_inf = (n - 1) - 1.96 * math.sqrt(2 * (n - 1))
    lim_sup = (n - 1) + 1.96 * math.sqrt(2 * (n - 1))
    valor_validador = (12 * (n - 1) * varianza)
    
    paso = lim_inf <= valor_validador <= lim_sup
    return {"paso": paso, "valor": round(varianza, 4), "lim_inf": round(lim_inf, 2), "lim_sup": round(lim_sup, 2)}

def test_chi_cuadrada(numeros, intervalos=10):
    n = len(numeros)
    if n < intervals: return {"paso": False, "msg": "Pocos datos"}
    
    frec_esperada = n / intervalos
    frec_observada = [0] * intervalos
    
    for num in numeros:
        idx = min(int(num * intervalos), intervalos - 1)
        frec_observada[idx] += 1
        
    chi_cuadrado = sum(((o - frec_esperada) ** 2) / frec_esperada for o in frec_observada)
    # Valor crítico aproximado para grados de libertad comunes al 95%
    valor_critico = intervalos + 1.96 * math.sqrt(2 * intervalos) 
    
    return {"paso": chi_cuadrado < valor_critico, "valor": round(chi_cuadrado, 4), "critico": round(valor_critico, 4)}