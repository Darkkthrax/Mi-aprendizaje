# Ejemplo 1.
# Cubo de los 10 primeros números:
cubos = []
for i in range(1, 11):
    cubos.append(i**3)
print(cubos)

# Pero podemos simplificar esta estructura de la siguiente manera:
cubos = [i**3 for i in range(1,11)]
print(cubos)

# Ejemplo 2.
def raíz(radicando, índice):
    return radicando**(1/índice)

raíces_cúbicas = [raíz(i, 2) for i in range(1, 6)]
print(f"Resultado ejemplo 2: {raíces_cúbicas}")

# Ejemplo 3.
frutas = ["Mango", "Fresa", "Pera", "Manzana", "Uva"]

dulces = [f"Dulce de {fruta}" for fruta in frutas]
print(f"Resultado ejemplo 3: {dulces}")