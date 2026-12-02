# Ejemplo 1.
corredores = ["Fernanda", "Pedro", "Luisa", "María", "Juan"]
# Los corredores deben estar en orden de llegada.

posicionamiento = {corredores[i]: i + 1 for i in range(0, len(corredores))}
print(f"Resultado ejemplo 1: {posicionamiento}")

# Ejemplo 2.
carnes = ["Pollo", "Res", "Pavo", "Cerdo", "Conejo"]
proteínas = [27, 26, 29, 27, 33]

info_nutricional = {carnes[i]: proteínas[i] for i in range(0, len(carnes))}
print(f"Resultado ejemplo 2: {info_nutricional}")
