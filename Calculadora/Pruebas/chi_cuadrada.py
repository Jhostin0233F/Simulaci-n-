import math

def ejecutar_test_chi_cuadrada(numeros, intervalos=10):
    n = len(numeros)
    if n < intervalos:
        return {"paso": False, "msg": f"Muestra muy pequeña. Mínimo {intervalos} datos."}
        
    frec_esperada = n / intervalos
    frec_observada = [0] * intervalos
    
    # Clasificar los números en los bins correspondientes
    for num in numeros:
        posicion = int(num * intervalos)
        if posicion >= intervalos: 
            posicion = intervalos - 1
        frec_observada[posicion] += 1
        
    # Calcular estadístico Chi-Cuadrada
    suma_chi = 0
    for o in frec_observada:
        suma_chi += ((o - frec_esperada) ** 2) / frec_esperada
        
    # Valor de referencia crítico aproximado para la tabla Chi-cuadrada (grados de libertad = intervalos - 1)
    grados_libertad = intervalos - 1
    valor_critico = grados_libertad + 1.96 * math.sqrt(2 * grados_libertad)
    
    paso = suma_chi < valor_critico
    return {
        "paso": paso,
        "valor": round(suma_chi, 5),
        "msg": f"Chi-Calc: {round(suma_chi,3)} | Límite Máx: {round(valor_critico,3)}"
    }