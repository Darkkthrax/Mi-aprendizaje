# SINTAXIS AVANZADA DE MARKDOWN (MARKDOWN EXTENDED)

Es una versión **mejorada** de Markdown, utilizado en **Github**. Esta versión expande las funcionalidades y los elementos que pueden ser creados.

## Tablas

Para crear tablas utilizando Markdown, se utiliza el símbolo **pipe (|)** para separar cada uno de los elementos de una tabla. Primero se colocan los títulos, se pueden separar del contenido utilizando **guiones (-)** y se deben separar correctamente con los **pipe** para que Markdown lo registre correctamente:

| País     | Capital |
| -------- | ------- |
| Colombia | Bogotá  |
| Rusia    | Moscú   |

## Listas de tareas o de chequeo (Task/check list)

Se utiliza la sintaxis de una **lista desordenada**, pero después del símbolo utilizado, se colocan inmediatamente después un par de **corchetes con un espacio** para marcar que un elemento de la lista aún está listo. Para marcarlo como *Hecho*, se debe colocar **una x** dentro de los corchetes:

- [ ] Elemento 1
- [ ] Elemento 2
- [x] Elemento 3

## Links automáticos

Lo mismo para los enlaces automáticos. Se pueden colocar los enlaces **directamente** o entre símbolos de **menor que (<) y mayor que (>)**.

Markdown.es
<https://Markdown.es>

## Bloques de código avanzado

Dependiendo de la herramienta de visualización, se pueden agregar comentarios **nativos del lenguaje** dentro de los bloques de código.

```python
# Python
def login():
    validar() # línea importante
    generar_token()
```

```java
// Java
Public static void main(String[] args){
    String mi_texto = "Hola Mundo";
    System.out.println(mi_texto);       // Imprimirá "Hola Mundo"
}
```

## Bloques estilo "Nota" (Admonitions)

Para crear bloques estilo nota, se utilizan **3 signos de exclamación (!!!)** seguido con **una categoría** (note, warning, tip, error), y en la siguiente línea, utilizando **indentación de 4 espacios**.

!!! note
    Esto es una nota

!!! warning
    Esto es una advertencia

Se puede cambiar el **título de la nota** al colocar el título inmediatamente después de la categoría:

!!! tip Consejo
    Esto es un tip

!!! error ¡Cuidado!
    Esto es un posible error

Además, se pueden **anidar** notas:

!!! note
    Esto es una nota anidada

    !!! warning
        Esto es un mensaje de peligro en una nota anidada

### Alternativa

Si no se quiere usar una nota, se pueden utilizar **citas**:

> **IMPORTANTE:** Una cita que puede reemplazar las notas


### Notas a partir de citas

Hay otra manera de crear notas a partir de las citas, son más visuales que las anteriores e incluso **son compatibles con GitHub**. Se crean empezando una línea con el símbolo de **mayor que (>)** seguido por un par de **corchetes ([ ])** al cual, en su interior, se le colocará el tipo de nota a crear y, por último, se crea una **nueva línea** con el símbolo de **mayor que (>)** al inicio para crear el mensaje de la nota:

> [!NOTE]
> Esta es mi nota para GitHub.

> [!WARNING]
> Esta es mi advertencia.

Si queremos agregar un título diferente, podemos colocarlo en la **línea del tipo de nota** que se está creando (Aunque para GitHub **NO** funciona):

> [!ERROR] Ocurrió Un Error
> Este es mi error con título.

> [!TIP] Consejo
> Evita anidar o ponerle título a tus notas si subirás documentación a GitHub.
> >[!ERROR] Error De GitHub
> > Es muy probable que se generen errores.

---

### Notas al pie (Footnotes)

Permite colocar **notas al pie**  del archivo. Para crearlo, se utilizan un **par de corchetes ([ ])** que almacenarán un **circunflejo (^)** seguido por un **número o palabra** que hará referencia a esta nota al pie del archivo.[^1]

Nótese que podemos interactuar con la referencia en línea [^ejemplo]. Al utilizar una **palabra** como referencia, automáticamente Markdown colocará la numeración en la visualización del archivo

[^1]: Explicación del tema más extenso.
[^ejemplo]: También podemos devolvernos usando la flecha que hay al final de la línea de explicación -->

---

### Listas de definición

Algunos sistemas de visualización de Markdown permiten crear y revisar **listas de definición**. Para crearlas, se coloca el título o la palabra a definir y, debajo de esta, se empieza una nueva linea con **dos puntos (\:)** seguido de la definición.

Python
: Lenguaje de programación

HTML
: Lenguaje de marcado

---

### HTML en Markdown

Como vimos en la guía básica, Markdown permite insertar código HTML directamente. Es bastante útil cuando Markdown no puede realizar algunos cambios nativamente.

<code>
Este es un bloque de código creado con HTML en Markdown
</code>

De esta manera, se pueden **centrar imágenes** o agregar cualquier elemento de HTML sin problema de compatibilidad.

#### Secciones colapsables (Collapsible sections)

Como ejemplo bastante útil y técnico en el uso de HTML con Markdown, podemos crear **secciones colapsables** para ordenar nuestro archivo (de manera que, si es muy extenso, pueda verse de mejor manera). Para hacerlo, debemos crear un bloque *\<details>*, dentro, colocaremos un elemento *\<summary>* que será el **título** de la sección y, fuera del elemento *\<summary>* pero dentro del bloque *\<details>*, colocamos la información de la sección.

<details>
<summary>Esta es mi sección colapsable</summary>

##### Mi sección

Y este es el contenido que se ocultará. Podemos colocar elementos nativos de Markdown:

> Una cita

!!!note ¡Nota!
    Una nota

Y, hablando de notas:

!!!tip Consejo
    Cuando utilices una sección colapsable, para poder utilizar elementos nativos de markdown deberás comenzar nuevas líneas **sin utilizar indentación**.

Esto permite que Markdown sea más flexible. De lo contrario, lo tomará como texto de código:

    - Este es mi texto de código, no pude hacer una lista con esto
    - Segundo elemento

</details>

---

## Referencias

1. [GitHub Docs - Sintaxis de forma básica](https://docs.github.com/es/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
