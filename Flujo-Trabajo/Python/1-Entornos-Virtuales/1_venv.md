# ENTORNO VIRTUAL VENV

Los entornos virtuales son directorios que funcionan con **diferentes versiones y librerías de Python** con respecto a la versión más reciente o actualizada. Permite separar entornos de ejecución para diferentes aplicaciones, permitiendo mantener la compatibilidad de manera aislada entre aplicaciones.

Por defecto, Python cuenta con la librería **venv** para crear entornos virtuales. Por defecto, cuando se crea un entorno virtual, se creará en base a la **versión de Python** con la que se ejecute (por ejemplo, si se crea usando Python 3.10, el entorno virtual se ejecutará con Python 3.10).

Permite crear entornos virtuales en **diferentes carpetas**, permitiendo crear un entorno virtual dentro de un mismo proyecto.

---

## Crear un Entorno Virtual con VENV

Para crear un entorno virtual, primero se debe buscar la carpeta donde se almacenará dicho entorno virtual.

Una vez seleccionada la carpeta, se ejecuta el comando `python -m venv <nombre-entorno>`. `<nombre-entorno>` se cambia por cualquier nombre que se quiera colocar al entorno a crear (el estándar actual es el nombre `.venv`, lo que permite a varios IDEs, como VSCode, utilizar directamente estos entornos virtuales de manera automática).

Esto creará una carpeta con una copia del intérprete de Python con el que se ejecutó el comando, además de las librerías estándar. Con esto, se tiene la base para comenzar a organizar el proyecto, importando librerías necesarias para el proyecto en específico y permitiendo gozar de los beneficios que traen los entornos virtuales.

> [!NOTE]
> Se utiliza la bandera `-m` para que Python ejecute un módulo como un script, lo que permite la ejecución de `pip`.

Para activar el entorno virtual creado, dependiendo del sistema operativo, se ejecutan los siguientes comandos:

**Windows:** `<nombre-entorno>\Scripts\activate`
**Unix o MacOS:** `source <nombre-entorno>/bin/activate`

Al activarlo, la terminal de comandos mostrará el nombre del entorno en el que se estará ejecutando el código.

Si se quiere desactivar, se utiliza el comando `deactivate` en la terminal.

---

## Gestión de Paquetes Usando `pip`

Al programar en Python, en muchas ocasiones se requerirá la instalación de una o varias librerías para mejorar la funcionalidad del programa que se esté desarrollando. Actualmente, el estándar de instalación de librerías es `pip`.

Es un programa que permite **instalar, actualizar o desinstalar** paquetes de Python a partir del _Índice de Paquetes de Python_, o **_pypi_**. Cuenta con un sitio web llamado [Python Package Index](https://pypi.org/).

En ocasiones, puede suceder que `pip` no esté instalado, por lo que es bueno asegurarse ejecutando el comando `python -m ensurepip --default-pip`

Cuenta con múltiples sub comandos, pero se mencionarán los más esenciales:

- Para instalar paquetes en su última versión: `python -m pip install <paquete>`
- Para instalar un paquete en una versión específica: `python -m pip install <paquete>==<versión>`
- Para actualizar paquetes previamente instalados: `python -m pip install --upgrade <paquete>`
- Para instalar un paquete para el usuario actual: `python -m pip install --user <paquete>`
- Para instalar un paquete con una versión diferente de Python en **Bash**: `python<versión> -m pip install <paquete>` (Por ejemplo, `python3.12 -m pip install pandas`)
- Para instalar un paquete con una versión diferente de Python en **Windows**: `py -<version> -m pip install <paquete>` (Por ejemplo, `py -3 -m pip install pandas`)
- Para **desinstalar** paquetes: `python -m pip uninstall <paquete>`
- Para listar los **requerimientos de un proyecto** (todos los paquetes que utiliza): `python -m pip freeze`
- Para **guardar** una lista de paquetes de una aplicación en un bloc de notas: `python -m pip freeze > requirements.txt`
- Para instalar una lista de paquetes de un proyecto de un archivo "requirements.txt": `python -m pip install -r requirements.txt`

> [!NOTE]
> - Cuando un paquete **ya está instalado**, `pip` **no vuelve a instalarlo** (prácticamente no hace nada, para instalar una versión diferente se debe desinstalar el paquete; pero si se quiere la última versión, se usa la bandera `--upgrade`).
> - Cuando se activa un entorno virtual, **se puede omitir el comando `python -m`** de los comandos de `pip`; de manera que puedan utilizarse de la siguiente manera: `pip <comando>`, por ejemplo, `pip install pandas`.

---

## Referencias

1. [Python Documentation - Entornos virtuales y paquetes](https://docs.python.org/es/3/tutorial/venv.html)
2. [Python Documentation - Installing Python modules](https://docs.python.org/es/3/installing/index.html#installing-index)
3. [Python Documentation - venv](https://docs.python.org/es/3/library/venv.html)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
