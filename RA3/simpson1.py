
import math


def simpson_13(f, a, b, n):
    if n % 2 != 0: ## para este método n debe ser par (pq va de punto a punto)
        raise ValueError("n debe ser par")

    h = (b - a) / n ## cálculamos la distancia entre segmentos :3 
    suma = f(a) + f(b) ## la suma que va dentro de la fórmula 

    for i in range(1, n): ## empezamos en 1 y terminamos en n porque recorre desde 1 a n-1, en la anterior suma cálculamos los extremos, x0 y xn 
        x = a + i * h ## se cálcula la cantidad de x para cada i c: 

        if i % 2 == 0: ## si el resto de dividir por 2 es cero es par, entonces múltiplicamos por 2 
            suma += 2 * f(x) ## y acá aplicamos la sumatoria por cada x que cálculamos y se suma a lo que ya teníamos arriba 
        else:
            suma += 4 * f(x) ## sino es impar y múltiplicamos por 4 

    return (h / 3) * suma ## devuelve la fórmula final 


def f(x):
    return 1/x ## definimos la función :3 


a = 1
b = 2

n = 2 ## nos pide la cantidad de n a utilizar :D

resultado = simpson_13(f, a, b, n) #para guardar el resultado llamamos a la función y entregamos los valores definidos 

print("Resultado de Simpson 1/3:", resultado) ## se muestra el resultado obtenido :3 

resultado_integral = math.log(2)
print(resultado) 

error_real= abs(resultado_integral - resultado)
print(error_real)