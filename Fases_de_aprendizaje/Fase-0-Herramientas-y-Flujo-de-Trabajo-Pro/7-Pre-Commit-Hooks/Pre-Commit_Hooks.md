# PRE-COMMIT HOOKS

Los _hooks_ ("ganchos") de la herramienta _pre-commit_ son _Scripts_ que se ejecutan a la hora de realizar un commit en un repositorio de Git. Es uno de los **_Git Hooks_** más importantes para la revisión de código previa a realizar confirmaciones (_commits_).

---

## ¿Qué es un *Git Hook*?

Un _Git Hook_, de manera resumida, es un _Script_ (o secuencia) de comandos que se ejecutan cuando se realiza una acción en un repositorio Git. En el caso de _pre-commit_, se ejecuta cada vez que se realiza un `git commit`. Son fáciles de utilizar y configurar, y son instalados tanto de manera local como remota.

Los _Git Hooks_ se almacenan en la carpeta `.git/hooks` y, por defecto, Git se instala con algunos _hooks_ de ejemplo.

De manera práctica, para _"instalar"_ cualquier hook que está formateada como ejemplo (con la extensión `.sample`), simplemente se **elimina** la extensión y se podrá ejecutar.

También se pueden crear _hooks_ personalizados, pero no se ahondará en ese tema en esta documentación.

Es importante destacar que, al usar _hooks_ locales, **no se subirán** al repositorio del proyecto, por lo que se recomienda crear un directorio que guarde los _hooks_ utilizados para que cada miembro del equipo pueda instalarlos de manera local.

---

## Sobre el Framework *"pre-commit"*

Aunque su nombre es prácticamente igual que el de un Git Hook (y puede generar confusiones), este _framework_ está creado específicamente para definir las **reglas** que se evaluarán cada vez que se realice un _commmit_ de Git, dependiendo de cómo está estructurado un proyecto, de manera que se sigan las mejores prácticas. Es decir, configura los **hooks** necesarios para un proyecto que se ejecutarán en Git Hook: **_pre-commit_**

Está diseñado para **múltiples lenguajes**, no necesita acceso a la _raíz_ (root) y maneja automáticamente instalaciones de dependencias requeridas para su funcionamiento.

### Instalación

Se debe instalar el paquete **administrador de pre-commit**. Para hacerlo, se puede utilizar el comando `pip`: `pip install pre-commit` (Se agrega como _"pre-commit"_ en la lista de requisitos de un proyecto).
Para validar que se ha instalado correctamente, se puede ejecutar el comando `pre-commit --version`.

### Configuración

Luego de corroborar la instalación, se debe crear un archivo llamado `.pre-commit-config.yaml` en la raíz del proyecto. Para ver un ejemplo, se puede ejecutar en la terminal el comando `pre-commit sample-config`.

```bash
repos:
-   repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v3.2.0
    hooks:
    -   id: trailing-whitespace
    -   id: end-of-file-fixer
    -   id: check-yaml
    -   id: check-added-large-files
```

> [!NOTE]
> En este ejemplo, utiliza el repositorio "pre-commit-hooks" en su versión 3.2.0 y los hooks seleccionados están listados con sus "id".
> Para revisar los hooks disponibles en un repositorio, normalmente se encuentran listados en la **documentación del repositorio**.

Existen múltiples opciones para configurarse dentro de este archivo, la página oficial cuenta con un listado de éstas: [Lista de opciones configurables](https://pre-commit.com/#plugins).

Además de la lista de configuración, la página oficial de pre-commit cuenta con un listado de **repositorios** que pueden ser agregados a dicho archivo de configuración, dependiendo del lenguaje o el propósito del proyecto a evaluar. [Lista de repositorios útiles](https://pre-commit.com/hooks.html).

### Instalación de script para Git Hook

Una vez configurado el archivo con todos los hooks que se deseen utilizar, se debe instalar utilizando el comando `pre-commit install`.
Una vez instalado, los hooks ahora se ejecutarán automáticamente cada vez que se utilice el comando `git commit`.

### (Opcional) Ejecutar en todos los archivos

Aunque no es obligatorio, la página oficial **recomienda** ejecutar pre-commit para todos los archivos cada vez que se instale **un nuevo hook**. Para hacerlo, se ejecuta el comando `pre-commit run --all-files`.

---

## Referencias

1. [Atlassian - Git hooks](https://www.atlassian.com/git/tutorials/git-hooks)
2. [GitHub - Repositorio de "pre-commit-hooks"](https://github.com/pre-commit/pre-commit-hooks)
3. [Pre-commit - Home](https://pre-commit.com/)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/Darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
