# Ejemplo 1.
# Cubo de los 10 primeros números:
cubos = []
for i in range(1, 11):
    cubos.append(i**3)
print(cubos)

# Pero podemos simplificar esta estructura de la siguiente manera:
cubos = [i**3 for i in range(1,11)]
print(cubos)