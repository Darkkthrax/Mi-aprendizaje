# RUFF PARA CALIDAD DE CÓDIGO

Es un _linter_ (programa de análisis de código) y de formateo para Python, creado por Astral, la misma empresa que creó `uv` y está desarrollado en Rust. Cuenta con más de 900 reglas de análisis de código (muchas inspiradas en _Flake8_ e _isort_), por defecto, el _linter_ no utiliza las reglas para estilizar código (como _Black_), pero cuenta con un _formatter_ para formatear visualmente.

Tiene compatibilidad con editores como VSCode y puede instalarse a través de `pip`.

Reemplaza a varios programas _linter_ y formateadores (_formatters_) de código como: _Flake8_, _isort_, _Black_, _pydocstyle_, _pyupgrade_, _autoflake_, entre muchos otros.

---

## Sobre *Linters* y *Formatters*

Para comprender cómo funciona _Ruff_, hay que comprender qué son los **_Linters_** y los **_Formatters_** y por qué son necesarios a la hora de escribir código.

### Linters

Un _Linter_ es un programa que **analiza el código fuente** para buscar errores o inconsistencias dentro del código, evitando errores a la hora de ejecutar una aplicación, código o proyecto. Además, están diseñados para optimizar el código, haciéndolo más legible, seguro y de calidad.

Por lo general, los _linters_ se basan en **reglas y estándares** para mejorar el código (por ejemplo, una regla es evitar **cualquier tipo de errores**, como Syntax Error; un estándar podría ser mantener el código **limpio**, de manera que deba eliminarse código ineficiente o que no se utiliza). Existen _linters_ de varias índoles, pero generalmente tratan de abarcar "un poco de todo", por lo que tendrán reglas de sintaxis, seguridad, legibilidad, calidad de software, optimización, entre otras reglas y estándares que se deben tener en cuenta para el buen diseño, creación y manejo de código.

### Formatters

Un _formatter_ es un programa que **organiza el código fuente**, mejorando la legibilidad y el orden del código. A diferencia de los _linter_, se encargan de organizar la **presentación del código**, comprobando indentaciones, espaciado, entre otros; además de que **no evalúa la lógica ni la calidad del código**, es solamente la presentación y estructura visual del código.

También utiliza **reglas y estándares** para organizar el código de la mejor manera.

Ambos son ampliamente utilizados en proyectos tanto individuales como en equipo. Es recomendable usarlos debido a su facilidad de uso, la optimización del código que genera y las grandes ventajas que traen a la hora de ser usadas en el código.

---

## Instalación

Para instalar `ruff`, se puede hacer con los siguientes comandos:

- `python -m pip install ruff`
- `pip install ruff` (Para instalar directamente usando `pip`)
- `uv pip install ruff` (Para entornos virtuales de `uv`)


Se descarga e instala automáticamente después de ejecutar cualquiera de estos comando.

> [!NOTE]
> Si se instala en un entorno virtual, **solo funcionará en dicho entorno virtual**. Además, para usarlo **deberá activarse el entorno virtual** (a menos que se instale de manera global).

---

## Configuración

`ruff` cuenta con la posibilidad de configurarse usando un documento `pyproject.toml` o `ruff.toml`. Son archivos que almacenan configuraciones de los proyectos (incluyendo entornos virtuales como `uv` y herramientas como `ruff`). Actualmente no se ahondará sobre el tema, pero en un futuro se ampliará. En [este enlace](https://toml.io/en/) se encuentra la página oficial de este tipo de archivos, así como su documentación.

---

## Uso de Ruff

Una vez instalado, se activará el comando `ruff` dentro del entorno virtual. Se utilizarán 2 sub comandos diferentes para usar el _linter_ y el _formatter_:

### Analizar código

`ruff` cuenta con el subcomando principal `ruff check`, que analizará todos los archivos de Python en el directorio actual (y sus subdirectorios) para comprobar errores y la estructura del código de cada archivo.

Para analizar un código en específico con `ruff`, se utiliza el sub comando `check`, seguido con el archivo (o ruta del archivo o directorio) que se verificará. Por ejemplo: `ruff check calculadora.py` o `ruff check ./proyecto/calculadora.py`

El subcomando `check` cuenta con diferentes banderas. Los más importantes son:

- `ruff check --fix` arreglará cualquier error encontrado y que pueda ser solucionado.
- `ruff check --watch` activa el modo de verificación en tiempo real en la terminal. Se ejecuta cada vez que se añade, elimina o guarda un archivo de Python. (se usa `Ctrl + C` para salir de este modo).

> [!NOTE]
> - Para ver la lista completa de banderas, se utiliza el comando `ruff check --help`.
> - Si se cuenta con un archivo `.gitignore`, `ruff` también ignorará los archivos listados en este archivo.
> - Se pueden combinar banderas. Por ejemplo `ruff check --watch --fix` abrirá el modo de verificación a tiempo real y solucionará los errores que se presenten en tiempo real.

### Formateo de código

Para esta funcionalidad, se utiliza el comando `ruff format`. Al ejecutarlo, formateará los archivos de Python dentro del directorio en el que se ejecuta, mejorando la estructura y el orden dentro de los proyectos. Reemplaza a _Black_.

Para formatear los archivos en un directorio o archivo en específico, se utiliza el comando con la **ruta** deseada. Por ejemplo: `ruff format ./funciones/calculadora.py` o `ruff format ./interfaces/`

Para ver las banderas del subcomando, se utiliza el comando `ruff format --help`.

---

## Referencias

1. [GitHub - Repositorio de "Ruff"](https://github.com/astral-sh/ruff)
2. [Ruff Docs - Tutorial](https://docs.astral.sh/ruff/tutorial/#getting-started)
3. [Ruff Docs - The Ruff Linter](https://docs.astral.sh/ruff/linter/)

---

## Documentación Adicional

1. [TOML (Tom's Obvious Minimal Language)](https://toml.io/en/)
2. [Ruff Docs - Configuring Ruff](https://docs.astral.sh/ruff/configuration/)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/Darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
