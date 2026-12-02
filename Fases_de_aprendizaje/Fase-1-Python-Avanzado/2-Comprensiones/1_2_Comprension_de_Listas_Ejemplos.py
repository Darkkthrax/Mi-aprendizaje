# Ejemplo 1.
# Cubo de los 10 primeros números:
cubos = []
for i in range(1, 11):
    cubos.append(i**3)
print(f"Resultado ejemplo 1 (for normal): {cubos}")

# Pero podemos simplificar esta estructura de la siguiente manera:
cubos = [i**3 for i in range(1, 11)]
print(f"Resultado ejemplo 1 (comprensión): {cubos}")


# Ejemplo 2.
def raíz(radicando, índice):
    return radicando ** (1 / índice)


raíces_cúbicas = [raíz(i, 2) for i in range(1, 6)]
print(f"Resultado ejemplo 2: {raíces_cúbicas}")

# Ejemplo 3.
frutas = ["Mango", "Fresa", "Pera", "Manzana", "Uva"]

dulces = [f"Dulce de {fruta}" for fruta in frutas]
print(f"Resultado ejemplo 3: {dulces}")

# Ejemplo 4.
# El triple de los números de un rango del 0 al 10
triples = [i * 3 for i in range(0, 11)]
print(f"Resultado ejemplo 4: {triples}")

# Ejemplo 5.
# Repetir palabras
palabras = ["Hola", "Python", "Variable"]

repetición = [palabra for palabra in palabras for _ in range(2)]
print(f"Resultado ejemplo 5: {repetición}")

# Ejemplo 6.
frutas = ["Mango", "Fresa", "Pera", "Manzana", "Uva", "Mandarina", "Naranja"]

frutas_sin_m = [fruta for fruta in frutas if ("m" not in fruta.lower())]
print(f"Resultado ejemplo 6: {frutas_sin_m}")
