import numpy as np


def trapecio(f, a, b, n):
    x = np.linspace(a, b, n + 1)  # n segmentos -> n+1 puntos
    y = f(x)
    h = (b - a) / n
    # y[1:-1] son los puntos interiores, los que van multiplicados por 2
    return h/2 * (y[0] + 2*np.sum(y[1:-1]) + y[-1])


f = lambda x: 0.2 + 25*x - 200*x**2 + 675*x**3 - 900*x**4 + 400*x**5
I = 1.640533

for n in [1, 2, 4, 8, 16, 32, 64]:
    T = trapecio(f, 0, 0.8, n)
    print(n, T, I - T)
