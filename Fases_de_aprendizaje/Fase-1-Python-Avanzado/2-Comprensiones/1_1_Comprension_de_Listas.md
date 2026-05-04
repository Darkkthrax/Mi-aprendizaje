# LIST COMPREHENSION (Comprensión de listas)

Son expresiones que permiten crear **listas de elementos** utilizando **1** línea de código directamente en el interior de las listas. Son parte de las _expresiones idiomáticas_.

Un pequeño ejemplo comparativo de cómo crear una lista (de manera tradicional y con comprensión), es la siguiente:

```python
# Cubo de los 10 primeros números:
cubos = []
for i in range(1, 11):
    cubos.append(i**3)
# cubos = [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]

# Pero podemos simplificar esta estructura de la siguiente manera:
cubos = [i**3 for i in range(1,11)]
# cubos = [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]
```

Con esta manera simplificada, ahorramos líneas de código y construimos listas eficientemente.

## Estructura

Para crear una comprensión de lista, se sigue una estructura similar a esta:

```python
[expresión for {elemento_del_iterable} in {iterable}]
```

Donde:

- `expresión` puede ser un **código** de una línea que maneje el `elemento_del_iterable` para agregarlo o modificarlo de la lista; o un **llamado a una función** que **devuelva** un valor para agregarlo a la lista.
- `elemento_del_iterable` será la **variable** que almacenará temporalmente cada elemento del `iterable` para ser utilizado en la `expresión`.
- `iterable` será cualquier **función o estructura de datos** que permita al ciclo `for` iterar por sus elementos.

Con esta estructura, se pueden almacenar resultados de funciones, modificaciones de una lista previamente creada, modificaciones de un rango numérico, entre muchas otras posibilidades. Algunos ejemplos:

**Ejemplo con función:**

```python
def raíz(número, índice):
    return número**(1/índice)

raíces_cuadradas = [raíz(i, 2) for i in range(1, 6)]
# [1.0, 1.4142135623730951, 1.7320508075688772, 2.0, 2.23606797749979]
```
**Ejemplo modificando una lista:**

```python
frutas = ["Mango", "Fresa", "Pera", "Manzana", "Uva"]

dulces = [f"Dulce de {fruta}" for fruta in frutas]
# ['Dulce de Mango', 'Dulce de Fresa', 'Dulce de Pera', 'Dulce de Manzana', 'Dulce de Uva']
```

**Ejemplo modificando un rango numérico:**

```python
# El triple de los números de un rango del 0 al 10
triples = [i*3 for i in range(0, 11)]
# [0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30]
```

---

### Anidar ciclos de comprensión

También se pueden **anidar** ciclos _for_ para **repetir** operaciones en una comprensión:

```python
# Repetir palabras
palabras = ["Hola", "Python", "Variable"]

repetición = [palabra for palabra in palabras for _ in range(2)]
# ['Hola', 'Hola', 'Python', 'Python', 'Variable', 'Variable']
```

En este ejemplo, las palabras de la lista inicial se repitieron 2 veces.

---

### Agregar condicionales

Una gran ventaja con la que cuentan las comprensiones de listas es **poder agregar condicionales** para filtrar información. Para hacerlo, se agrega **después del ciclo** un operador ternario **sin una sección _else_**:

```python
[expresión for elemento in iterable if condición]
```

Un ejemplo podría ser:

```python
frutas = ["Mango", "Fresa", "Pera", "Manzana", "Uva", "Mandarina", "Naranja"]

frutas_sin_m = [fruta for fruta in frutas if ("m" not in fruta.lower())]
# ['Fresa', 'Pera', 'Uva', 'Naranja']
```

>[!NOTE]
> Si se coloca la sección _"else"_, el código generará un **error**.

>[!TIP]
> [Aquí](./1_2_Comprensión_de_Listas_Ejemplos.py) puedes revisar los ejemplos que vimos en este archivo.

La siguiente lección mostrará cómo funcionan las **comprensiones de diccionarios**.

- [Comprensión de diccionarios](./2_1_Comprensión_de_Diccionarios.md)

---

## Referencias:

1. [El Libro de Python - List Comprehensions](https://ellibrodepython.com/list-comprehension-python)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
