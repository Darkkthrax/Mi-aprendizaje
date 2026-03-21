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

### Estructura

Para crear una comprensión de lista, se sigue una estructura similar a esta:

```python
[expresión for {elemento_del_iterable} in {iterable}]
```

---

## Referencias:

1. [El Libro de Python - List Comprehensions](https://ellibrodepython.com/list-comprehension-python)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
