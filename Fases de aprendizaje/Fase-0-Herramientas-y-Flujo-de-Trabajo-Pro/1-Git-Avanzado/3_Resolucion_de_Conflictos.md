# RESOLUCIÓN DE CONFLICTOS

Un **conflicto** es un error que sucede antes de realizar una fusión (*merge*) de ramas debido a que hay diferentes contenidos en algunos archivos (pueden ser diferentes líneas de código en las mismas posiciones para el mismo archivo o que un usuario haya editado un archivo y otro usuario lo haya eliminado antes de hacer la fusión).

Al realizar cambios en 2 ramas diferentes, pueden ocurrir conflictos que Git puede resolver automáticamente (cambios en diferentes líneas o en diferentes archivos); pero existen otros conflictos que Git necesita que un usuario o colaborador **resuelva manualmente** para poder realizar la fusión correctamente (comúnmente, que 1 línea de código de un archivo tenga cambios completamente distintos).

Estos conflictos **deben** resolverse para realizar una fusión. De lo contrario, Git y GitHub no permitirán fusionar los cambios y mostrarán un error al intentar forzarlo. Cuando se presentan, pueden visualizarse en la **página web del Pull Request** que contenga los conflictos.

Si el conflicto se presenta de manera **local**, Git no permitirá subir los cambios hasta que se resuelva. De lo contrario, resultará en un **error**.

---

## Resolver Conflictos

Para resolver manualmente los conflictos, se cuentan con 3 maneras principales:

- **Usar GitHub:** Se utiliza cuando el conflicto son **diferentes cambios en la misma línea de código de un mismo archivo** en diferentes ramas. Estos conflictos se pueden solucionar mediante el **editor de conflictos** incorporado en la página web de GitHub. Para ver un paso a paso, visita [este enlace](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-on-github). Modificaré esta línea de documentación para generar un conflicto que resolveré con GitHub.
- **Usar la línea de comandos:** Se utiliza para prácticamente **cualquier conflicto que se presente**, no está limitado a uno o varios conflictos puntuales. Para solucionarlos, se trabaja con una copia local de repositorio y se realizan los cambios manualmente antes de crear y subir (hacer _push_) un nuevo commit que permita resolver los conflictos. Para ver un paso a paso de este método, visita [este enlace](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line).
- **Usar GitHub Copilot:** Para quienes cuentan con GitHub Copilot, se pueden resolver utilizando el botón **_Fix with Copilot_** que aparecerá junto a la caja de fusión (_merge box_) para que Copilot resuelva los conflictos automáticamente, de manera que pueda pasar los filtros de _builds_, _tests_ y _linters_.

---

## Referencias

1. [GitHub - About merge conflicts](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/about-merge-conflicts)

---

## Documentación Adicional

1. [GitHub - Resolving a merge conflict on GitHub](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-on-github)
2. [GitHub - Resolving a merge conflict using the command line](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-using-the-command-line)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
