def generar_productos_medios(semilla1, semilla2, iteraciones):
    resultados = []
    X0 = int(semilla1)
    X1 = int(semilla2)
    tamano = len(str(X0))
    
    for i in range(int(iteraciones)):
        producto = X0 * X1
        prod_str = str(producto).zfill(tamano * 2)
        
        # Extracción de los dígitos centrales
        inicio = (len(prod_str) - tamano) // 2
        centro = int(prod_str[inicio:inicio + tamano])
        ri = centro / (10 ** tamano)
        
        resultados.append({
            "iteracion": i + 1,
            "xi_completo": producto,
            "xi_medio": f"{centro:04d}",
            "pseudo": ri
        })
        X0 = X1
        X1 = centro
    return resultados