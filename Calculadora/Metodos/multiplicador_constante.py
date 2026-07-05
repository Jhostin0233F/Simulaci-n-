def generar_multiplicador_constante(constante, semilla, iteraciones):
    resultados = []
    a = int(constante)
    X = int(semilla)
    tamano = len(str(X))
    
    for i in range(int(iteraciones)):
        producto = a * X
        prod_str = str(producto).zfill(tamano * 2)
        
        inicio = (len(prod_str) - tamano) // 2
        centro = int(prod_str[inicio:inicio + tamano])
        ri = centro / (10 ** tamano)
        
        resultados.append({
            "iteracion": i + 1,
            "xi_completo": producto,
            "xi_medio": f"{centro:04d}",
            "pseudo": ri
        })
        X = centro
    return resultados