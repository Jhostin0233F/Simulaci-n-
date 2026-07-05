def ejecutar_test_uniformidad(numeros):
    n = len(numeros)
    if n == 0: 
        return {"paso": False, "msg": "Sin datos."}
        
    # Ordenar los números de menor a mayor de manera obligatoria
    numeros_ordenados = sorted(numeros)
    
    d_max = 0.0
    
    for i in range(n):
        r_i = numeros_ordenados[i]
        # Comparación matemática superior e inferior de la curva acumulada
        d_mas = ((i + 1) / n) - r_i
        d_menos = r_i - (i / n)
        
        max_local = max(d_mas, d_menos)
        if max_local > d_max:
            d_max = max_local
            
    # Valor crítico estándar K-S para un alpha = 0.05 (Aproximación para n > 35)
    if n > 35:
        valor_critico = 1.36 / (n ** 0.5)
    else:
        # Valores estáticos de tabla simplificados para muestras pequeñas
        valor_critico = 0.565 if n == 10 else 0.320
        
    paso = d_max < valor_critico
    return {
        "paso": paso,
        "valor": round(d_max, 5),
        "msg": f"D-Max K-S: {round(d_max,4)} | Límite Crítico: {round(valor_critico,4)}"
    }