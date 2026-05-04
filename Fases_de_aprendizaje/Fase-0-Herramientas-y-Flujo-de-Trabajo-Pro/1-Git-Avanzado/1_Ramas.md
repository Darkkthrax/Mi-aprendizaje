# RAMAS DE GIT (BRANCHES)

Las ramas de Git son **punteros** para modificar secciones de código (o un proyecto entero) sin interferir directamente en la rama **principal (main)**. A comparación con otros sistemas de versionamiento, Git fomenta el uso de las ramas en los proyectos, por lo que es **muy importante** comprender cómo funciona para utilizar Git.

Git almacena los cambios (_commits_) en forma de _snapshots_ que almacenan cada uno de los cambios realizados a los archivos (junto con la información del usuario y el mensaje). Estos cambios son **secuenciales** en la rama principal (main), de manera que, cada vez que se realiza un _commit_, Git enlazará el último commit con el nuevo y así sucesivamente.

Cuando creamos una **rama (Branch)**, se creará **otro puntero al último _commit_** realizado que empezará a guardar los commits realizados por este puntero (mientras la rama principal `main` quedará apuntando al último commit realizado, previo a la creación de dicha rama).

## Creación de Ramas (Branches)

Para crear una nueva rama, se utiliza el siguiente comando:

```bash
git branch {nombre_nueva_rama}
```

Lo que hará es crear un **nuevo puntero** que tenga como nombre lo que coloquemos en `{nombre_nueva_rama}`. Dicho puntero estará posicionado en el **último commit** realizado. Por defecto, al crear una nueva Branch, el puntero de los cambios (llamado `HEAD`) se **mantendrá en el puntero de la rama principal (`main`)**.

> [!NOTE]
> Se puede ver en qué posición está el puntero de cambios _HEAD_, se puede utilizar el comando `git log --decorate`

## Cambio de Posición entre Branches

Para cambiar de posición entre las Branches, se utiliza el siguiente comando:

```bash
git checkout {nombre_nueva_rama}
```

De esta manera, el puntero `HEAD` estará posicionado en la nueva rama.

Cuando se realiza un nuevo commit, la nueva branch creará y apuntará los nuevos cambios, pero la rama principal (main) se **mantendrá en el último commit** que existía antes de realizar el cambio de ramas.

> [!NOTE]
> Si se vuelve a cambiar a la rama principal y se utiliza el comando `git log`, Git no mostrará la nueva branch en los registros. Para ver los registros de **la nueva rama**, se utiliza el código `git log {nombre_nueva_rama}`; si se quieren ver **todos** los registros de **todas las ramas**, se utiliza el comando `git log --all`.

Ahora, si volvemos a la rama principal y hacemos un commit, se creará una **divergencia** de ramas, por lo que la rama principal puede continuar teniendo cambios, mientras que la rama nueva se quedará en el último estado de cambios realizados (como si se "congelara el tiempo" hasta que se vuelva a utilizar). Gracias a esto, Git cambiará los archivos del espacio de trabajo cada que se cambie entre ramas, de manera que, la nueva rama puede quedarse atrás respecto a los cambios realizados en la rama principal o viceversa.

Cuando se realiza una divergencia, la nueva rama permite crear nuevo código sin necesidad de afectar la rama principal, lo que permite probar funcionalidades y hacer pruebas antes de hacer un commit que pueda dañar el código. Cuando se termina esta etapa de prueba y funcionalidad, se pueden hacer **fusiones (o _merge_)** para implementar los nuevos cambios a la rama principal.

> [!NOTE]
> Para revisar todos los cambios realizados entre ramas y ver la divergencia, podemos utilizar el siguiente código: `git log --online --decorate --graph --all`.

Gracias a la facilidad de crear y destruir ramas de Git (debido a que es un puntero de cambios (_commits_)), hace que sea más práctico que otros sistemas de versionamiento.

> [!TIP]
>
> - Para **crear** y **cambiar** a la nueva rama en un solo comando, podemos usar el comando `git branch -b {nombre_nueva_rama}`.
> - A partir de Git 2.23, se puede utilizar el comando `git switch` para cambiar entre ramas.
>   - Para **cambiar** a una rama existente, se utiliza `git switch {nombre_nueva_rama}`.
>   - Para **crear** y **cambiar** a una nueva rama `git switch -c {nombre_nueva_rama}` o `--create` en lugar de `-c`.
>   - Para **volver** a la última rama en la que estaba `git switch -`.

## Ramificación Básica (Branching)

Anteriormente se mencionaba que una rama puede crear cambios de manera **divergente** con la rama principal. Algo a tener en cuenta respecto a esto, es que Git **evita** que existan conflictos entre ramas para cuando se haga un _merge_, por lo que, si no se solucionan los conflictos antes de cambiar entre ramas, Git **NO** permitirá realizar el cambio del puntero `HEAD` entre las ramas deseadas.

Al realizar ramificaciones (_Branching_), Git permite crear múltiples ramas para manejar diferentes problemas o crear funcionalidades **sin eliminar, modificar o arruinar** el código principal del proyecto.

Para realizar un **_merge_** (fusión) básico, se utiliza el comando `git merge {nombre_rama}`.

Si al hacer _merge_ a una rama con la rama principal sale el mensaje `fast-forward`, significa que Git lo que hizo fue **mover el puntero principal (main)** al último _commit_ que tiene esta rama secundaria. Normalmente sucede cuando la rama tiene 1 _commit_.

Una vez que se termina una funcionalidad o se arregla un error utilizando ramas, lo mejor es **eliminar la rama** debido a que no se utilizará más. Para hacerlo, se utiliza el comando `git branch -d {nombre_rama}`

Cuando hay una divergencia de ramas, normalmente existe la posibilidad de que alguna rama quede desactualizada con la rama principal. Para integrar los cambios que tenga la rama principal a esta rama secundaria, se utiliza el comando `git merge main` (o el nombre de la rama principal); o si no es necesario para la rama secundaria, simplemente se pueden realizar los cambios y fusionar la rama secundaria a la principal una vez resueltos los problemas o creado el código deseado.

## Fusión Básica (Merge)

Cuando la rama principal está en uno o varios _commits_ por delante del **_commit_ inicial (o _padre_)** de la rama secundaria, al realizar una fusión (_merge_), Git creará un **_"commit merge"_** que **fusionará** los cambios de ambas ramas, y moverá el puntero de la rama principal a este nuevo _commit_, de manera que este _commit_ tenga 2 o más ramas padre (`main` y las ramas secundarias).

### Conflictos Básicos de Fusiones (Basic Merge Conflicts)

En algunas ocasiones, al realizar un _merge_, se pueden presentar conflictos debido a que **se modificó la misma sección de un mismo archivo en ramas diferentes**. Git siempre evitará realizar la fusión **hasta que se solucionen todos los conflictos**.

Cuando ocurre un **conflicto**, Git también mostrará en **qué archivos** se presentan los conflictos de fusión. Cuando esto ocurre, Git pausa la creación del _commit merge_ para poder solucionar los conflictos en los archivos correspondientes.

Para revisar los archivos que tengan conflictos en la fusión, se utiliza el comando `git status`. Al usar el comando, los archivos conflictivos aparecerán en la sección de **_"unmerged paths"_**.

Además, Git cuenta con **marcadores de archivos** para la **resolución de conflictos**, de manera que se pueda acceder a los archivos con conflictos simplemente con un click y solucionar los problemas de manera manual. Para este caso, supongamos el siguiente mensaje de marcación de archivos:

```bash
<<<<<<< HEAD:counter.py
counter = []
=======
counter = [i for i in range(1,11)]
>>>>>>> iss19:counter.py
```

En este ejemplo, suponemos que el puntero `HEAD` está posicionado en la rama `main`. En este caso, el archivo `counter.py` es diferente en ambas ramas. La parte superior de `=======` es el contenido conflictivo en el archivo almacenado en la rama principal (En la que se encuentra actualmente el `HEAD`), mientras que la parte inferior es el contenido conflictivo del mismo archivo, pero en la rama `iss19` (issue - 19).

En estos casos, podemos seleccionar **cualquiera de las 2 opciones** con el mouse para aplicarlo en el nuevo _commit merge_ que se está generando; o, si queremos una solución **diferente**, tendremos que escribir el **nuevo código** para **ambos archivos** en las posiciones conflictivas para que Git lo pueda almacenar correctamente en el _commit merge_.

Supongamos que en este ejemplo, la solución es una diferente. Para ello, podríamos reemplazar en ambas posiciones conflictivas el siguiente código:

```python
counter = [i*2 for i in range(1,11)] # Por ejemplo
```

Al reemplazar ambos conflictos, este **nuevo código** se guardará para el archivo en el _commit merge_, solucionando el conflicto.

Una vez solucionados los conflictos (de cualquiera de las maneras), se agrega el archivo (o los archivos) al _staging area_ utilizando `git add`. Si Git no genera un error, significa que el conflicto fue solucionado y se puede continuar con el _commit merge_.

#### Resolución con Herramienta Gráfica

Git cuenta con una herramienta gráfica en terminal para **resolver conflictos** de manera **gráfica**. Para usarlo, se utiliza el comando `git mergetool`. Dependiendo del sistema, puede que Git seleccione automáticamente una de las herramientas para manejar conflictos de fusión (aparecerá al final del mensaje en la última línea: `Hit return to start merge resolution tool (nombre_herramienta):`).

Para utilizar alguna otra herramienta, se puede copiar después de los 2 puntos del **mensaje final** el nombre de la herramienta deseada. Aparecerán debajo del siguiente mensaje: `'git mergetool' will now attempt to use one of the following tools:`

Algunos ejemplos son:

```bash
opendiff kdiff3 tkdiff xxdiff meld tortoisemerge gvimdiff diffuse diffmerge ecmerge p4merge
araxis bc3 codecompare vimdiff emerge
```
Al finalizar el uso de cualquiera de las herramientas, Git preguntará si el _merge_ fue exitoso. Si confirmamos que lo fue, Git automáticamente colocará en el _staging area_ los archivos modificados por las herramientas para poder realizar el _commit merge_. Se puede utilizar el comando `git status` para verificar que todos los conflictos han sido resueltos antes de ejecutar `git commit`.

Una vez **resueltos TODOS los conflictos**, ahora sí se puede crear un _commit_ ejecutando `git commit`. Aparecerá un mensaje predeterminado, pero se puede modificar para agregar más información, si es necesario (como explicar cómo se solucionaron los conflictos y por qué se tomaron ciertas decisiones).

---

## Administración de Ramas (Branch Management)

Una vez comprendido cómo funcionan las ramas, podemos revisar más a fondo algunas herramientas que proporciona Git para manejar y administrar ramas.

Primero, tenemos el comando `git branch`. Además de crear y eliminar ramas, permite revisar **todas** las ramas existentes. Simplemente se ejecuta el comando **sin argumentos adicionales**. Al ejecutarlo mostrará la lista de ramas existentes y mostrará con un **asterisco** la rama a la que está apuntando el puntero `HEAD`:

```bash
git branch
* main
  feat:nuevo-buscador
```

En este ejemplo, el proyecto tiene 2 ramas y el puntero `HEAD` está en la rama `main`.

Si agregamos el argumento `-v`, Git nos mostrará una lista de los **últimos commits** para cada una de las ramas. El comando completo sería: `git branch -v`.

Los argumentos `--merged` y `--no-merged` permiten revisar las ramas que estén **fusionadas** y las que **no están fusionadas**, respectivamente; respecto a la **rama a la que esté apuntando `HEAD`** (no necesariamente es la rama principal en todos los casos).

Cuando se ejecuta `git branch --merged`, Git mostrará un listado de todas las ramas a las que se les ha hecho **merge**. Las ramas que **NO** tengan un **asterisco** en el listado pueden ser eliminadas usando el comando `git branch -d nombre-rama`.

Al ejecutar `git branch --no-merged`, mostrará todas las ramas a las que **aún no se le ha hecho merge** a la rama principal. Intentar eliminar alguna de las ramas en esta lista usando `git branch -d` lanzará un **error**. Para eliminar una rama de esta lista (y **perder todos los cambios realizados**), se utiliza el comando `git branch -D nombre-rama`.

> [!TIP]
> Para revisar el listado de ramas fusionadas o sin fusionar **con respecto a una rama en específico**, se puede agregar el **nombre de la rama** a los comandos `--merge` y `--no-merge`, de manera que, desde una rama secundaria, **se puedan revisar las ramas fusionadas o sin fusionar con respecto a otra rama**, sin necesidad de cambiar el puntero `HEAD`. Por ejemplo:
> ```
> git branch --merge main
> ```
> Este comando mostrará las ramas fusionadas **con respecto a la rama principal** desde **cualquier rama del proyecto**.

### Cambiar el nombre de las ramas

> [!WARNING]
> Ten cuidado de realizar cambios de nombre en las ramas que **aún estén siendo utilizadas** por otros colaboradores. Podría generar un **error**.

Si en algún momento se quisiera cambiar el nombre de una rama por alguna razón, tendríamos que cambiarlo de manera **local** y **remotamente**.

Para cambiar el nombre de una rama localmente, usamos el comando `git branch --move antiguo-nombre nuevo-nombre`.

Si se quisiera cambiar el nombre de manera remota, primero se **debe** cambiar el nombre localmente y luego ejecutar el comando `git push --set-upstream origin nuevo-nombre`. De esta manera, se creará remotamente una nueva rama con el nuevo nombre, pero no se eliminará o no reemplazará a la antigua rama remota. Para eliminar la antigua rama remota (con el antiguo nombre), se utiliza el comando `git push origin --delete antiguo-nombre`.

### Cambiar el nombre de la rama principal

> [!WARNING]
> Cambiar el nombre de la rama principal (main/master/default/mainline/...) **romperá** las integraciones, servicios, utilidades y scripts o constructores que tenga utilice repositorio. Antes de hacer el cambio de nombre, **SIEMPRE** se debe consultar previamente con los colaboradores. También se debe realizar una búsqueda minuciosa de cada una de las referencias de la rama principal en **TODOS** los archivos del repositorio y actualizar todas las referencias del antiguo nombre en el código y los scripts para que el proyecto pueda continuar funcionando.

Para cambiar el nombre de la rama principal, se utiliza el **mismo comando** para cambiar ramas secundarias: `git branch --move antiguo-nombre nuevo-nombre`. De igual manera, se debe renombrar de manera **remota** usando el comando `git push --set-upstream origin nuevo-nombre`. Al igual que las ramas secundarias, la rama antigua **seguirá existiendo** después de subir la nueva rama principal. Los otros colaboradores seguirán manejando la rama antigua como rama principal hasta que se hagan unos ajustes adicionales:

Se debe realizar lo siguiente:

- Actualizar el código y/o la configuración de cualquier proyecto que dependa del proyecto modificado.
- Actualizar la configuración de los testers de código.
- Ajustar los scripts de construcción y de lanzamiento.
- Redirigir las configuraciones en el host del repositorio para configuraciones como la ramas por defecto del repositorio, reglas de fusión (merge), y otras configuraciones que **necesiten** el nombre de la rama principal para poder funcionar.
- Actualizar las referencias a la antigua rama en la documentación.
- Cerrar o fusionar cualquier pull request que apunte a la antigua rama.

Una vez realizadas todas estas tareas y se compruebe que la nueva rama funciona **exactamente** como la antigua rama principal, se puede proceder a eliminar la rama remota antigua con el comando `git push origin --delete antiguo-nombre`.

---

## Flujos de Trabajo con Ramas

En esta sección, aparecerán diferentes tipos de flujos de trabajo utilizando ramas en Git para una mejor organización de proyecto. (Al menos los que recomienda la guía oficial de Git).

### Ramas de larga duración

Debido a que Git permite realizar fusiones rápidamente, fusionar una rama con otra múltiples veces por lo general es fácil. Significa que se pueden tener múltiples ramas que siempre estarán activas y que se utilizarán constantemente en el ciclo de desarrollo, de manera que se puedan fusionar entre ellas constantemente.

Este enfoque es utilizado por múltiples desarrolladores. Por ejemplo, algunos prefieren mantener en la rama `main` todo el código estable del proyecto, mientras que el desarrollo que podría corromper el código lo realizan en otra rama, y, dentro de esta rama secundaria, crean ramas que duran poco para solucionar problemas, agregar funcionalidades o cualquier modificación importante para el desarrollo del proyecto; de manera que, constantemente se estén fusionando las ramas "por capas" (se hace un arreglo o modificación importante en una rama terciaria, fusionan esta rama con la segunda rama de desarrollo y, si el código es estable para el proyecto, lo fusionan con la rama principal) de esta manera, repositorio principal contará con las nuevas modificaciones y los usuarios no tendrán problemas al utilizar la nueva versión de la aplicación.

Viéndolo de manera lineal, sería algo similar al siguiente gráfico:

```mermaid
flowchart LR
   C1((C1)) --> C2((C2)) --> C3((C3)) --> C4((C4)) --> C5((C5)) --> C6((C6)) --> C7((C7))
   main(["main"]):::ptr --> C1
   desarrollo(["desarrollo"]):::ptr --> C3
   tema(["tema"]):::ptr --> C6
   classDef ptr fill:#f5c518,stroke:#c9a000,color:#000,font-weight:bold
```

De manera más ordenada (separando cada una de las ramas), el proceso quedaría de la siguiente manera:

```mermaid
gitGraph

  commit id: "C1"
  checkout main
  commit id: "C2"
  branch desarrollo
  checkout desarrollo
  commit id: "C3"
  commit id: "C4"
  commit id: "C5"
  branch tema
  checkout tema
  commit id: "C6"
  commit id: "C7"
```

Por lo tanto, cuando los cambios en la rama `tema` están solucionados o completos, se puede hacer `merge` con la rama `desarrollo`, y, cuando la funcionalidad o los problemas que estén en esta rama sean estables (o mayormente estables), se puede hacer un `merge` con la rama principal.

Con este flujo de trabajo, se pueden agregar más niveles de estabilidad. Algunos proyectos grandes utilizan una rama `proposed` o `pu` (proposed update) que integrará ramas que podrían no estar listas para ser fusionadas con la rama principal.

La idea de este flujo de trabajo es mantener un nivel de estabilidad alto, gracias a que cada rama tendrá su "nivel de estabilidad". No es necesario utilizar muchas ramas de larga duración, pero es muy útil cuando se crean proyectos grandes o de gran complejidad.

### Ramas por temática

Este tipo de flujo de trabajo sirve para **proyectos de cualquier tamaño**. Consiste en crear ramas de trabajo que manejen **un único tema**. Con esta estructura, cada rama representará un **problema** o **nueva funcionalidad** (cualquier **tema en específico** que modifique, agregue o arregle funcionalidades del proyecto).

Es una técnica muy útil para separar las modificaciones por contextos, haciendo que las revisiones de código sean más comprensibles debido a que cada rama tiene una temática. Además, permite almacenar los cambios por todo el tiempo que se desee (horas, días, semanas, meses...) de manera que, cada modificación sea independiente de las otras y permitan fusionarse una vez se comprueba la funcionalidad y estabilidad del proyecto. Un ejemplo podría ser:

```mermaid
gitGraph

  commit id: "C1"
  checkout main
  commit id: "C2"
  branch iss20
  branch feat-new-searcher
  checkout iss20
  commit id: "C3"
  commit id: "C4"
  checkout feat-new-searcher
  commit id: "C5"
  branch feat-new-searcher-v2
    checkout feat-new-searcher
  commit id: "C6"
  commit id: "C7"
  checkout feat-new-searcher-v2
  commit id: "C8"
```

En este ejemplo, las ramas `iss20` y `feat-new-searcher` fueron creados en el mismo commit de `main` y cada uno maneja un tema distinto (en este caso, `iss20` es una rama para arreglar el *issue* (o problema) 20 de GitHub y `feat-new-searcher` puede ser una rama para crear un nuevo buscador para el proyecto). Además, la rama `feat-new-searcher` cuenta con una rama adicional que sirve para probar una segunda manera de agregar el nuevo buscador, usando la rama `feat-new-searcher-v2`.

Si quisiéramos agregar las ramas de solución del problema 20 `iss20` y el nuevo buscador en su segunda versión `feat-new-searcher-v2`, la organización del proyecto quedaría de la siguiente manera:

```mermaid
gitGraph

  commit id: "C1"
  checkout main
  commit id: "C2"
  branch iss20
  branch feat-new-searcher
  checkout iss20
  commit id: "C3"
  commit id: "C4"
  checkout main
  merge iss20
  checkout feat-new-searcher
  commit id: "C5"
  branch feat-new-searcher-v2
  checkout feat-new-searcher
  commit id: "C6"
  commit id: "C7"
  checkout feat-new-searcher-v2
  commit id: "C8"
  checkout main
  merge feat-new-searcher-v2
```

En este caso, al hacer merge con la segunda versión del buscador se **perderán** los commits adicionales de la primera versión (C6 y C7), eliminando los avances realizados e implementando los cambios o adiciones realizados en la segunda versión de la nueva funcionalidad.

> [!NOTE]
> Hay que recordar que estos flujos de trabajo son para trabajar de manera **local**; para trabajar de manera remota, es mejor realizar flujos de trabajo para **Git distribuido**.

---

## Ramas Remotas

Git cuenta con **referencias remotas**, un conjunto de elementos y punteros en los repositorios remotos. Para revisar la lista completa de las referencias remotas existentes, se utiliza el comando `git ls-remote nombre-repo-remoto` o con `git remote show nombre-repo-remoto` en ramas remotas, además de proporcionar información adicional.

De igual manera, es más común y recomendable[^1] utilizar el **ramas de rastreo remoto**. Son ramas que hacen referencia al estado de **ramas remotas**. Son referencias remotas que **no se pueden modificar**, Git se encarga de modificarlos adecuadamente para que representen correctamente el estado del repositorio remoto. Permiten saber en qué condición quedan las ramas remotas desde la última vez que se hace conexión con ellas.

El nombre de estas ramas referenciales se toma de la siguiente manera `variable-remota/rama`. De esta manera, si quisiéramos saber, por ejemplo, cómo está el estado actual de la rama `main` que está conectada con el repositorio remoto almacenado en la variable `origin`, debemos comprobar el estado de `origin/main`.

Otro ejemplo, si en un proyecto compartido un colaborador crea una rama llamada `iss20`, localmente podríamos tener una rama `iss20`, pero para verificar el estado actual de ésta rama en el proyecto remoto, se utilizaría el nombre `origin/iss20`.

Se puede decir que es la referencia que **refleja** el estado de una **rama** que está almacenada en un **repositorio remoto** en un servidor (diferente a la rama **local**, que hay en el computador, se pueden llamar de la misma manera, pero podrían contar con diferentes contenidos).

> [!NOTE]
> Los nombres `main` y `origin` no representan nada especial para Git. Simplemente son convenciones. Al crear una rama principal o clonar un proyecto (usando `git clone`), por defecto colocará los nombres de `master` y `origin`, pero pueden ser cambiados por otros (por ejemplo, `git clone -o hola` hará que la referencia al repositorio remoto se nombre como _"hola"_).

Ahora, si alguien crea más commits en la rama principal del repositorio remoto y en la computadora local se hacen más commits, hará que el historial de commits de ambos repositorios estén **desactualizados**. Además, el puntero de referencia `origin/main` se mantendrá en el mismo commit desde la **última conexión** que se haya hecho con el repositorio remoto.

Para **actualizar** la posición del puntero de la rama en el repositorio remoto, se utiliza el comando `git fetch nombre-remoto` (normalmente, `git fetch origin` por convención). Lo que hará este comando es verificar cualquier información o commits que la rama local no tenga y la importará como una divergencia de ramas (haciendo que la rama local sea divergente a la rama remota (el puntero `origin/rama` u `origin/main` si es la rama principal)).

Se pueden crear más punteros con referencias a otras ramas de un mismo proyecto. Primero se crea la referencia de la URL, utilizando el comando `git remote add`, también para crear la conexión entre el repositorio local y remoto. Luego, se actualiza el puntero de referencia con `git fetch nombre-remoto`. Si hay datos faltantes, Git los importará automáticamente y colocará el puntero de referencia en el commit correspondiente; si no hay datos faltantes, simplemente actualizará la posición del puntero al commit correspondiente del proyecto.


### Pushing

Para compartir o enlazar una rama con un repositorio remoto, se debe realizar un _**push**_ (_Empujar_, traducido literalmente). Git **NO** realiza el comando **push** automáticamente al repositorio remoto cada que se realiza un cambio, se debe realizar **explícitamente** por el usuario. De esta manera, se pueden escoger las ramas que se desean **compartir**, lo que permite tener ramas **privadas** que no necesitan ser almacenadas en un repositorio remoto ni compartidos con el mundo para que otras personas colaboren.

Para compartir y subir una rama a un repositorio remoto, se utiliza el comando `git push nombre-remoto rama-local`. También se puede utilizar el comando `git push nombre-remoto rama-local:rama-remota` (tanto la rama local como la rama remota pueden tener el mismo nombre). Si se quisiera, se puede cambiar el nombre de la rama remota para que quede de otro nombre.

> [!NOTE]
> En ocasiones Git pedirá credenciales al realizar push a un servidor remoto. Para evitar que siempre pida las credenciales, se puede configurar un caché de credenciales utilizando el comando `git config --global credential.helper cache`. Normalmente es utilizado cuando se usa un servidor de Git.

Con esto, los colaboradores o compañeros de trabajo pueden hacer `fetch` al servidor y les creará un nuevo puntero de referencia de la rama remota. Es importante destacar que **solo crea el puntero de referencia** (que no puede ser modificado), **no crea una rama local para editar la rama remota**.

Si se quiere fusionar la nueva rama con la rama de trabajo que se esté utilizando, se utiliza el comando `git merge variable-remota/rama-remota`. Si se quiere tener una rama local para trabajar la rama remota, se puede crear una rama local con el comando `git checkout -b rama-remota variable-remota/rama-remota`, de manera que se crea una rama local con los commits realizados hasta la posición almacenada en la rama remota.

### Ramas de seguimiento (tracking-branches)

Al realizar un _"checkout"_ en una rama local a partir de una rama de referencia remota, crea una **rama de seguimiento** (la rama a la que hace seguimiento se le llama **rama ascendente** o _"upstream branch"_). Estas ramas de seguimiento son ramas locales que tienen una **conexión directa** con una rama remota. Si en una rama de seguimiento se utiliza el comando `git pull`, Git sabrá automáticamente en qué servidor y en qué rama debe realizar la actualización de información (ejecutar `fetch`) para traer la información faltante en la rama local.

Cuando se clona un repositorio, Git automáticamente crea una rama de seguimiento `main` para la rama remota `origin/main`, pero, de ser necesario o si se quiere, se pueden traer otras ramas de un proyecto. Se puede utilizar el comando `git checkout -b rama-remota variable-remota/rama-remota`, o también sirve el comando `git checkout --track variable-remota/rama-remota`, ambas harán que se creen ramas de seguimiento para ramas remotas.

Si se quisiera cambiar el nombre de la rama local de seguimiento, podemos usar el comando `git checkout -b rama-remota variable-remota/rama-remota`, pero cambiar el nombre después del atributo `-b` por el nombre deseado para la rama de seguimiento.

Ahora, hay una manera más corta de crear estas ramas de seguimiento remoto, pero se debe cumplir las siguientes condiciones:

1. Que no exista una rama local con el mismo nombre de la rama remota.
2. Que exista una única rama con el nombre de la rama a clonar en el repositorio remoto.

Teniendo esas condiciones cumplidas, se puede utilizar el comando `git checkout rama-remota` y automáticamente Git creará la rama de seguimiento para la rama remota deseada.

En caso de tener una rama local ya creada y se quiera asignar una nueva rama remota o cambiar el seguimiento por otra rama remota, se utiliza el comando `git branch -u variable-remoto/nueva-rama-remota` (o también se puede usar la opción `--set-upstream-to`).

> [!TIP]
> Si queremos hacer referencia a la rama ascendente (_upstream_) de una rama de seguimiento, podemos llamarla en los comandos con la abreviatura @{upstream} o @{u} para acortar el nombre `variable-remota/rama-remota`. Por ejemplo, `git branch origin/main` se puede abreviar como `git branch @{u}` y hará la **misma referencia** a `origin/main`.

Para conocer las ramas de seguimiento ya creadas, se utiliza el comando `git branch -vv`. Al ejecutarlo, mostrará un listado de **todas** las ramas de seguimiento que existen de manera local, mostrando para cada una de las ramas el **posicionamiento del puntero** con respecto a la rama remota (si está adelanta, si está atrasada, o si se presentan ambas posiciones) incluyendo la cantidad de commits (o confirmaciones) por las que se desfasa cada posición; por ejemplo:

```
$ git branch -vv
  iss20      8a5dfe9 [origin/iss20: ahead 2] agregar nuevas librerías
  main       1a2b3c4 [origin/main] eliminar código innecesario
* search-bar e23f21a [feats/search-bar: ahead 3, behind 1] agregar lista de ejemplo
  testing    532eabd probando nuevas funcionalidades
```

En este caso, la rama de seguimiento `iss20` tiene 2 commits locales que no se han subido usando `git push`; la rama principal `main` está al día; la rama de nueva funcionalidad `search-bar` está adelantada por 3 commits y está detrás de 1 commit que agregaron a la rama remota, por lo que no se ha realizado una fusión (`merge`); por último, hay una rama `testing` a la que no le está realizando seguimiento a ninguna rama remota.

Este comando (`git branch -vv`) **NO** se conecta a los servidores, simplemente compara las posiciones de los punteros de las ramas con los commits realizados en cada una y las guarda en caché localmente. Para revisar la lista **actualizada** de las posiciones adelantadas y atrasadas de las ramas, primero se debe **actualizar la información** de **todas** las ramas locales de seguimiento con respecto a cada una de sus ramas remotas utilizando el comando `git fetch --all` antes de ejecutar el comando `git branch -vv`.

### Comando pull

El comando `pull` (_"Jalar"_ traducido literalmente) es utilizado en git para **actualizar y sobre escribir** ramas remotas. Es como utilizar un comando `git fetch` seguido del comando `git merge`. A diferencia de `git fetch`, el comando `pull` realizará la fusión (`merge`) de las diferencias entre ramas de seguimiento locales y ramas remotas de manera **automática**.

Cabe recordar que `git fetch` traerá los cambios al repositorio local, pero **no fusionará los cambios**, solo actualizará la posición de las ramas de seguimiento con la posición de las ramas remotas.

### Eliminar ramas remotas

Para eliminar una rama remota (ya sea porque se terminó una funcionalidad o se hizo lo que se tenía que hacer y se realizó una fusión con la rama principal) se utiliza el comando `git push variable-remota --delete nombre-rama-remota`.

Prácticamente, elimina el puntero del servidor en el repositorio local; el servidor de Git mantendrá los datos de la rama hasta que se realice una limpieza de basura, por lo que es fácil de recuperar la información en caso de que se elimine de manera accidental.

---

## Comando Rebase

Para incorporar cambios, Git utiliza los comandos `merge` y `rebase`. En esta sección se habla sobre el segundo comando.

### Rebase básico

Realizar un `rebase` significa **aplicar todos los cambios realizados en una rama** en otra rama diferente, de manera que se "sobre escriba" la rama diferente. La estructura básica para usar este comando es la siguiente: `git rebase rama-diferente`.

Para ejecutar este comando, se debe posicionar el puntero `HEAD` sobre la **rama base** que enviará sus cambios a una rama diferente.

Por ejemplo, suponiendo que una rama `db-functions` sea estable y pueda ser utilizada correctamente en la rama principal `main`, se puede realizar un `rebase` para que la rama `main` realice y almacene todos los cambios de la rama `db-functions`. De manera gráfica es similar a lo siguiente:

```mermaid
gitGraph

checkout main
commit id: "C1"
commit id: "C2" tag:"HEAD"
branch db-functions
checkout db-functions
commit id: "C3"
commit id: "C4"
```

Esta gráfica representa los cambios realizados en `db-functions` previos a utilizar el comando `rebase`. Si ejecutamos el comando `git checkout db-functions`, moveremos el puntero `HEAD` a la rama `db-functions`, desde la cual se utilizará el comando `rebase`.

```mermaid
gitGraph

checkout main
commit id: "C1"
commit id: "C2"
branch db-functions
checkout db-functions
commit id: "C3"
commit id: "C4" tag:"HEAD"
```

Una vez posicionado el puntero `HEAD`, se utiliza el comando `git rebase main` para enviar todos los cambios realizados a la rama principal. Se asemejará al siguiente gráfico.

```mermaid
%%{init: { 'theme': 'default', 'themeVariables': { 'gitInv0': '#FFFF00' } } }%%
gitGraph

checkout main
commit id: "C1"
commit id: "C2"
commit id: "C3'" type: HIGHLIGHT
commit id: "C4'" type: HIGHLIGHT tag: "HEAD" tag:"db-functions"
```

Ahora, todos los cambios realizados en `db-functions` se sobre escriben sobre la rama principal `main`. Lo único que faltaría hacer es realizar un `merge` para que el puntero de la rama principal se actualice y quede en el último commit realizado de la rama `db-functions` realizando un `fast-forward` (`git merge db-functions`) y eliminar la rama `db-functions` en caso de que no vuelva a ser utilizada.

Utilizar `rebase` permite que el historial de cambios sea más limpio y el resultado final **no difiere** al que resultaría de hacer un `merge` entre las ramas. El historia de cambios al utilizar `rebase` es lineal, por lo que no se reflejará el uso de ramas, aún cuando se utilizaron.

Se utiliza en caso de que un proyecto no requiera guardar ramas adicionales. Por ejemplo, un proyecto en el que se colabora, pero no se es el dueño para mantener la rama adicional. De esta manera, solo es realizar un `rebase` y el dueño del proyecto no tiene que realizar un trabajo de integración, simplemente un `fast-forward` con `merge`.

### Casos de uso de rebase

En algunos casos, existirán proyectos que manejen ramas secundarias y terciarias. Volviendo a utilizar un ejemplo anterior:

```mermaid
gitGraph

  commit id: "C1"
  checkout main
  commit id: "C2"
  branch desarrollo
  checkout desarrollo
  commit id: "C3"
  commit id: "C4"
  commit id: "C5"
  branch tema
  checkout tema
  commit id: "C6"
  commit id: "C7" tag:"HEAD"
```

En este caso, se supone que el `tema` que se está desarrollando está listo para ser agregado a la rama principal, pero la rama de `desarrollo` aún necesita ser revisado y probado para agregar los cambios a la rama `main`. Si se quieren agregar los cambios realizados en la rama `tema` a la rama principal `main`, se puede utilizar el comando rebase junto a la opción `--onto` con la estructura `git rebase --onto rama-final ramas-intermedias rama-rebase`

```bash
git rebase --onto main desarrollo tema
```

En este caso, se le dice a Git que realice un `rebase` de la rama `tema`, perteneciente a la rama `desarrollo`,  a la rama principal `main`. Al ejecutarlo quedará de la siguiente manera:

```mermaid
%%{init: { 'theme': 'default', 'themeVariables': { 'gitInv0': '#99E600' } } }%%
gitGraph

  checkout main
  commit id: "C1"
  commit id: "C2"
  branch desarrollo
  checkout desarrollo
  commit id: "C3"
  commit id: "C4"
  commit id: "C5"
  checkout main
  commit id: "C6'" type: HIGHLIGHT
  commit id: "C7'" type: HIGHLIGHT tag:"Tema" tag: "HEAD"
```

Con esto, la rama principal quedará con los cambios realizados en la rama `tema` y la rama de `desarrollo` puede continuar sus cambios sin problemas. Hay que **recordar** realizar un **merge** en la rama principal `main` con respecto a la rama que se realizó su `rebase` para actualizar el puntero con un _fast-forward_. Para este caso, sería el siguiente comando:

```bash
git checkout main
git merge tema
```

Ahora, suponiendo que la rama `desarrollo` está listo para aplicar sus cambios a la rama `main`. En este caso, no es necesario agregar alguna rama intermedia en el comando, así que se ejecutará así: `git rebase main desarrollo`. En este caso, Git al ejecutar este comando hace el checkout **implícitamente**, por lo que no es necesario hacerlo para pasar el puntero `HEAD` a la rama `desarrollo`. Al ejecutar el comando, los cambios aplicados en la rama `desarrollo` se colocarán **después** de los cambios realizados con `rebase` a la rama `tema`, quedando de la siguiente manera el gráfico:

```mermaid
%%{init: { 'theme': 'default', 'themeVariables': { 'gitInv0': '#99E600' } } }%%
gitGraph

  checkout main
  commit id: "C1"
  commit id: "C2"
  checkout main
  commit id: "C6'" type: HIGHLIGHT
  commit id: "C7'" type: HIGHLIGHT tag:"tema" tag: "HEAD"
  commit id: "C3'" type: HIGHLIGHT
  commit id: "C4'" type: HIGHLIGHT
  commit id: "C5'" type: HIGHLIGHT tag: "desarrollo"
```

Una vez realizado esto, se realiza un _fast-forward_ con el comando `merge` al puntero de la rama a la que le hicimos `rebase`:

```bash
git checkout main
git merge desarrollo
```

De esta manera, el puntero principal queda posicionado en el **último commit realizado** y se pueden realizar más cambios en la rama principal `main` (o crear más ramas que agregarán más funcionalidad). Ya que las ramas que se utilizaron no se volverán a utilizar, se pueden eliminar con el comando `git branch -d`:

```
git branch -d tema
git branch -d desarrollo
```

### Peligros al usar rebase

El único problema de utilizar **rebase** es que **no debe usarse en commits que existen fuera del repositorio local y que puedan tener trabajo de colaboradores**. Esto sucede debido a que, aunque Git toma todos los cambios y los aplica a una rama en específico, **debe crear nuevas confirmaciones (_commits_) para realizar estos cambios en la rama**.

Por ejemplo, si se realizan cambios y se suben a un repositorio (realizando un `push`), los colaboradores deben ejecutar un `pull` para agregar esos cambios a sus repositorios de trabajo. Si, después de realizar eso, se realiza un `rebase` y se vuelve a subir con `push`, los colaboradores **deben volver a realizar un `pull`** y es muy probable que el código **haya quedado duplicado** en 2 diferentes formas: como `rebase` y como cambios de una rama.

Si antes de realizar el `rebase` se hizo un `merge`, se subió al repositorio remoto y luego se ejecutó el `rebase` (después de ejecutar un `git push --force`), entonces el repositorio remoto tendrá **tanto los cambios como `merge` como los cambios realizados con `rebase`**. De esta manera, pueden existir varios commits que realizan **los mismo cambios**, pero realizados de **diferentes maneras**, lo que puede ser conflictivo para la organización del proyecto en el repositorio.

Si en este estado del repositorio se ejecuta un `git log`, mostrará que habrán commits realizados **a la misma hora** por el **mismo usuario** y con el **mismo mensaje**. Además, esto hace que se **vuelva a subir commits** que el equipo probablemente no necesita ni se requiera debido a que por lo mismo se realizó un `rebase`.

#### Rebase sobre rebase (casos avanzados)

Para estas ocasiones, Git cuenta con herramientas para solucionarlo. Primero que nada, se deben identificar los cambios que fueron realizados por la persona afectada y los cambios que realizaron el equipo.

Para ello, Git cuenta con un id específico para cada commit basado en el parche realizado. Se le llama _patch-id_.

Si se descarga el trabajo que ha sido sobre escrito y se le ejecuta el comando `rebase` sobre el trabajo de otros colaboradores, Git a menudo podrá distinguir el trabajo de la persona afectada y los cambios realizados por el equipo.

De manera que, si se llega al punto en el que se tengan **varias versiones de los mismos commits**, en lugar de utilizar un `merge` es mejor realizar un `rebase` entre las ramas con **los mismos cambios almacenados**. Al hacerlo Git determinará lo siguiente:

- El trabajo que es único en la rama de la persona afectada.
- Los commits que no sean _commit merge_.
- Los commits que no han sido reescritos (o que sean **iguales**) en la rama objetivo del rebase.
- Si encuentra commits con la misma información de cambios, los combinará y moverá los demás cambios (que **no sean _commit merge_**) después del commit final del **primer `rebase`**.

Básicamente, buscará los commits que tengan los **mismos cambios**, escogerá el commit generado por un `rebase`, luego buscará los commits que no han sido reescritos, que no sean _commit merge_ y que sean propios de la persona afectada, y los organizará en una misma rama, de manera que la información no se pierda y quede organizada.

> [!NOTE]
> Éste metodo funcionará únicamente si Git encuentra dos o más commits con un **_patch-id_ muy similar** entre dichos commits. Si no logra encontrarlos, el ejecutar `rebase` no funcionará y creará otro commit **parecido a los commits duplicados que busca** (y probablemente falle).

Se puede simplificar este proceso al utilizar el comando `git pull --rebase` en lugar de un `git pull` normal. También se puede hacer manualmente de manera secuencial utilizando `git fetch` seguido de `git rebase variable-remota/rama-afectada-rebase`, para que Git **organice e importe** la versión ordenada de la rama remota y reemplace la rama local que esté afectada.

Si se quiere que Git utilice `git pull --rebase` cada vez que se ejecuta `git pull`, se configura el parámetro `pull.rebase` utilizando el comando `git config --global pull.rebase true`.

Se puede utilizar `rebase` cuando hay commits que nunca han salido del repositorio local o, si hay un repositorio remoto con commits previamente subidos, cuando **nadie** haya comenzado a realizar cambios con la **versión previa a ejecutar `rebase`**. De lo contrario, si se modificaron commits previamente subidos a un repositorio remoto con un `rebase` y ya hay gente trabajando con la versión anterior, se van a presentar los problemas de compatibilidad de commits.

> [!NOTE]
> Es bueno que todos los colaboradores en un proyecto sepan cómo usar `git pull --rebase` para que, en caso de que sucedan estas situaciones, puedan ser solucionadas fácilmente.

### Rebase vs merge

Algunos consideran que es mejor utilizar `merge` para tener registro de **cómo fue el desarrollo del proyecto con el tiempo**, mientras que otros consideran usar mejor `rebase` para que el proyecto muestre los cambios de manera más **ordenada y profesional**, mostrando solo los cambios importantes.

Más que opiniones personales, Git permite manejar diferentes situaciones gracias a estos comandos. Dependiendo de qué cómo se quiera manejar el repositorio o la situación en la que se encuentre, será mejor utilizar una que otra.

Git recomienda usar el `rebase` localmente, pero no recomienda su uso cuando ya hay cambios subidos a un repositorio remoto.

---

## Ramas en GitHub

GitHub, siendo un servidor que guarda repositorios remotos, permite la creación de ramas para separar el código principal con el desarrollo experimental.

Al igual que Git, cada repositorio tiene su rama principal, de la cual, se pueden crear ramas adicionales a partir de ésta y las cuales también pueden crear ramas terciarias.

GitHub tiene funcionalidades adicionales con las ramas de Git. Por ejemplo, pueden ser creadas **directamente en la página web** utilizando la interfaz gráfica o se pueden subir proyectos con **GitHub Pages** (para revisar más al respecto de sobre GitHub Pages, haz click [aquí](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)).

Cada repositorio tiene diferentes **permisos** que pueden ser otorgados por los administradores a los diferentes colaboradores. Para poder crear una rama, abrir un _pull request_ o eliminar y restaurar ramas en un _pull request_ se requieren permisos de escritura en el repositorio al que se quieran realizar los cambios (más información de los permisos de acceso en [este link](https://docs.github.com/en/get-started/learning-about-github/access-permissions-on-github))

> [!NOTE]
> Los **_pull requests_**, en resumen, son solicitudes de colaboradores para realizar un `merge` a una rama de un repositorio y agregar código al proyecto (se deben revisar minuciosamente debido a que **puede contener contenido dañino** para el proyecto).

### Sobre la rama principal

Cuando se crean proyectos (o se suben proyectos existentes a GitHub) siempre se creará 1 única rama, que será la rama principal del proyecto; será la rama que se mostrará cuando alguien visite el repositorio del proyecto. Además, será la rama inicial que usará Git cuando alguien quiera clonar el repositorio. Si no se especifica una rama diferente que reciba los _pull request_, la rama principal será la que reciba todos los _pull request_ solicitados.

Por defecto, GitHub nombrará la rama principal de los repositorios como `main`.

También se puede **cambiar la rama principal** de repositorios existentes a otras ramas. Para más información de esta funcionalidad, revisa [este enlace](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/changing-the-default-branch).

#### Cambio de nombre predeterminado de la rama principal

GitHub permite **configurar el nombre por defecto** de las ramas principales de nuevos repositorios. Para hacerlo, se deben seguir los siguientes pasos:

1. En cualquier página oficial de GitHub, se hace clic en la imagen de perfil del usuario; luego, se selecciona el botón **configuración** (o **_settings_**) que tiene el símbolo de un engranaje.

2. En la sección de "Codificación, planeación y automatización" (o _Code, planning, and automation_) de la barra lateral, se selecciona la opción **repositorios** (_repositories_), la cual cuenta con un símbolo de un libro con un marca páginas.

3. Luego, en la caja de texto que hay en la sección **Rama predeterminada del repositorio** (**_Repository default branch_**) se coloca el nuevo nombre de la rama principal que tendrán los nuevos repositorios de ahora en adelante.

4. Se hace clic en **actualizar** (**_update_**) para guardar el nuevo nombre.

De esta manera, cualquier repositorio creado después de estos cambios tendrá el nuevo nombre asignado (puede ser cualquiera `principal`, `master`, `default` , etc.).

### Creación de ramas en GitHub

GitHub permite crear y eliminar ramas **directamente desde la página oficial de GitHub**. Es necesario tener en cuenta que, para realizar estas acciones, se necesita **tener acceso** al comando **`push`** en el directorio que se esté modificando.

#### Creando una rama con la vista de ramas en GitHub

GitHub

### Trabajando con ramas

Cuando se termina de realizar un trabajo, se puede crear un **_pull request_** para solicitar la fusión de la rama secundaria (rama _head_) con la rama padre (rama _base_).

Una vez realizada la fusión (`merge`) o el cierre de un _pull request_, se puede **borrar** la rama secundaria asociada al _pull request_ en caso de que no sea necesaria volver a utilizarla. Para esto se necesita el **permiso de escritura** en el repositorio al que se le eliminarán ramas. **NO** se pueden eliminar ramas que están asociadas directamente con _pull requests abiertos_ (sin solucionar).

Sí se elimina una rama secundaria luego de que se fusionara su _pull request_, GitHub buscará automáticamente todos los _pull requests_ abiertos que existan en las ramas terciarias y cambiará su rama padre (_base branch_) **original** por la **rama padre de la rama secundaria** (básicamente, redirecciona las solicitudes de _pull requests_ que aún no se han solucionado a la rama padre que fusionó (`merge`) la rama secundaria). Por ejemplo:

```mermaid
gitGraph

checkout main
commit
branch secundaria
commit
branch terciaria
commit
checkout terciaria
commit type:HIGHLIGHT tag:"PR"
checkout secundaria
merge terciaria type:REVERSE
checkout secundaria
commit type:HIGHLIGHT tag:"PR"
checkout main
merge secundaria type:REVERSE
```

Suponiendo esta situación en la que las ramas `secundaria` y `terciaria` tienen un _pull request_ abierto cada una. Para el ejemplo, se supondrá que el _pull request_ de la rama `secundaria` será aceptado y se eliminará la rama debido a que no se seguirá utilizando. Como la rama `secundaria` fue eliminada, el _pull request_ abierto de la rama `terciaria` será redireccionado a la rama `main` debido a que era la **rama padre (_base branch_)** de la rama `secundaria`, quedando de la siguiente manera:

```mermaid
gitGraph
 %%{init: {'themeVariables': { 'git1': '#efefef'}}}%%

checkout main
commit
branch secundaria
commit
branch terciaria
commit
checkout terciaria
checkout secundaria
commit type:HIGHLIGHT tag:"PR"
checkout main
merge secundaria
checkout terciaria
commit type:HIGHLIGHT tag:"PR"
checkout main
merge terciaria type:REVERSE
```

Con esto, GitHub permite mantener los _pull requests_ que aún no se resuelvan, de ramas eliminadas, para poder ser revisadas por el equipo y aprobar o cerrar la solicitud, según sea el caso.

### Trabajar con ramas protegidas

Son ramas con protecciones adicionales (agregadas por los administradores de un repositorio o algunos roles con el permiso de **_editar reglas del repositorio_**). Al trabajar con una rama protegida, no se puede **eliminar la rama** o **forzar un _push_** en la rama. Además, los administradores pueden administrar múltiples permisos de acceso para que los colaboradores realicen un flujo de trabajo específico previamente a realizar un `merge` sobre la rama.

> [!NOTE]
> **Nota incluida en GitHub:**
> El o los administradores de un repositorio **pueden** fusionar (realizar `merge`) a cualquier cambio de algún _pull request_ a la rama protegida aún si no cumple las condiciones para ser aceptado (a no ser que las reglas incluyan al administrador activando la opción "include administrators").

Para revisar si un _pull request_ puede ser fusionado (`merge`), se debe revisar a la "caja de fusión" (_merge box_) al final de la pestaña de **Conversación** del _pull request_. Para más información al respecto, se puede visitar el siguiente [enlace](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

Cuando se trabaja con una rama está protegida:

- No se pueden eliminar ni forzar _push_ sin los permisos necesarios.
- Si se activan los chequeos de estado, no se pueden realizar `merge` a los cambios realizados en la rama hasta que se cumplan las **pruebas CI** (Integración Continua, o _Continuous Integration_). Más información en el siguiente link: [chequeos de estado](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/about-status-checks).
- Si las revisiones de _pull requests_ están activadas en la rama, no se podrán realizar `merge` a los cambios realizados hasta que se complete la política de revisión para los _pull requests_. Más información en el siguiente link: [merge de pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/merging-a-pull-request).
- Si la revisión de un **dueño de código (_code owner_)** está habilitada en la rama, y un _pull request_ cambia código que tiene un dueño, el dueño es quien debe aprobar el _pull request_ antes de realizar el `merge` a la rama. Para más información, visita el siguiente link: [dueños de código](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners). 
- Si la **firma (signing)** de commits está activada, no se podrán realizar `push` a los commits que modifiquen la rama si no están **previamente firmados y verificados**. Para más información: [verificación de firmas de commits](https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification) y [ramas protegidas (a profundidad)](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-signed-commits).
- Si un usuario utiliza el "editor de conflictos" de GitHub para solucionar algún conflicto en la rama protegida, que haya surgido a partir de un _pull request_ perteneciente al mismo usuario que trata de solucionarlo, GitHub ayudará a crear una rama alternativa del mismo _pull request_ para que la solución del conflicto pueda ser fusionado. Más información en: [resolver conflictos de fusión (merge) con GitHub](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-on-github).

---

## Siguiente Lección

[**Tema 2: Pull Requests**](./2_Pull_Requests.md)

Se verán qué son los Pull Requests, cómo funcionan y para qué sirven al trabajar en equipo utilizando GitHub. Haz clic en el título de la siguiente lección o en este [enlace](./2_Pull_Requests.md) para comenzarlo.

---

## Referencias:

1. [Git - Branches in a Nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)
2. [Git - Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)
3. [Git - Branch Management](https://git-scm.com/book/en/v2/Git-Branching-Branch-Management)
4. [Git - Branching Workflows](https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows)
5. [Git - Remote Branches](https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches)
6. [Git - Branching Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)
7. [GitHub - About branches](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches#working-with-protected-branches)
8. [GitHub - Creating and deleting branches within your repository](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-and-deleting-branches-within-your-repository)
9. [GitHub - Changing the default branch](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository/changing-the-default-branch)

[^1]: Según la documentación oficial de Git: [Git - Remote Branches](https://git-scm.com/book/en/v2/Git-Branching-Remote-Branches)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
