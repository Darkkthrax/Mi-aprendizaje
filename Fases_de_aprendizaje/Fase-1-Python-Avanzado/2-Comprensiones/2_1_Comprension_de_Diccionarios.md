# Dictionary Comprehension (Comprensión de diccionarios)

Anteriormente, hemos visto cómo crear listas a partir de **comprensiones**. Para los diccionarios, la estructura y la funcionalidad son **muy similares**, aunque con algunos cambios.

## Estructura

Los diccionarios son estructuras de datos que cuentan con elementos de **clave y valor**, así que la **expresión** de la estructura cambiará. Además, se debe almacenar utilizando un par de **llaves ({})** para que Python comprenda que se está creando un diccionario:

```python
{clave:valor for elemento in iterable}
```

Hay que destacar que esta es la estructura básica. Vamos a ahondar con algunos ejemplos el funcionamiento de la comprensión de diccionarios.

**Ejemplo básico:**

Supongamos que necesitamos asignar posiciones a una lista de corredores. Podríamos hacerlo de la siguiente manera:

```python
corredores = ["Fernanda", "Pedro", "Luisa", "María", "Juan"]
# Los corredores deben estar en orden de llegada.

posicionamiento = {corredores[i]:i+1 for i in range(0, len(corredores))}
# {'Fernanda': 1, 'Pedro': 2, 'Luisa': 3, 'María': 4, 'Juan': 5}
```

>[!NOTE]
> En este caso, el orden de los corredores **debe** estar en orden ascendente de llegada.

**Ejemplo con 2 listas:**

Podemos usar comprensiones de diccionarios para crear los elementos a partir de **2 listas**. Para hacerlo, podemos hacerlo de la siguiente manera:

Supongamos que tenemos una lista de carnes con su proteína por cada 100g (ambas ordenadas previamente):

```python
carnes = ["Pollo", "Res", "Pavo", "Cerdo", "Conejo"]
proteínas = [27, 26, 29, 27, 33]

info_nutricional = {carnes[i]:proteínas[i] for i in range(0, len(carnes))}
# {'Pollo': 27, 'Res': 26, 'Pavo': 29, 'Cerdo': 27, 'Conejo': 33}
```

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
