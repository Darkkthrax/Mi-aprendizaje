# GIT FLOW (FLUJO DE TRABAJO DE GIT)

Comúnmente en los equipos de trabajo se manejan los **flujos de trabajo** para mantener organizada la información y los cambios que se realizan en los proyectos al utilizar Git, aprovechando las ramas.

En este documento, se explicará el flujo de trabajo **_Git Flow_**, el cuál es el estándar general al utilizar Git.

Otros flujos de trabajo populares son **trunk base (Flujo de trabajo en troncos)**, **feature branch base (Flujo de trabajo con ramas de funciones)** y **fork base (Flujo de trabajo con bifurcaciones)**.

---

## ¿Qué es Git Flow?

Es un flujo de trabajo en el que se utilizan **ramas de larga duración** para almacenar varios commits. Dichas ramas se fusionan a la rama principal **únicamente cuando la funcionalidad está lista**.

Sirve para proyectos con ciclos de entregas programadas, es fácil de utilizar y permite mantener un orden de las modificaciones que se realizan en un proyecto.

---

## ¿Cómo funciona?

Para empezar a practicar _Git Flow_, se utilizan 2 ramas: `main`, para las actualizaciones verificadas y seguras para subir al proyecto, se recomienda etiquetar cada uno de los cambios que se suban a esta rama usando un **`tag`**; y `develop`, para desarrollar e integrar actualizaciones y probar nuevas funcionalidades.

La rama `develop` contendrá **todo** el historial del repositorio, mientras que la rama `main` contendrá el código **estable** del proyecto.

De esta manera, cada colaborador que trabaje en el proyecto **debe clonar ambas ramas** para mantener el trabajo organizado.

### Instalar extensión de Git Flow para Git

Git cuenta con la **extensión instalable** para facilitar todo el proceso de preparación para usar el flujo de trabajo. Para instalarla, basta con ejecutar los siguientes comandos en la terminal de cada sistema operativo:

**Windows (usando Git Bash):**

1. Abrir Git Bash **como administrador**.
2. Se ejecutan los siguientes comandos en orden:
   1. `cd ~`
   2. `curl -L -O https://raw.githubusercontent.com/petervanderdoes/gitflow-avh/develop/contrib/gitflow-installer.sh`
   3. `bash gitflow-installer.sh install stable`
3. Por último, se verifica utilizando el comando: `git flow version`

**Linux (Debian/Ubuntu):**

```bash
apt-get install git-flow
```

**MacOS:**
1
```bash
brew install git-flow-avh
```

Al instalarlo, permite utilizar el comando `git flow init` para iniciar un proyecto local de Git usando el flujo de trabajo de _Git Flow_, por lo que preguntará si la rama de desarrollo se llamará `develop` o si se desea cambiar el nombre por otro; de igual manera, ayuda a la creación y el manejo de las ramas de funciones (`features`), lanzamientos (`release`), arreglos urgentes (`hotfix`), arreglos de bugs (`bugfix`), e incluso el manejo de etiquetas (`tags`).

> [!NOTE]
> Para una mejor explicación de cómo instalarlo en Linux y MacOs, sigue el siguiente [enlace](https://github.com/nvie/gitflow/wiki/Installation).

---

## Uso de Git Flow en un Proyecto

Al utilizar Git Flow, todos los cambios se realizarán en ramas que **representen el tipo de cambio** que se hará con el código. Por ejemplo, una funcionalidad se agregará a una rama que empiece con `feature/` en su nombre (por ejemplo, `feature/new-search-engine`). De igual manera, al usar Git Flow, es recomendable instalar la extensión para utilizar comandos especiales que servirán para simplificar comandos de Git en el proyecto.

### Configuración inicial

Para iniciar un proyecto usando Git Flow, se utiliza el comando `git flow init`, que ayudará a configurar las ramas y las etiquetas que se utilizarán en el flujo de trabajo del proyecto. Luego de configurar el proyecto, Git Flow creará las ramas `main` y `develop`, y automáticamente cambiará la posición del puntero "HEAD" a la rama `develop` para almacenar los cambios directamente en esta rama.

### Ramas de Git Flow

Git Flow maneja 4 ramas principales para organizar y ordenar los cambios en un proyecto, los cuales son: `feature`, `hotfix`, `bugfix` y `release`. Cada uno funciona como una **categoría de cambios**.

Para iniciar cualquier rama, se usa el comando `git flow <categoría-rama> start <nombre-cambio>`, donde `<categoría-rama>` es uno de los tipos de rama, y `<nombre-cambio>` es el nombre del cambio que se aplicará. Por ejemplo, `git flow feature start products/new-database`.

Al usar el comando de inicio, Git Flow creará una rama con la siguiente estructura: `<categoría-rama>/<nombre-cambio>`; con el ejemplo, quedaría de la siguiente manera: `feature/products/new-database`. Éste será el nombre de la rama que se creará en Git de manera local. Además de crear la rama automáticamente, también cambiará la posición del puntero "HEAD" a la rama recién creada.

#### Rama `feature`

Se utiliza para almacenar **nuevas funcionalidades**. Agrega nuevas funcionalidades al desarrollo, pueden ser nuevos archivos, nuevas funciones del código, documentación, entre otros. Cuando se termina de trabajar una nueva función, se utiliza el comando `git flow feature finish <nombre-cambio>` para abrir un PR a la rama `develop`.

#### Rama `hotfix`

Se utiliza para almacenar **cambios urgentes**. Almacena los cambios de alta prioridad (y que son de último momento) para corregir errores críticos y que deben ser corregidos rápidamente. Es una rama que se comunica directamente con la rama `main` para solucionar y subir directamente los errores que necesiten ser corregidos rápidamente. 

---

## Referencias

1. [Atlassian - Flujo de trabajo de Gitflow](https://www.atlassian.com/es/git/tutorials/comparing-workflows/gitflow-workflow).

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.