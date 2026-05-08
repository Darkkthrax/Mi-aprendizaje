# GITHUB

Es la plataforma más utilizada a nivel mundial para gestionar el versionamiento de las aplicaciones. Cuenta con funcionalidades como los _Pull Requests_ o los _Issues_ que ayudan al trabajo en equipo, la organización de código y la colaboración mutua dentro de la comunidad de programadores.

## Repositorios

Son espacios de **almacenamiento** en los que se guardan todas las líneas de código, documentación, recursos e historial de cambios de una aplicación, utilizando el sistema de versionamiento "Git". Son el elemento fundamental de GitHub. Pueden ser **públicos o privados**.

Permiten el acceso, la colaboración y el respaldo desde cualquier lugar.

Cuentan con funcionalidades de versionamiento como las **etiquetas (_tags_)** para marcar lanzamientos de nuevas versiones estables; el apartado **_issues_** permite crear discusiones sobre distintos temas para la mejora y optimización del código; y el apartado **[Pull Requests](/Fases_de_aprendizaje/Fase-0-Herramientas-y-Flujo-de-Trabajo-Pro/1-Git-Avanzado/2_Pull_Requests.md) (también llamados "PR")** para la solicitud de incorporación de cambios al código (pueden ser nuevas funcionalidades, corrección de código, optimización de procesos, entre otras modificaciones).

### Repositorios Públicos

Son repositorios **abiertos a todo el mundo**, cualquiera puede revisar el **código fuente y todos los cambios que se realicen**.

Generalmente, muchos de estos repositorios permiten realizar colaboraciones a partir de **forks (_bifurcaciones_)** de usuarios fuera del proyecto para mejorar, arreglar o modificar el código, a fin de mejorar y optimizar la aplicación.

Para realizar solicitudes de incorporación de cambios, se utilizan los **Pull Request**, que permiten a los colaboradores y dueños del código revisar y juzgar si el código en la solicitud cumple con los estándares del equipo y funciona correctamente para evitar posibles bugs o errores a la hora de incorporar los cambios.

Estos repositorios permiten que cualquier usuario utilice la sección de **issues** para abrir discusiones de nuevas ideas que ayuden a la mejora de la aplicación.

En la actualidad, los repositorios públicos permiten a los desarrolladores demostrar sus habilidades técnicas y colaborativas, así como demostrar su experiencia utilizando lenguajes de programación, permitiendo crear su propio portafolio de habilidades. Cabe destacar que un repositorio público **no significa que sea _open source_**, depende de que el código cuente con una licencia explícita que permita su uso, modificación y distribución.

### Repositorios privados

Son repositorios a los que solo **personas autorizadas** pueden revisar y colaborar el código. Cuenta con las mismas funcionalidades de un repositorio público, simplemente es un ambiente de trabajo cerrado exclusivo para algunas personas.

Por lo general, son repositorios de aplicaciones privadas de empresas, las cuales permiten gestionar dichas aplicaciones por un equipo de desarrollo definido dentro de la propia empresa (o, en ocasiones, gestionadas por una empresa tercera con la que tengan un contrato de servicios).

### README.md

Son archivos de documentación propios de cada repositorio de GitHub. Actualmente cada repositorio **debe** tener un archivo README.md para explicar la funcionalidad, estructura, instalación y uso de la aplicación que contiene. 

Son importantes porque permiten a los nuevos desarrolladores o colaboradores del repositorio comprender el objetivo, la finalidad, el alcance y los detalles técnicos de la aplicación que modificarán.

Estos archivos están escritos mediante **_Markdown_**, un lenguaje de marcado ligero para documentar fácilmente de manera legible. Cuenta con muchas utilidades como permitir la documentación de **links externos**, crear **tablas**, adjuntar **imágenes**, incluso **incrustar código**. Como ejemplo, este mismo documento está redactado en **Markdown**.


Por lo general, los archivos README contienen la siguiente información:

- ¿Qué hace el proyecto?
- ¿Por qué el proyecto es útil?
- ¿Cómo los usuarios pueden empezar con el proyecto?
- ¿Dónde pueden los usuarios consultar por información?
- ¿Quién mantiene y contribuye al proyecto?

Una estructura básica que podría usarse es la siguiente:

- Título y breve resumen del proyecto.
- Descripción más específica.
- Funcionalidades.
- Tecnologías utilizadas.
- Instalación.
- Estructura del proyecto.
- Estado del proyecto (si aún está en desarrollo o si ya está completo).
- Adicional: Autores y colaboradores.

Además, GitHub creará automáticamente una **tabla de contenidos** para que sea más cómodo revisar la información (se encuentra arriba a la derecha en la sección "README" de la página web de cualquier repositorio).

> [!NOTE]
> Como dato extra, si un usuario crea un repositorio con su **mismo nombre de usuario** y agrega un archivo README, dicho archivo README será mostrado en la página del perfil de dicho usuario. Como ejemplo, puedes visitar [mi perfil de GitHub](https://github.com/darkkthrax) y verás un apartado en primera posición que será mi propio README.

### Issues

Es un apartado de los repositorios que permite crear y trazar **discusiones sobre diferentes temas** que aportan a la mejora de la aplicación. Sirve para crear discusiones sobre **nuevas ideas**, **nuevas funcionalidades**, **feedbacks (_opiniones_ o _retroalimentaciones_)**, **tareas**, **trabajo**, **bugs o errores**, prácticamente se pueden abrir discusiones de cualquier tema.

Es muy importante y útil porque permite la comunicación constante con el equipo, la asignación de tareas y trabajos a ser realizados y la trazabilidad de los temas discutidos. Permite organizar las ideas y son ampliamente utilizados para categorizar Pull Requests, y pueden ser referenciados en comentarios de códigos y de discusiones en los Pull Requests, así como dentro de otros _issues_.

Se pueden crear de múltiples maneras, usando: la página web, GitHub CLI, GitHub Desktop, GraphQL, Rest APIs o GitHub Mobile. Incluso se pueden crear dentro de comentarios de Pull Requests, de otros Issues, al crear sub-issues, a partir de una línea de código o con una consulta URL. Para ver más información, haz clic en [este enlace](https://docs.github.com/en/issues/tracking-your-work-with-issues/creating-an-issue).

Cada _issue_ cuenta con metadatos que permiten asignar información adicional para una mejor organización. La metadata con la que cuenta son: tipo de _issue_, etiqueta (especifica más a detalle la clasificación del _issue_) e hitos (_milestones_, para asignar el progreso del proyecto, ya sea en fase de desarrollo, lanzamiento u objetivos). Además, permiten ser asignados a colaboradores específicos o a equipos de trabajo para que sean responsables de su resolución.

Cuentan con la posibilidad de ser enlazados a un PR mediante la palabra clave **`fixes`** utilizando el símbolo de numeral (`#`) antes del número de issue cuando sea mencionado. Por ejemplo, `fixes #123`.  Se puede enlazar en el título del PR, pero se recomienda hacerlo en la descripción para que se enlacen correctamente; además, el _issue_ se cerrará automáticamente solo si el PR se fusiona a la rama predeterminada del repositorio (generalmente `main` o `master`).

> [!NOTE]
> También funcionan las palabras clave: `Closes`, `Resolves`, `Fixed`, `Closed` y `Resolved`.

#### Sub-issues

Son sub-tareas de un _issue_ que permiten descomponer la solución o idea que se plantea. GitHub permite crear múltiples _sub-issues_ de manera jerárquica, permitiendo realizar _sub-issues_ de otros _sub-issues_ para descomponer detalladamente los pasos, tareas o requerimientos de un _issue_, según lo que requiera el equipo de trabajo.

### Proyectos (*Projects*)

Es una herramienta de los repositorios para **planear y mantener la trazabilidad del trabajo**. Es un tablero que funciona como "_roadmap_" para el equipo de trabajo que se actualiza y enlaza con los Pull Requests e Issues del repositorio. Permite gestionar etiquetas, filtrar, agrupar y organizar de diferentes maneras la información de los PRs e Issues; además, cuenta con gráficos, con metadata (para categorizar o asignar información) para tener trazabilidad del trabajo, comparte actualizaciones de estados y automatiza los proyectos.

Cuenta con gran flexibilidad para adaptar la información a las necesidades del equipo de manera personalizada, aún si se utiliza una metodología específica de trabajo.

Cuando se realizan cambios, los proyectos se van **actualizando automáticamente** con la información de los PRs e Issues. Por ejemplo, si se cambia la asignación en un PR, el proyecto lo reflejará automáticamente.

Cuenta con 3 tipos de vistas diferentes que pueden configurarse para la información del proyecto: una **tabla de alta densidad**, para revisar la mayor cantidad de información en poco espacio de manera ordenada; una tabla estilo **Kanban**, donde se ven todos los PRs e Issues con sus asignaciones; o un **roadmap** con **línea de tiempo** para revisar el cronograma planificado de trabajo, por ejemplo, qué PRs e Issues han sido programados, sus fechas de inicio y de entrega. Estas vistas permiten administrar el backlog del equipo, planear lanzamientos, una ruta a seguir dentro del equipo, nuevas características o reuniones para revisar, asignar y arreglar bugs.

## Referencias

1. [GitHub - About repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)
2. [GitHub - About the repository README file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
3. [GitHub - About issues](https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issues)
4. [GitHub - About projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects)

---

## Documentación Adicional

1. [GitHub - About writing and formatting on GitHub](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/about-writing-and-formatting-on-github)
2. [Markdown Guide](https://www.markdownguide.org/)
3. [GitHub - Creating an issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/creating-an-issue)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.