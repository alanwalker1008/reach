# Señales de Prueba
x1 = [1, 1, 1, 1, 1]
x2 = [1, 1, 1]

def convolucionar(x1, x2):
    L1 = len(x1)
    L2 = len(x2)
    
    # La longitud de la señal convolucionada es:
    L_y = L1 + L2 - 1

    # Inicializar la señal resultante con ceros
    y = [0] * L_y

    for n in range(L_y):
        # El indice para x1 es k
        for k in range(L1):
            # El índice para x2 es n - k
            indice_x2 = n - k

            # Comprobar que el índice de x2 esté dentro de los límites [0, L2 - 1]
            if 0 <= indice_x2 < L2:
                y[n] += x1[k] * x2[indice_x2]

    return y

# Resultado
resultado = convolucionar(x1, x2)
print(f"Señal x1: {x1}")
print(f"Señal x2: {x2}")
print(f"Resultado de la Convolución y: {resultado}")
#mensaje ramdom