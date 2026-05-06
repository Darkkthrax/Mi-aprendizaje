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

En caso de que las ramas `main` y `develop` ya existan, Git Flow simplemente las adoptará y seguirá trabajando los cambios desde las ramas existentes.

### Ramas de Git Flow

Git Flow maneja 4 ramas principales para organizar y ordenar los cambios en un proyecto, los cuales son: `feature`, `hotfix`, `bugfix` y `release`. Cada uno funciona como una **categoría de cambios**.

Al usar el comando de inicio, Git Flow creará una rama con la siguiente estructura: `<categoría-rama>/<nombre-cambio>`; con el ejemplo, quedaría de la siguiente manera: `feature/products/new-database`. Éste será el nombre de la rama que se creará en Git de manera local. Además de crear la rama automáticamente, también cambiará la posición del puntero "HEAD" a la rama recién creada.

#### Rama `feature`

Se utiliza para almacenar **nuevas funcionalidades**. Agrega nuevas funcionalidades al desarrollo, pueden ser nuevos archivos, nuevas funciones del código, documentación, entre otros.

Para comenzar una rama de `feature`, se utiliza el comando `git flow feature start <nombre-cambio>`.

Si se quiere revisar todas las ramas `feature` existentes, se ejecuta `git flow feature`.

Cuando se termina de trabajar una nueva función, se utiliza el comando `git flow feature finish <nombre-cambio>` para incorporar los cambios a la rama `develop` (si se maneja en remoto, permitirá crear un PR  a la rama `develop` en GitHub).

#### Rama `hotfix`

Se utiliza para las **correcciones urgentes**. Almacena los cambios de alta prioridad (y que son de último momento) para corregir errores críticos y que deben ser corregidos rápidamente. Es una rama que se comunica directamente con las ramas `main` y `develop` para solucionar y subir directamente los errores que necesiten ser corregidos de manera oportuna. Cada que se aplica un cambio en esta rama, la etiqueta de versión **debe ser actualizada**. 

Para iniciar a corregir código con una rama `hotfix`, se utiliza el comando `git flow hotfix start <version>`, donde `<version>` será la **nueva versión** para la etiqueta de versionamiento.

Cuando se termina una corrección de `hotfix`, se utiliza el comando `git flow hotfix finish <version>`. Automáticamente aplica los cambios en la rama `main` y `develop`, crea la nueva etiqueta con la nueva versión y también elimina la rama localmente.

#### Rama `bugfix`

Se utiliza para las **correcciones menores**. Esta rama almacena correcciones menores del proyecto (parches) de cualquier tipo. Se comunica con las ramas `develop` y `release`. A diferencia de `hotfix`, esta rama es utilizada para correcciones **planeadas**, bugs que no son críticos o que son menores, y que no rompen la aplicación en caso de suceder. 

Para iniciar a crear cambios con una rama `bugfix`, se utiliza el comando `git flow bugfix start <nombre-cambio>`

Para finalizar la rama y fusionar cambios, se utiliza `git flow bugfix finish <nombre-cambio>`. 

#### Rama `release`

Se utiliza para almacenar los cambios **previos a una publicación** de código sobre la rama `main`. Es una bifurcación de la rama `develop`, usada para organizar los cambios de una **nueva versión de publicación**.

Para iniciar una nueva rama le lanzamiento, se utiliza el comando `git flow release start <version>`, donde `<version>` es el **número de versión del código**, por ejemplo, `0.1.0`, `1.0.0` o `0.0.1`.

Una vez que se quiera terminar de usar la rama y se realice la publicación, se utilizará el comando `git flow release finish '<version>'`. Al ejecutarlo, actualizará los cambios en las ramas `main` y `develop` para mantener las actualizaciones consistentes en ambas ramas.

> [!NOTE]
> Cuando se crea alguna de las ramas de Git Flow, es importante que **no** tenga separaciones como organización. Por ejemplo, `tema/sub-tema/archivo`, este nombre podría hacer que Git Flow **no detecte la rama**, por lo que no podrían ejecutarse los comandos de finalización.
> 
> Este flujo de trabajo sirve tanto de manera **local** como de manera **remota**. Por lo general, si se trabaja solo, es mejor solo mantener actualizado el repositorio remoto por medio de `main` y `develop`; pero si se trabaja en equipo, lo mejor es **actualizar y subir todas las ramas** en las que se trabajen a la rama remota para mantener **trazabilidad, gestión de código y mejor orden**.

> [!TIP]
> Para cambiar entre las distintas ramas con las que cuenta Git Flow, simplemente se utiliza el comando `git checkout <nombre-rama>`.
> 
> Para agregar ramas al repositorio remotos, se utiliza el siguiente comando: `git flow <tipo-rama> publish <nombre-cambio>`, por ejemplo, `git flow feature publish new-browser`. De igual manera, se puede agregar la bandera `-p` para hacer un _push_ a la rama remota en GitHub cuando se finaliza una rama con `finish`, de la siguiente manera: `git flow <tipo-rama> finish -p <nombre-cambio>`.

---

## Referencias

1. [Atlassian - Flujo de trabajo de Gitflow](https://www.atlassian.com/es/git/tutorials/comparing-workflows/gitflow-workflow).
2. [ejpmac.net - About my Git workflow](https://ejpcmac.net/blog/about-my-git-workflow/)

---

## Documentación Adicional

1. [Atlassian - Desarrollo basado en troncos](https://www.atlassian.com/es/continuous-delivery/continuous-integration/trunk-based-development)
2. [Atlassian - Flujo de trabajo de ramas de función en Git](https://www.atlassian.com/es/git/tutorials/comparing-workflows/feature-branch-workflow)
3. [Atlassian - Flujo de trabajo de bifurcación](https://www.atlassian.com/es/git/tutorials/comparing-workflows/forking-workflow)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.