import numpy as np

grid = np.random.choice([0, 1], size=(10, 10), p=[0.3, 0.7])

base = np.random.uniform(0.25, 0.4, size=10)

vegetation = np.random.choice([0.7, 1.0, 1.3], size=(10, 10))

humidity = np.random.choice([0.6, 1.0, 1.3], size=(10, 10))

base = base*grid #Convertir p_base a 0 en celdas vacías
vegetation = vegetation*grid
humidity = humidity*grid

pi = base*vegetation*humidity

# Probabilidad de que ninguna celda encienda la celda a considerar
p_none = (
    (1-pi[:-2, :-2]) * (1-pi[:-2, 1:-1]) * (1-pi[:-2, 2:]) *
    (1-pi[1:-1, :-2])                * (1-pi[1:-1, 2:]) *
    (1-pi[2:, :-2]) * (1-pi[2:, 1:-1]) * (1-pi[2:, 2:])
)

p_ignition = 1 - p_none

# Por ahora el promedio de p_ignicion es bastante alto
# vale la pena revisar el por qué y considerar ajustes

print(grid)

print(pi)

print(p_ignition)

print(np.mean(p_ignition))