# VERIFICACIÓN DE TIPOS CON MYPY

`mypy` es un programa opcional utilizado para **verificar los tipos de datos** de variables o funciones que estén tipados manera dinámica o estática. Utiliza los estándares de **PEP 484**.

Es útil para verificar los tipos de datos, al ser una herramienta estática, permite notificar cuándo se utiliza mal un tipo de dato sin necesidad de ejecutar un programa. Además, el programa puede **inferir** los tipos de datos utilizados; ayudando al mantenimiento, la legibilidad y la depuración de código.

Es parecido a un _linter_ debido a que **no ejecuta el código** para verificar los tipos de datos.

---

## Instalación y uso básico de mypy

Para instalar `mypy`, se utiliza el comando `pip install mypy`. Una vez instalado, se habilita el comando `mypy` para verificar el tipo de datos utilizados dentro de los archivos Python.

Para usarlo, basta con usar el comando `mypy <ruta>`, donde la ruta será el nombre o ruta del archivo o directorio al que se verificarán los tipos de datos.

Se puede utilizar el comando `mypy .` para revisar **todos** los archivos del directorio actual.

---

## Tipado Dinámico y Estático

Al utilizar `mypy`, es importante destacar los 2 tipos de verificación de tipos de datos que utiliza: el tipado **dinámico** y  **estático**.

### Tipado dinámico

Cuando se programa en Python, al declarar una variable o un parámetro con un valor directo (un _string_, un número, un decimal, etc.), Python comprenderá automáticamente el tipo de dato que recibe. A esto se le llama **tipado dinámico**, debido a que no es necesario declarar explícitamente el tipo de dato que contiene una variable, parámetro o función.

Por ejemplo:

```python
mi_numero = 3           # Python detecta que "mi_numero" almacena un entero (Integer)
mi_palabra = "Hola!"    # Python detecta que "mi_palabra" almacena un String (o cadena de texto)

def sumar(a, b):        # Python detectará automáticamente los valores de los parámetros
    return a + b        # Pero mypy NO detectará errores en funciones de tipado dinámico
```

> [!WARNING]
> Por defecto, `mypy` **NO** verificará **funciones de tipado dinámico**. Para que comience a verificar funciones, tiene que utilizarse el tipado **estático** con _anotaciones de tipo (**type hint**)_ de Python (básicamente, definir el tipo de dato de los parámetros y de la salida), según es estándar PEP 484.

### Tipado estático

A diferencia del tipado dinámico, éste tipado está **explícitamente definido** en el código. Permite visualizar de mejor manera el tipo de dato que se almacena en una variable o parámetro, y muestra el tipo de dato que **retornará una función**.

Para definir explícitamente el tipo de dato de una variable se hace de la siguiente manera:

```python
mi_variable: int = 10  # En este caso "mi_variable" es definida como un entero y tendrá el valor 10.
mi_otra_variable: str  # Para esta otra variable, se define como un tipo "String", pero no se almacenará un valor hasta el momento
```

> [!IMPORTANT]
> Cuando se utilice la declaración de tipo **sin agregar un valor**, intentar entrar a dicha variable sin asignarle un valor hará que se genere un error `NameError`.

Para definir explícitamente el tipo de entrada de parámetros y el tipo de salida de una función, se hace de la siguiente manera:

```python
def suma(a:int, b:int) -> int:  # Para esta función, los parámetros son definidos como enteros, y la salida también será un entero
    return a + b

def comparar_valores(a:int, b:float) -> str:    # Para esta función, a será un valor entero, b será un valor "float" o decimal
    if (a == b):
        return "¡Son iguales!"                  # Las salidas están definidas como "Strings"
    else:
        return "No son iguales"
```

Al definir los datos de una función de manera estática, `mypy` automáticamente **inferirá** los tipos de datos utilizados **dentro de la misma función**, incluyendo las variables **internas que estén tipadas dinámicamente**.

De esta manera, se mantienen con más orden y de manera más legible los tipos de datos utilizados en proyectos de Python.

Se pueden definir varios tipos de datos en una misma variable, parámetro o salida de función usando el símbolo de **unión `|`**. Por ejemplo:

```python
varios_tipos: int | str     # Esta anotación permite que la variable "varios_tipos" pueda contener valores enteros y "Strings"

def sumar(a: int | float, b: int | float) -> int | float:   # En este caso, tanto los parámetros como la salida pueden tener valores enteros o flotantes
    return a + b
```

Cualquiera de las 2 opciones es válida para usar en los proyectos de Python, pero si se quiere utilizar el tipado estático en un proyecto existente, hay que hacerlo de manera gradual, no es necesario que sea todo en un mismo cambio; además, para las nuevas funciones es bueno empezar con un tipado dinámico para realizar pruebas y comprobaciones antes de declarar los tipos estáticamente.

> [!IMPORTANT]
> Al usar `mypy`, el programa detectará el tipo de dato almacenado de manera automática y sabrá cómo se utiliza en el código cada vez que se haga un llamado a una variable, función o parámetro analizado (estos últimos 2 **deben estar tipados estáticamente**). Si no se utiliza correctamente el tipo de dato, `mypy` mostrará la **línea del error** con una **descripción del error**.

> [!TIP]
> `mypy` cuenta con la bandera `--disallow-untyped-defs` para **avisar si hay alguna función con tipado dinámico**.
> También cuenta con la bandera `--check-untyped-defs` para que haga las verificaciones de datos únicamente a las funciones con datos **dinámicos**.

---

## Modo Estricto y Configuración

El comando `mypy` cuenta con la bandera `--strict` que se utiliza para que el programa **sea más estricto a la hora de verificar tipos de datos**. En ocasiones llega a ser agresivo con el código debido a que cuenta con reglas bastante estrictas (por ejemplo, la bandera `--disallow-untyped-defs`).

La documentación oficial recomienda revisar [esta documentación](https://mypy.readthedocs.io/en/stable/existing_code.html#getting-to-strict) por si se quiere trabajar con el modo estricto, de manera que se puedan deshabilitar algunas reglas para que sea más flexible.

Para configurar `mypy`, la documentación oficial recomienda revisar la siguiente documentación adicional: [Línea de comandos de mypy](https://mypy.readthedocs.io/en/stable/command_line.html#command-line) y [Archivo de configuración de mypy](https://mypy.readthedocs.io/en/stable/config_file.html#config-file).

---

## Tipos de Datos Complejos

A partir de Python 3.9, se pueden declarar estructuras de datos con **tipos de datos en concreto**, permitiendo manejar el tipado de datos para datos más complejos (como con listas, tuplas, diccionarios, etc.). Por ejemplo:

```python
lista_de_enteros: list[int]     # En este caso, se define la variable "lista_de_enteros" como una lista que contendrá enteros UNICAMENTE
```

`mypy` **también** puede verificar estas declaraciones de tipos de datos para las listas, tuplas o cualquier iterable.

El principal problema de esta función es que, en ocasiones, puede hacer que el código se vuelva "rígido" con algunas estructuras de datos que puedan funcionar exactamente igual con una función. Dando un ejemplo de la documentación oficial:

```python
def saludar(nombres: list[str]) -> None:
    for nombre in nombres:
        print(f'¡Hola {nombre}!')

alumnos = ["Martín", "Alejandra", "Jonathan"]
valores = [28, 27, 30, 40] 

saludar(alumnos)    # Funcionará sin problemas y el verificador no mostrará error
saludar(valores)    # No funcionará debido a que la lista contiene enteros y mypy lo marcará como error
```

En este ejemplo, para la función `saludar()` **solamente** se admiten **listas** con valores **String**, mientras que la función **_podría_** funcionar con cualquier estructura iterable (tuplas, conjuntos, etc.). Para solucionarlo, se recomienda el uso de la librería `collections.abc.Iterable`, por ejemplo:

``` python
from collections.abc import Iterable    # También puede ser "from typing import Iterable", pero actualmente está deprecado

def saludar (nombres: Iterable[str]) -> None:
    for nombre in nombres:
        print(f"¡Hola {nombre}!")
```

Como lo menciona la documentación oficial, este es un aspecto **fundamental del estándar PEP 484**, en el que, al aplicar un tipo de dato a una variable (en este caso `Iterable`) hará que se permita el tipo de dato en específico **y sus sub tipos de datos** (En este caso, `Iterable` cuenta con los sub tipos de estructuras de datos `list`, `tuple`, `set`, entre otros iterables).

También funciona con **herencias de clases**, en el que un objeto _"Padre"_ le hereda a un objeto _"hijo"_ sus atributos, de manera que, si una variable es definida con el tipo de dato _"Padre"_, ésta permite que el tipo de dato _"hijo"_ pueda ser utilizada en esa variable. Incluso aplica para errores, por ejemplo, utilizar la recolección de errores tipo `Exception`, se pueden almacenar errores de tipo `RuntimeError`.

> [!NOTE]
> **Algunas notas importantes a destacar que se mencionan en la documentación oficial:**
> - Para revisar varios tipos de datos útiles, se utiliza la librería [**`typing`**](https://docs.python.org/3/library/typing.html#module-typing). Para tipos de datos iterables y de colecciones, lo mejor es utilizar la librería `collections.abc` debido a que es la fuente original de estos tipos de datos en Python, por lo que sus equivalentes en `typing` están deprecados desde Python 3.9.
> - La documentación de `mypy` cuenta con una [**_cheat sheet_**](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html#cheat-sheet-py3) para revisar apuntes la documentación de manera rápida.
> - Para más información detalla (que incluye cómo crear tipos de datos propios), la documentación cuenta con la página de un [**sistema de referencia para tipos de datos**](https://mypy.readthedocs.io/en/stable/index.html#overview-type-system-reference).

> [!TIP]
> Al hacer importaciones de librerías de tipos (como `typing`), lo mejor es usar la importación de la manera `from typing import <tipos>`, para que solo se importen los tipos de datos necesarios.

---

## Tipos de Datos de Librerías

`mypy` puede interpretar los tipos de datos importados por librerías. Para la librerías estándar de Python, `mypy` ya cuenta con los tipos de datos de éstas librerías para hacer la verificación de datos.

Para las librerías de terceros, depende de la librería. Algunas librerías cuentan con soporte para la verificación de tipos de datos; pero existen algunas con las que **no cuentan con soporte**.

Para las librerías que **no tienen soporte** de verificación de tipos de datos de manera predeterminadas, existen paquetes llamados _"stub packages"_ que permiten agregar los tipos de datos de la librería para que `mypy` pueda verificarlos. Son archivos `.pyi` que almacenan las **definiciones de tipos de datos** de la librería para que `mypy` pueda reconocer los tipos de datos.

Para instalar un paquete _stub_ de una librería, por lo general están nombras de la siguiente manera: `types-<distribución>`. Hay que tener en cuenta que, para reemplazar `<distribución>`, en ocasiones el nombre de la distribución **es diferente al nombre de la librería** que no tiene los tipos de datos (por ejemplo, para instalar verificación de datos para `yaml`, se instala el paquete `types-PyYAML`).

[Ésta página](https://mypy.readthedocs.io/en/stable/stubs.html#stub-files) cuenta con más información respecto a los paquetes _stub_.

---

## Referencias

1. [Mypy Page - Home](https://mypy-lang.org/)
2. [Mypy Docs - Home](https://mypy.readthedocs.io/en/stable/)
3. [Mypy Docs - Getting started](https://mypy.readthedocs.io/en/stable/getting_started.html#installing-and-running-mypy)

---

## Documentación Adicional

1. [Mypy Docs - Cheat Sheet](https://mypy.readthedocs.io/en/stable/cheat_sheet_py3.html#cheat-sheet-py3)
2. [Python Docs - Typing Module](https://docs.python.org/3/library/typing.html#module-typing)
3. [Mypy Docs - Overview Type System Reference](https://mypy.readthedocs.io/en/stable/index.html#overview-type-system-reference)
4. [Mypy Docs - Stub Files](https://mypy.readthedocs.io/en/stable/stubs.html#stub-files)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/Darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
