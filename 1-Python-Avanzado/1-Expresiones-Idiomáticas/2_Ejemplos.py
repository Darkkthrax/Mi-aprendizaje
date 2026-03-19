# En este archivo, encontrarás los ejemplos del tema de las "Expresiones Idiomáticas"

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
# print(valor)

# Ejemplo 4.
existencias = 0
mensaje = existencias or "No existen productos"
print(mensaje)