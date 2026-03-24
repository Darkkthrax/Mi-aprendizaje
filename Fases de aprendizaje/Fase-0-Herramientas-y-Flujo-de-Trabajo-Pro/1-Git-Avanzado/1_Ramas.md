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

## Referencias:

1. [Git - Branches in a Nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)
2. [Git - Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
