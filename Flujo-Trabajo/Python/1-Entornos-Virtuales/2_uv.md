# ENTORNO VIRTUAL CON UV

Actualmente, el gestor de paquetes y de entornos virtuales más efectivo y eficiente que existe para Python es **_uv_**. Está programado en Rust y es de código abierto ([repositorio en GitHub](https://github.com/astral-sh/uv)). Soporta Linux, MacOs y Windows y puede ser instalado mediante `curl` o `pip`.

`uv` cuenta con muchas funcionalidades que permiten optimizar procesos dentro de proyectos de Python. Para esta documentación, se enfocará en la **creación de entornos virtuales** y la **instalación de paquetes**.

---

## Instalación de UV

> [!NOTE]
> Para esta documentación, se explicará cómo instalar UV usando `curl` y `PowerShell` debido a que **permite utilizar el comando `uv self update`** para actualizar cómodamente el programa.

- **Instalación en Windows (con PowerShell):** `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
- **Instalación en Linux o MacOS:** `curl -LsSf https://astral.sh/uv/install.sh | sh`

Una vez instalado, se podrá utilizar el comando **`uv`** en la terminal o consola para manejar el programa (sin necesidad de usar el comando "python" antes de cada comando).

De igual manera, se puede instalar usando `pip`, pero **no cuenta con el comando de actualización automática**: `pip install uv` o `python -m pip install uv`.

---

## Creación de entornos virtuales

> [!NOTE]
> - Como pequeño recordatorio, los entornos virtuales separan entornos de ejecución y librerías para diferentes aplicaciones.
> - A diferencia de `pip`, para usar `uv` es necesario **usar un entorno virtual por defecto**.

Para crear un entorno virtual, el comando básico es: `uv venv`. Lo que hace, es crear una carpeta con el nombre `.venv` que es donde se almacenarán el intérprete y las librerías de dicho entorno virtual.

Para crear un entorno virtual con nombre o ruta diferente, se utiliza: `uv venv <nombre-o-ruta>`, donde `<nombre-o-ruta>` puede ser el nombre personalizado del entorno o la ruta específica en la que se creará (o ambas). Por ejemplo, `uv venv \entorno\mi-entorno` (o `uv venv /entorno/mi-entorno`, para terminales de MacOS o Linux en Bash)

Para instalar una versión específica de Python al crear el entorno virtual, se utiliza el comando `uv venv --python <versión>`.

### Activación de entornos virtuales

Una vez que se instala el entorno virtual, se puede activar usando `uv`. Para hacerlo, depende del sistema operativo y la terminal que se utilice:

**Para Windows:**

- **CMD:** `\<nombre-o-ruta>\Scripts\activate.bat`
- **PowerShell:** `\<nombre-o-ruta>\Scripts\Activate.ps1`
- **Git Bash:**  `source ./<nombre-o-ruta>/Scripts/activate`

**Para Linux o MacOs**

- **Bash:** `source <nombre-o-ruta>/bin/activate`

Cuando se activa un entorno virtual, en la consola de la terminal aparecerá el **nombre del entorno (o del proyecto)** sobre la línea de comandos.

> [!TIP]
> Cuando se crea un entorno virtual, también mostrará la ruta que debe utilizarse para activarlo.

### Desactivación de entornos virtuales

Para desactivar un entorno virtual, basta con escribir y ejecutar el comando `deactivate` (sin necesidad de agregar `uv` o cualquier otro comando antes de este).

---

## Gestión de proyectos

Con `uv` se pueden gestionar las dependencias y configuración de los proyectos de Python mediante archivos `pyproject.toml`.
Estos archivos van en la raíz del proyecto.

Para iniciar un proyecto, se usa el comando `uv init <nombre-proyecto>`.

Al ejecutarlo, `uv` iniciará el proyecto completamente:

- Crea archivos para iniciar `git` en el proyecto, así como inicia un archivo `.gitignore`.
- Agrega un archivo `.python-version` para almacenar la versión de python.
- Crea el archivo `pyproject.toml` para la configuración del proyecto y sus dependencias.
- Crea el `README.md` del proyecto.
- Crea el archivo `main.py` con un "hola mundo!"

> [!NOTE]
> En caso de ya tener un proyecto abierto, pero sin haberlo iniciado previamente (es decir, que **no tenga** el archivo `pyproject.toml`), se utiliza el comando `uv init`.
> Al ejecutarlo, no se volverá a iniciar git ni se crearán los archivos previamente existentes.

Además de estos archivos, si se utiliza algún comando de proyecto (`uv run`, `uv lock`, `uv sync`, etc.), `uv` creará un entorno virtual y un archivo `uv.lock`.

### `pyproject.toml` y `uv.lock`

`pyproject.toml` es el archivo que guarda la configuración de un proyecto así como sus dependencias (librerías).
Principalmente son meta datos. Ejemplo tomado de la documentación oficial de uv:

```toml
[project]
name = "hello-world"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
authors = [
  { name = "ferris", email = "ferris@example.org" }
]
requires-python = ">=3.14"
dependencies = []

[project.scripts]
hello-world = "hello_world:main"

[build-system]
requires = ["uv_build>=0.14.0,<0.15"]
build-backend = "uv_build"
```

> [!TIP]
> Para conocer de mejor manera cómo escribir y configurar `pyproject.toml`, se recomienda visitar [esta página](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).

Por otro lado, `uv.lock` guarda las versiones exactas de las dependencias utilizadas en el entorno virtual del proyecto.
Es un TOML legible para humanos, pero **no debe modificarse manualmente**, lo administra uv automáticamente.

#### Gestión de dependencias dentro de proyectos

Al utilizar proyectos de `uv`, se puede utilizar el comando `uv add <dependencia>` para agregar e instalar las dependencias y librerías.
Este comando permite gestionar automáticamente las dependencias en el proyecto y en `pyproject.toml`.

Adicionalmente `uv add --dev <dependencia>` hace que una dependencia se marque como **herramienta de desarrollo** (linters, formatters, etc).
De esta manera, no se incluirán al publicar el paquete de librerías.

También se pueden marcar dependencias **opcionales** con la bandera `uv add --optional <dependencia>`.
Estas dependencias son dependencias extras, que no son necesarias completamente para el funcionamiento de la aplicación.
Se instalan únicamente si el usuario explícitamente lo quiere instalar.

Para **instalar** las depedencias guardadas en un archivo `requirements.txt` se usa el siguiente comando:

`uv add -r requirements.txt`.

> [!TIP]
> Sirve para importar dependencias instaladas con `pip` a un proyecto administrado por `uv`.

Para **instalar** una dependencia a partir de un **repositorio de GitHub**, se puede agregar el link de instalación de la siguiente manera:

`uv add "<dependencia> git+<https | ssh>:<link-github>"`

Por ejemplo (tomado de la documentación oficial):

`uv add "httpx @ git+https://github.com/encode/httpx"`

Para **eliminar** una dependencia del proyecto, se utiliza el siguiente comando:

`uv remove <dependencia>`

De esta manera, se elimina la dependencia del entorno virtual y también de `pyproject.toml`.

---

## Gestión de paquetes con `pip`

> [!IMPORTANT]
> Al usar `pip`, `uv` **NO** actualizará el archivo `pyproject.toml`.

Para gestionar paquetes en `uv` también se utiliza **`pip`**, solo que se utiliza como un **sub comando** del comando `uv`.

### Comandos de instalación de paquetes

- `uv pip install <paquete>` instala 1 solo paquete.
- `uv pip install <paquete-1> <paquete-2> ...` instala 2 o varios paquetes (se colocan los nombres uno seguido del otro con un espacio de separación).
- `uv pip install <paquete>[<dependencia>]` permite instalar paquetes con dependencias opcionales.
- `uv pip install <paquete>>=<versión>` instala una versión igual o superior a la deseada de un paquete, por ejemplo, `uv pip install pandas>=1.0`.
- `uv pip install <paquete>==<versión>` instala la versión deseada de un paquete, por ejemplo, `uv pip install pandas==1.0`.
- `uv pip install "git+<URL-proyecto>"` instala un paquete desde GitHub.
- `uv pip freeze` muestra la lista de librerías utilizadas en un proyecto (sin guardarlas en un archivo).
- `uv pip freeze > requirements.txt` guarda en una lista todos los paquetes y librerías que son utilizadas en un proyecto.
- `uv pip install -r requirements.txt` instala todos los paquetes necesarios en un proyecto desde un archivo "requirements.txt".

### Comandos de desinstalación

- `uv pip uninstall <paquete>` desinstala 1 paquete en específico.
- `uv pip uninstall <paquete-1> <paquete-2> ...` desinstala todos los paquetes colocados (cada uno separado por un espacio entre sí).

---

## Referencias

1. [GitHub - Repositorio de "UV"](https://github.com/astral-sh/uv)
2. [UV Docs - Using Python environments](https://docs.astral.sh/uv/pip/environments/)
3. [UV Docs - Managing Packages](https://docs.astral.sh/uv/pip/packages/)
4. [UV Docs - Working on projects](https://docs.astral.sh/uv/guides/projects/)
5. [Python Packaging - Writing your `pyproject.toml`](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
6. [UV Docs - Managing dependencies](https://docs.astral.sh/uv/concepts/projects/dependencies/)
7. [UV Docs - Migrating from pip to a uv project](https://docs.astral.sh/uv/guides/migration/pip-to-project/)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
