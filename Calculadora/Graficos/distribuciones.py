import math
import random

def transformar_distribuciones(numeros, tipo, param1=1.0, param2=1.0):
    """Transforma los Ri generados a diferentes distribuciones de probabilidad"""
    resultados = []
    
    for r in numeros:
        if r <= 0: r = 0.0001 # Prevenir errores logarítmicos
        if r >= 1: r = 0.9999
        
        if tipo == 'uniforme':
            # param1 = a, param2 = b
            val = param1 + (param2 - param1) * r
        elif tipo == 'exponencial':
            # param1 = lambda
            val = -math.log(1 - r) / param1
        elif tipo == 'normal':
            # Box-Muller usando un r secundario aleatorio
            r2 = random.random()
            val = param1 + param2 * (math.sqrt(-2 * math.log(r)) * math.cos(2 * math.pi * r2))
        elif tipo == 'weibull':
            # param1 = alfa (escala), param2 = beta (forma)
            val = param1 * (-math.log(1 - r)) ** (1 / param2)
        elif tipo == 'k-erlang':
            # param1 = k (entero), param2 = mu
            k = max(1, int(param1))
            prod_r = math.prod([random.random() for _ in range(k)])
            val = - (math.log(prod_r) if prod_r > 0 else -7) / param2
        elif tipo == 'gamma':
            # Aproximación rápida para Gamma
            val = sum([-math.log(max(0.001, random.random())) for _ in range(max(1, int(param1)))]) / param2
        else:
            val = r
            
        resultados.append(val)
    return resultados