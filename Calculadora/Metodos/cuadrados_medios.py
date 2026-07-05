def generar_cuadrados_medios(semilla, iteraciones):
    resultados = []
    X = int(semilla)
    tamano = len(str(semilla)) # Cantidad de dígitos original (D)
    
    for i in range(int(iteraciones)):
        X_cuadrado = X ** 2
        # Asegurar que el string tenga el doble de tamaño (2D) rellenando con ceros
        str_cuadrado = str(X_cuadrado).zfill(tamano * 2)
        
        # Calcular los índices para extraer el centro
        inicio = (len(str_cuadrado) - tamano) // 2
        fin = inicio + tamano
        
        centro_str = str_cuadrado[inicio:fin]
        centro_int = int(centro_str)
        
        # Generar el número pseudoaleatorio entre 0 y 1
        ri = centro_int / (10 ** tamano)
        
        resultados.append({
            "iteracion": i + 1,
            "xi_completo": X_cuadrado,
            "xi_medio": centro_str,
            "pseudo": ri
        })
        
        X = centro_int # El centro pasa a ser la nueva semilla
        if X == 0: # Romper bucle si se degenera a cero
            # Rellenar el resto de iteraciones con ceros para no colapsar la tabla
            for j in range(i + 1, int(iteraciones)):
                resultados.append({
                    "iteracion": j + 1,
                    "xi_completo": 0,
                    "xi_medio": "0" * tamano,
                    "pseudo": 0.0
                })
            break
            
    return resultados