# EXPRESIONES IDIOMÁTICAS EN PYTHON

Python permite manejar **expresiones idiomáticas**. Son expresiones que permiten ejecutar algunas estructuras propias de Python con **diferentes sintaxis**. Permiten optimizar e interactuar de diferentes maneras con el código, permitiendo crear código más dinámico. Existen varias expresiones idiomáticas:

## Operadores Ternarios

Son estructuras condicionales que, en ocasiones, **pueden reemplazar** a la estructura condicional convencional. Permiten comparar condiciones para saber si su resultado es verdadero o falso y sus sintaxis pueden variar, dependiendo de la situación. Teniendo la siguiente estructura, se explicarán los diferentes operadores ternarios.

```python
# Estructura convencional de un condicional
if condición:
    código_si_verdadero
else:
    código_si_falso
```

> [!NOTE] Nota
> Puedes probar los ejemplos funcionales que aparezcan en este documento en el archivo **[2. Ejemplos.py](/1-Python-Avanzado/1-Expresiones-Idiomáticas/2_Ejemplos.py)** que encontrarás en esta carpeta.

---

### 1. Operador Ternario Común

El operador ternario más común que hay en Python tiene el siguiente formato:

```python
código_si_verdadero if condición else código_si_falso
```

Permite crear una estructura condicional **en 1 sola línea** de código, de manera que sea más legible y menos extensa que la forma convencional. Un ejemplo puede ser:

```python
edad = 18
mensaje = "La persona puede votar" if edad >= 18 else: "La persona no puede votar."
print(mensaje)
```

> [!Warning] Advertencia
> Un problema que tienen la mayoría de operadores ternarios es que **solo permiten ejecutar 1 línea de código** en cada resultado de la expresión. Se permiten utilizar funciones si se requiere ejecutar un bloque de código más extenso en caso de cumplir o no una condición, o devolverá un valor único o estructura de datos de cualquier tipo.

---

### 2. Operador Ternario con Tupla

Este operador es muy similar al anterior, solo que **separa la condición del los resultados** para que sea más legible de leer. No es una expresión que sea muy utilizada, pero puede ser una opción útil.

```python
(código_si_verdadero, código_si_falso)[condición]
```

Un ejemplo podría ser el siguiente:

```python
Puntaje_total = 9.5
mensaje = ("El estudiante perdió.", "El estudiante ganó")[Puntaje_total >= 6]
print(mensaje)
```

Funciona debido a que Python puede tomar los valores booleanos de la siguiente manera: `True = 1` y `False = 0`, de manera que guardará el elemento que se encuentre en la posición que marque la **condición** en el índice.

Algo a tener en cuenta es que Python primero crea la tupla antes de ejecutar la condición en el índice, por lo que puede generar errores inesperados si, en alguno de los resultados, hay código que no es compatible o que directamente genera un error grave. Vamos a compararlo con el operador ternario común:

```python
condición = True
print(3 if condición else 1/0)

valor = (1/0, 3)[condición]
print(valor)
```

Por ejemplo, este código, el operador ternario común **no ejecutará el error** antes de hacer la expresión condicional, lo ejecutará si la condición es `False`, por lo que puede imprimir "3" sin problemas. Por otro lado, el operador ternario con tuplas genera un error de división entre cero: `ZeroDivisionError: division by zero` debido a que se tiene que crear primero la tupla para luego hacer la condición y recibir un resultado.

---

### 3. Abreviación ternaria

Por último, otra forma de crear una expresión condicional es mediante la **abreviación ternaria**. Permite comparar si hay elementos que están definidos o que devuelven un valor **verdadero**. Si no se cumple alguna de las condiciones, se puede asignar un valor en la expresión para verificar este incumplimiento.

Su sintaxis es la siguiente:

```python
condición or "mensaje"
```

Su sintaxis es sencilla, pero permite almacenar un estado para ser verificado, por ejemplo:

```python
existencias = 0
mensaje = existencias or "No existen productos"
print(mensaje)
```

Mostrará el mensaje alternativo con cualquiera de las siguiente opciones: `0, False, None, [], (), {}, set()`

---

## Comprensiones de estructuras de datos.

Python cuenta con maneras simplificadas para crear elementos en listas, diccionarios y sets (o conjuntos). También cuentan como expresiones idiomáticas porque permite la **definición de elementos** en estructuras de datos de manera más **simplificada**. Un breve ejemplo, podría ser el siguiente:

```python
# Creación de una lista con los cuadrados desde el 1 al 5
cuadrados = [i**2 for i in range(1, 5)]
```
De esta manera, nos ahorramos varias líneas de código creando los elementos necesarios únicamente con **1 sola línea de código**. Si lo hiciéramos de la manera tradicional, quedaría de la siguiente manera:

```python
cuadrados = []

for i in range(1,5):
    cuadrados.append(i**2)
```

En la siguiente sección se profundizará más sobre los tipos de comprensiones que existen en Python.

- [Comprensión de listas](/1-Python-Avanzado/2-Comprensiones/1_Comprensión_de_Listas.md)

---

## Referencias

1. [Python Intermedio - 6. Operadores Ternarios](https://python-intermedio.readthedocs.io/es/latest/ternary_operators.html)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
