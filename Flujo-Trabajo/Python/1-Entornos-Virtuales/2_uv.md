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

Una vez iniciado el proyecto, se puede ejecutar por primera vez mediante el comando `uv run`

---

## Gestión de paquetes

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
4. [UV Docs - Working on projects](https://docs.astral.sh/uv/guides/projects/#creating-a-new-project)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
