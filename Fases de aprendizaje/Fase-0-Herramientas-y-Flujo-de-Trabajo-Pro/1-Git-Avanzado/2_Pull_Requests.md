# PULL REQUESTS (PR - GitHub)

Son propuestas para fusionar modificaciones de código en un proyecto.
Son la funcionalidad principal de GitHub para el trabajo colaborativo, permitiendo revisar y discutir cambios antes de ser aceptados.
Ayuda al trabajo en equipo, revisar errores rápidamente y mantener código de calidad.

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

### _"Merge Status"_ (Estado de Fusión)

Se muestra en el encabezado de cualquier PR. Se puede ver desde cualquier lugar de la página del PR.
Al hacer clic, mostrará los detalles para identificar obstáculos y aprobaciones pendientes, permitiendo preparar el PR para ser fusionado.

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

## Referencias

1. [GitHub - About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
2. [GitHub - Changing the stage of a pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/changing-the-stage-of-a-pull-request)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
