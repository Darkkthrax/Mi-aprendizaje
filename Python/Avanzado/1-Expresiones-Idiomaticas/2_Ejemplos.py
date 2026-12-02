# En este archivo, encontrarás los ejemplos del tema de las "Expresiones Idiomáticas"
mensaje: int | str

# Ejemplo 1.
edad = 18
mensaje = "La persona puede votar." if edad >= 18 else "La persona no puede votar."
print(f"Resultado ejemplo 1: {mensaje}")

# Ejemplo 2.
Puntaje_total = 9.5
mensaje = ("El estudiante perdió.", "El estudiante ganó.")[Puntaje_total >= 6]
print(f"Resultado ejemplo 2: {mensaje}")

# Ejemplo 3. (Estará comentado debido a que generará un error).
# condicion = True
# print(3 if condicion else 1/0)

# valor = (1/0, 3)[condicion]
# print(f"Resultado ejemplo 3: {valor}")

# Ejemplo 4.
existencias = 0
mensaje = existencias or "No existen productos"
print(f"Resultado ejemplo 4: {mensaje}")

# Ejemplo 5.
cuadrados = [i**2 for i in range(1, 5)]
print(f"Resultado ejemplo 5: {cuadrados}")

# Ejemplo 6.
cuadrados = []

for i in range(1, 5):
    cuadrados.append(i**2)
print(f"Resultado ejemplo 6: {cuadrados}")
