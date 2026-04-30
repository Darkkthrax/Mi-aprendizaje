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

---

## Referencias

1. [GitHub - About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
