 ## import numpy as np


## def trapecio(f, a, b, n):
   # x = np.linspace(a, b, n + 1)  # n segmentos -> n+1 puntos
   # y = f(x)
   #  h = (b - a) / n
    # y[1:-1] son los puntos interiores, los que van multiplicados por 2
   # return h/2 * (y[0] + 2*np.sum(y[1:-1]) + y[-1])


# f = lambda x: 0.2 + 25*x - 200*x**2 + 675*x**3 - 900*x**4 + 400*x**5
# I = 1.640533

# for n in [1, 2, 4, 8, 16, 32, 64]:
    # T = trapecio(f, 0, 0.8, n)
    # print(n, T, I - T) 


import numpy as np ## no logré ejecutar scipy 

def trapecio(f, a, b, n): ## la función f, los límites entre a y b, y la cantidad de segmentos
    x = np.linspace(a, b, n + 1) ## se crean puntos entre esos espacios a y b, se crean n+1 puntos 
    y = f(x) ## se evalúa la función 
    h = (b - a) / n ## se cálcula h 

    return (h / 2) * (
        y[0] + 2 * np.sum(y[1:-1]) + y[-1]
    ) ## aplicamos formula 

f = lambda x: np.exp(x**2)

a = 1
b = 3

# Valor de referencia de la integral
I_real = 1542.722  # Aproximación numérica ## ya que no pude usar scipy toca cálcular la integral y colocar su valor real así para calcular error

for n in [2, 4, 8, 16, 32, 64]:
    resultado = trapecio(f, a, b, n)
    error = abs(I_real - resultado)

    print(f"n = {n}")
    print(f"Integral aproximada: {resultado}")
    print(f"Error absoluto: {error}")
    