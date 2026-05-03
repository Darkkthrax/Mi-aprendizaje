# PULL REQUESTS (PR - GitHub)

Son propuestas para fusionar modificaciones de código en un proyecto.
Son la funcionalidad principal de GitHub para el trabajo colaborativo, permitiendo revisar y discutir cambios antes de ser aceptados.
Ayuda al trabajo en equipo, revisar errores rápidamente y mantener código de calidad.

---

## Crear un Pull Request

Se crean a partir de otra rama para que la rama principal de un proyecto quede únicamente con trabajo aprobado y funcional.

> [!NOTE]
> Cualquiera que tenga acceso a escribir en un repositorio puede crear un Pull Request.
>
> En este caso, se explicará cómo crear un PR utilizando **GitHub CLI**. Para revisar otros métodos, se puede revisar a través de [este link](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request?platform=windows&tool=cli).

Si se quiere crear un Pull Request de un repositorio del cual no se tiene permisos de escritura en el repositorio, primero se debe crear un **_fork_** (una copia de cualquier repositorio **público**).

Se puede especificar a qué rama se fusionará el PR cuando se crea (solo funciona con ramas que son diferentes).

También se puede enlazar a un problema (**_issue_**) almacenado en GitHub para solucionarlo y cerrarlo automáticamente cuando se fusione. Para más información, visita [este link](https://docs.github.com/en/issues/tracking-your-work-with-issues/linking-a-pull-request-to-an-issue).

**Para crear un PR con GitHub CLI:**

> [!NOTE]
> Antes de utilizar cualquiera de estos comandos, se debe **crear una rama que contendrá los cambios, realizar al menos 1 commit y subir el commit usando el comando `git push` a dicha rama**.

- `gh pr create` para crear un pull request con preguntas interactivas en terminal.
- `gh pr create --assignee "@username"` para asignar un pull request a un colaborador.
- `gh pr create --base rama-base --head rama-cambios` para definir la rama base y la rama de cambios del pull request a crear.
- `gh pr create --title "Título de PR" --body "Descripción de PR"` para definir un título y una descripción al pull request a crear.
- `gh pr create --draft` para crear un pull request **borrador**.
- `gh pr create --label "Mi etiqueta" --milestone mi_hito` para agregar una **etiqueta** y un **hito (o fecha límite)** al pull request a crear.
- `gh pr create --project mi-proyecto` para agregar el pull request a un proyecto específico.
- `gh pr create --reviewer username,username2 --reviewer organización/equipo` para asignar revisores (tanto usuarios como equipos) al pull request a crear.
- `gh pr create --web` para crear un pull request usando el navegador web predefinido.

Una vez creado el PR, simplemente se deben añadir los cambios usando commits como si fuera una rama normal de GitHub.

### Cambiar las ramas base y de cambio ("base" y "head")

Por defecto, el PR se crea a partir de la rama base del proyecto (comúnmente la rama `main` ). Al abrir un PR, se pueden cambiar tanto la rama base del proyecto (al que se aplicaran los cambios) como la rama "head" (que almacena los cambios por aplicar).

Al hacer estos cambios, se notificarán a todo aquel que pueda subir cambios al repositorio por medio de un email o en su barra de notificaciones de GitHub. También se actualizarán los archivos y los commits de previsualización con las nuevas ramas.

> [!TIP]
> Los mantenedores de proyectos ("_maintainers_") pueden crear una plantilla para definir **cómo se deben estructurar los pull request** (así como también se pueden crear plantillas para los problemas o **_issues_**). Para más información, usa [este link](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates).

---

## Trabajar con Pull Requests

### Pestaña _"Conversation"_ (Conversación)

Al realizar un Pull Request (abreviados como PR), GitHub cuenta con una pestaña de **conversación**, la cual muestra:

- Descripción de los cambios.
- Línea de tiempo de las acciones realizadas.
- Comentarios y revisiones de los colaboradores.

Es la pestaña central para seguir la discusión y el progreso de los cambios propuestos.

### Pestaña _"Commits"_ (Confirmaciones)

Ésta pestaña muestra todos los _commits_ realizados en la rama del PR de manera cronológica.
Ayuda a comprender el historial de desarrollo y ver cómo los cambios evolucionaron con el tiempo.

### Pestaña _"Checks"_ (Chequeos)

Muestra el estado de cualquier _test_ (pruebas), _build_ (compilaciones) u otros flujos de trabajo de integración continua automatizados que se ejecutan al subir _commits_ (hacer `push`).
Estos chequeos ayudan a asegurar que los cambios cuenten con los estándares de calidad necesarios antes de fusionarlos.

### Pestaña _"Files Changed"_ (Archivos Modificados)

Muestra la diferencia entre los cambios propuestos y el código actual, facilitando visualizar qué cambiará al fusionar el PR.

### *"Merge Status"* (Estado de Fusión)

Se muestra en el encabezado de cualquier PR. Se puede ver desde cualquier lugar de la página del PR.
Al hacer clic, mostrará los detalles para identificar obstáculos y aprobaciones pendientes, permitiendo preparar el PR para ser fusionado.

---

## Actualizar un Pull Request

Cuando se realizan cambios usando una rama PR, es bueno mantenerla actualizada con los últimos cambios que se realicen (tanto en la misma rama, en caso de trabajar con otros colaboradores, como con la rama base). Dependiendo de dónde se encuentren los cambios, se utilizan diferentes comandos de Git y GitHub CLI.

### Actualizar la misma rama del Pull Request

Para actualizar la misma rama que se utiliza para aplicar los cambios del Pull Request, se utiliza el comando `git pull`, de manera que actualizará los cambios que otros colaboradores han hecho **en la misma rama** (no cuenta la rama base para los cambios).

### Actualizar la rama del Pull Request con los cambios de la rama base

En caso de que la rama base reciba nuevos cambios (ya sea la fusión de Pull Requests de otros colaboradores o cambios de código directamente), se pueden utilizar 2 métodos:

- **Usar `gh pr update-branch`:** Actualiza la rama del PR desde GitHub sin necesidad de realizar un check a la rama directamente de manera local. Se puede especificar la rama a actualizar usando `gh pr update-branch <id-PR>`, por ejemplo, `gh pr update-branch 1354`. GitHub lo realiza automáticamente, pero crea un *merge commit* dentro de la rama del PR. 

> [!TIP]
> Si no se quiere crear un *merge commit* para tener un historial más limpio, se puede utilizar la bandera `--rebase` para que el commit ancestral (donde se crea la bifurcación entre la rama base y la rama del PR) se actualice al último commit de la rama base, actualizando los cambios de la rama PR. Si Git encuentra conflictos, los mostrará de manera que puedan solucionarse de manera manual.
 
- **Usar `git fetch origin <rama-base>`:** Descarga los cambios de la rama base del PR usando Git de manera local, pero no los aplica. Se puede utilizar sin agregar más parámetros al ubicarse en la rama del PR de manera local con un `checkout`. Se combina con `git merge origin/<rama-base>` o `git rebase origin/<rama-base>` dependiendo de si se quieren fusionar los cambios o añadirlos a la rama del PR para aplicar los cambios.

Si se utiliza `git merge origin/<rama-base>` y hay conflictos, Git marcará los conflictos para resolverlos manualmente (uno tras otro). Luego de resueltos, simplemente se realiza un `git commit` para terminar la fusión.

Si se utiliza `git rebase origin/<rama-base>` y hay conflictos, Git marcará los conflictos para resolverlos manualmente uno a uno. Se debe utilizar el comando `git rebase --continue` para seguir con el siguiente commit. A la hora de subir los cambios es necesario hacerlo mediante el comando `git push --force-with-lease origin <rama-PR>` para evitar conflictos o dañar el trabajo de otros colaboradores en la rama del PR.

---

## Pull Requests Borrador (Draft Pull Request)

Al crear un PR, se puede escoger hacerlo un PR **borrador**. Son PR que no pueden ser fusionados y los propietarios del código no son solicitados automáticamente para revisarlos. Es útil cuando se quiere compartir un trabajo en proceso (_work-in-progress (WIP)_) sin solicitar formalmente revisiones.

Cuando el _Draft PR_ esté listo para recibir reseñas, se puede marcar como "listo para revisión" (_ready for review_). Al marcarlo de esta manera, se solicitarán revisiones por parte de cualquier propietario del código. Se pueden convertir PR a borradores en cualquier momento.

### Cambiar el Estado de un Pull Request

> [!NOTE]
> Ésta funcionalidad está disponible para las personas con permisos para escribir en un repositorio.
> Los autores de Pull Requests pueden cambiar el estado de sus PR.

#### Marcar un pull request como "listo para revisar" (*ready for review*)

1. Buscar en el repositorio el apartado **Pull Requests**
2. Dentro de la lista de "Pull Requests", hacer **clic** sobre el PR que se quiera **marcar como "listo para revisar"**.
3. En el apartado de **_"merge"_**, en la **segunda opción** (bajo el apartado de **chequeos (_checks_)**), se oprime el botón **"_ready for review_"**

> [!TIP]
> Se pueden marcar PR como "listo para revisar", se puede utilizar el comando `gh pr ready` con [GitHub CLI](https://cli.github.com/).

#### Convertir un pull request a un borrador (*Draft Pull Request*)

En cualquier momento se puede convertir un PR a un **PR borrador**, no importa si accidentalmente se abrió un PR normal en lugar de un PR borrador o si se quiere marcar un PR revisado como borrador para dar a entender que los cambios necesitan modificaciones. Nadie puede fusionar un PR borrador hasta que se vuelva a marcar como **listo para revisión (_ready for review_)**.

Las personas que se suscriban a las notificaciones de un PR no se desuscribirán al convertir el PR a un PR borrador.

**Pasos para cambiar un PR a un Draft PR:**

1. En el repositorio, se busca la sección **Pull Requests**.
2. En la lista "Pull Requests", se selecciona el PR que se quiera convertir.
3. En la barra lateral derecha, abajo del apartado "_Reviewers_", se selecciona el enlace **"_Convert to draft_"**.
4. Por último, se selecciona el botón **"_Convert to draft_"**

> [!TIP]
> Se pueden convertir un Pull Request abierto en Draft PR usando el comando de GitHub CLI **`gh pr ready --undo`**. También se puede realizar usando el comando **`gh pr edit --make-draft`**
> Si se quiere crear un Draft PR desde el inicio, se utiliza el comando `gh pr create --draft`.

---

## Ramas "refs" y "merge" de los Pull Requests

Cuando se abre un Pull Request, GitHub automáticamente crea 2 ramas git que son solamente de lectura (_read-only_):

> [!NOTE]
> Se referirán a los números de los Pull Request en general como **<PULL_REQUEST_NUMBER>**. Cuando se utilicen estas ramas, se reemplaza este apartado por el **número del Pull Request deseado** (por ejemplo, #102).

| Rama (Referencia) | Descripción |
|---|---|
| refs/pull/<PULL_REQUEST_NUMBER>/head | Apuntará al último commit en la rama del puntero "head" de un Pull Request |
|refs/pull/<PULL_REQUEST_NUMBER>/merge | Una simulación de un commit de fusión (_merge commit_) para visualizar cómo quedará el repositorio al hacer merge del Pull Request. Solo estará disponible cuando el Pull Request no tenga conflictos de fusión. |

La rama "_merge_" se actualiza automáticamente cuando la rama "head" o la rama base cambian. Para actualizarlo localmente, se utiliza el siguiente comando:

```bash
git fetch origin refs/pull/<PULL_REQUEST_NUMBER>/merge
git checkout FETCH_HEAD
```

Para más información sobre cómo GitHub Actions usa la rama "merge", visita [este enlace](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#how-the-merge-branch-affects-your-workflow).
Para más información sobre las ramas y las referencias, revisa [este documento](1_Ramas.md).

---

## Diferencias Entre los Commits de las Páginas de Comparación y de Pull Request

Ambas funcionalidades usan diferentes métodos para comprobar las diferencias entre los archivos de un repositorio:

- Las páginas de **comparación de commits** muestran las diferencias entre el extremo de la referencia "head" (el último commit de la rama del PR) y el **actual** ancestro común (la base de fusión o "_merge base_", es decir, el último commit compartido por 2 ramas antes de bifurcarse) de las referencias "head" y "base" (es decir, de la rama `main`). Para revisar más a fondo la comparación de commits, utiliza [este enlace](https://docs.github.com/en/pull-requests/committing-changes-to-your-project/viewing-and-comparing-commits/comparing-commits).
- Las páginas de **Pull Requests** muestran la diferencia entre el extremo de la referencia "head" (el último commit de la rama del PR) y el ancestro común de las referencias "head" y "base" **en el momento en que el Pull Request fue creado**.

Gracias a estas diferencias, la base de fusión (_merge base_) de las comparaciones **podría ser diferente**.

---

## Fusionar un Pull Request (*Merge Pull Request*)

> [!TIP]
> Antes de fusionar un Pull Request a una rama, es bueno revisar los cambios que se realizaron. Para ello, se utiliza el comando `gh pr diff <id-PR>`

Cuando se realiza una fusión de un PR a la rama base, Git comprueba que no existan conflictos entre los archivos actuales y los cambios entrantes; además, verifica que los chequeos necesarios para hacer un PR se cumplan (en caso de que un repositorio tenga protección de ramas o también puede tener **conjuntos de reglas** o *rulesets*).

Para realizar una fusión simple, se utiliza el comando `gh pr merge` sobre la rama perteneciente al Pull Request. En la terminal aparecerá un menú interactivo que permite configurar cómo se realizará la fusión y el título y la descripción del *merge commit*.

A este comando le podemos agregar el `id` del PR para especificar qué PR fusionaremos, por ejemplo `gh pr merge 1235` fusionará el PR #1235.

El comando también cuenta con la bandera `--delete-branch` para eliminar la rama del PR una vez finalizada la fusión.

> [!NOTE]
> Como recordatorio, los *draft PR* **no** pueden fusionarse.

### Tipos de Fusiones

Dependiendo de cómo se maneje el historial de commits, algunos equipos preferirán un tipo de fusión por sobre otros.

#### Fusión simple (*Merge*)

Se usa el comando `gh pr merge` y, al ejecutarlo, **creará un merge commit** que fusionará la rama base con la rama "head" del PR. Utilizado para mantener una constancia de **cuándo se ejecuta una fusión de una rama PR a la rama base**.

#### Squash (*Aplastar*)

Este tipo de fusión hará que **todos los cambios almacenados en los commits** de un PR se **fusionarán en un solo commit** dentro de la rama base. Se utiliza la bandera `--squash` para definir que una fusión será creada como *squash*. Utilizado para **comprimir todos los cambios de una rama PR en 1 solo commit de la rama base**.

#### Rebase

Aunque no es una fusión propiamente, muchos equipos prefieren añadir los cambios usando la función de `rebase` de Git. Se utiliza el comando `gh pr merge --rebase` y hace que todos los commits de la rama se añadan a la rama base (sin necesidad de usar un *merge commit*). Utilizado para almacenar **todos los commits de la rama PR en la rama base** y tener constancia de todos los cambios realizados.

---

## Cerrar un Pull Request

Normalmente, una vez que se termina de discutir sobre los cambios que trae un PR, los colaboradores propietarios de un proyecto deciden si el PR es fusionado (_merge_, como en la sección anterior) o **cerrado sin realizar la fusión**.

Cuando se realiza la fusión, GitHub automáticamente cierra el PR para mantener en orden el repositorio; además, sugiere eliminar la rama del PR para mantener el mínimo de ramas necesarias para un proyecto.

### Pasos para cerrar un Pull Request sin fusionar

Cuando se quiere cerrar un PR abierto (incluidos los _draft PR_) sin fusionar, se siguen los siguientes pasos:

1. En el repositorio perteneciente al PR, se hace clic en el apartado **"Pull Requests"**.
2. En la lista de PRs, se selecciona la que se quiere **cerrar**.
3. Abajo de la página del PR, junto a la caja de comentarios, se hace clic en **Close pull request** (cerrar pull request).

Con estos pasos, el PR se cerrará sin fusionar. Adicional a esto, se puede eliminar la rama del PR si no se seguirá trabajando con esta.

> [!TIP]
> También se pueden cerrar PRs utilizando GitHub CLI. Para hacerlo, se usa el comando `gh pr close <id-PR>`; donde `<id-PR>` es el número de identificación del PR a cerrar.

---

## Referencias

1. [GitHub - About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
2. [GitHub - Changing the stage of a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/changing-the-stage-of-a-pull-request)
3. [GitHub - Creating a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request?platform=windows&tool=cli)
4. [GitHub - Merging a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/merging-a-pull-request?tool=cli)
5. [GitHub - Closing a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/closing-a-pull-request)

---

## Documentación Adicional

1. [Ramas (Branches)](./1_Ramas.md)
2. [GitHub - Creating a pull request from a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork)
3. [GitHub - About forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks)
4. [GitHub - Linking a pull request to a issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/linking-a-pull-request-to-an-issue)
5. [GitHub - About issue and pull request templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates)

### Documentación recomendada por GitHub adicional

1. [GitHub - Keeping your pull request in sync with the base branch](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/keeping-your-pull-request-in-sync-with-the-base-branch)
2. [GitHub - Changing the base branch of a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/keeping-your-pull-request-in-sync-with-the-base-branch)
3. [GitHub - Creating an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/creating-an-issue) **Nota:** Se verá más adelante.
4. [GitHub - Assigning issues and pull request to other GitHub users](https://docs.github.com/en/issues/tracking-your-work-with-issues/assigning-issues-and-pull-requests-to-other-github-users)
5. [GitHub - Writing on GitHub](https://docs.github.com/en/get-started/writing-on-github)
6. [GitHub - About rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
7. [GitHub - Automatically merging a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/automatically-merging-a-pull-request)
8. [GitHub - Check out pull requests locally](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/checking-out-pull-requests-locally)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
