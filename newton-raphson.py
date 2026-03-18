import math

# Definimos la función
def f(x):
    return x - math.exp(-x)

# Definimos la derivada
def df(x):
    return 1 + math.exp(-x)

# Método de Newton-Raphson
def newton_raphson(x0, tol=1e-6, max_iter=100):
    x = x0
    for i in range(max_iter):
        x_new = x - f(x)/df(x)
        
        print(f"Iteración {i+1}: x = {x_new}")
        
        # Condición de parada
        if abs(x_new - x) < tol:
            return x_new
        
        x = x_new
    
    return x

# Valor inicial
x0 = 0.5

# Ejecutar el método
sol = newton_raphson(x0)

print("\nSolución aproximada:", sol)