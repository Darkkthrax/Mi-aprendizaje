# SINTAXIS BÁSICO DE MARKDOWN

## Encabezados

Para crear encabezados, se utiliza el símbolo de almohadilla (**#**). Mientras más almohadillas tenga, más pequeño será el título:

## Titulo 2 (##)

### Título 3 (###)

---

## Separaciones de líneas

En Markdown, las separaciones se hacen con dos salto de línea (uno para crear una nueva que estará vacía y otra que continuará con el contenido). Cuando Markdown detecta una o varias líneas vacías, siempre colocará **una** línea blanca:

Hay una línea vacía sobre esta línea.

Hay 2 líneas vacías sobre esta línea.

Sin importar el número de líneas vacías que hay entre 2 líneas con contenido, Markdown siempre colocará una línea blanca entre las líneas con contenido cuando se visualice el archivo.

---

## Formatos

Dentro de un texto, se pueden aplicar **negrita** y _cursiva_ si se desea. Para esto, se utilizan **asteriscos (\*) o guiones bajos (\_)**

### Cursiva

Para agregar *cursiva* a un texto, simplemente se coloca al inicio y al final de la palabra (o una sección de texto) 1 asterisco o guión bajo:

- Hola, esto es *cursiva* (\*texto\*)
- Hola, esto es otra *cursiva* (\_texto\_)

### Negrita

Para agregar **negrita**, se agregan 2 asteriscos o guiones bajos al inicio y al final de la palabra o la sección de texto a resaltar:

- Hola, esto es **negrita** (\*\*texto\*\*)
- Hola, esto es otra **negrita** (\_\_texto\_\_)

### Combinación

Se pueden combinar **_ambas_** colocando 3 asteriscos o guiones bajos al inicio y al final de la palabra o sección de texto que se aplicará la negrita y la cursiva:

- Esto es una ***combinación de formatos*** con asteriscos (\*\*\*texto\*\*\*)
- Esto es una ***combinación de formatos*** con guiones bajos (\_\_\_texto\_\_\_)

### Subíndices de texto

Para crear un ~subíndice~, se coloca una **palabra** entre **1 virgulilla (~)** al inicio y al final. Solo admite 1 palabra, no se pueden colocar textos y tampoco puede combinarse.

- Este será mi ~subíndice~ (\~subíndice~)
- Este será mi ~subíndice con texto~

### Tachar

Para ~~tachar~~ texto, se utilizan **2 virgulillas (~~)** al inicio y al final del texto. Puede combinarse con _cursiva_ y **negrita**.

- Este texto estará ~~tachado~~
- ~~Este texto está tachado~~

---

## Encabezados con subrayado

Es una manera diferente de definir encabezados. Solamente existe de nivel 1 (utilizando al menos un **igual (=)** debajo del texto que será encabezado) o de nivel 2 (utilizando **guión (-) _debajo_** del texto que será encabezado):

Título 1
\=

Titulo 2
\-

Se visualizará como:

Título 1
=

Título 2
-

---

## Citas

Se crean utilizando el símbolo de **mayor que (>)** al inicio de una línea:

\> Si no es correcto, no lo hagas. Si no es cierto, no lo digas. - Marco Aurelio

Se visualizará como:

> Si no es correcto, no lo hagas. Si no es cierto, no lo digas. - Marco Aurelio

Si es una cita con múltiples párrafos, cada uno de los párrafos **debe llevar el símbolo (>) al inicio**:

\> Acuérdate también de esto siempre:
\> Para vivir felizmente basta con muy poco. - Marco Aurelio

Se visualizará como:

> Acuérdate también de esto siempre:
> Para vivir felizmente basta con muy poco. - Marco Aurelio

También se pueden **anidar** citas dentro de citas:

\> Cita principal
\>
\> > Cita anidada
\>
\> Otra vez principal

Se visualizará como:

> Cita principal
>
> > Cita anidada
>
> Otra vez principal

**NOTA:** Al anidar citas, **todos** los saltos de línea deben llevar el símbolo.

---

## Listas

Existen las listas numeradas y no numeradas. Se escriben de la siguiente manera:

### No numeradas

Se pueden utilizar **guiones (-)**, **asteriscos (\*)** o **símbolos de suma (+)** al inicio de cada elemento de la lista para crear una lista desordenada:

- Primero (-)
- Segundo (-)

* Primero (\*)
* Segundo (\*)

+ Primero (+)
+ Segundo (+)

Sin importar el símbolo que se utilice, **siempre** se verán igual.

### Numeradas

Solamente se deben colocar los numerales al inicio (1. 2. 3. ...):

1. Hola
2. Adiós
3. Tercer elemento

### Anidación y combinación de listas

Para anidar listas, se deben colocar **3 espacios** al inicio antes del símbolo que se quiera utilizar:

1. Primer elemento
2. Segundo elemento
   1. Primer elemento lista anidada
   2. Segundo elemento lista anidada
3. Tercer elemento
   - Elemento de lista desordenada
   - Otro elemento

---

## Códigos de bloque

Si se quiere agregar un bloque de código al archivo, se utilizan **2 líneas de 3 virgulillas (~)**, seguido por el nombre del **lenguaje a mostrar** (Java, Python, C#...); dentro de estas lineas, se coloca el código que se quiera mostrar:

\~\~~python
sum = 2 + 3
print(sum) #5
\~~~

Se visualizará de la siguiente manera:

```python
sum = 2 + 3
print(sum) #5
```

Se pueden agregar cualquier cantidad de líneas y párrafos que se deseen siempre que estén dentro de las virgulillas.

---

## Reglas horizontales

Separan secciones de manera horizontal. Para crearlas, se utilizan: **asteriscos (\*), guiones (-) o guiones bajos (\_)**

Se utilizan 3 de cualquier símbolo:

\*\*\*

---

\---

---

\_\_\_

---

Y se pueden separar con un espacio entre sí por estética:

\* \* \*

---

\- - -

---

\_ \_ \_

---

De esta manera, se pueden separar los contenidos de manera que sean más ordenados y legibles.

---

## Links o enlaces

Para agregar enlaces web o _links_ al texto, se utilizan **corchetes ([])** para el **nombre del enlace** y _paréntesis_ para el _link o URL_ de la página que se quiera adjuntar:

Para más información: \[Markdown.es](https://markdown.es/sintaxis-markdown)

Se verá como:

Para más información: [Markdown.es](https://markdown.es/sintaxis-markdown)

### Enlaces de referencia

Cuando se quiera agregar una misma URL en diferentes partes del documento o si el enlace es muy largo, se pueden crear **enlaces de referencia**, con la cual, por medio de una definición de un **nombre de enlace ([])** se puede utilizar con otros **nombres de enlace _diferentes_** para que el archivo sea más legible:

Hola, estoy aprendiendo \[Markdown]\[Enlace] para poder organizar mi código. Con \[Markdown]\[Enlace] puedo lograr una organización digital más moderna y útil.

Si quieres conocer más, entra a \[Markdown.es]\[Enlace] y conoce más de esta útil herramienta.

\[Enlace]:https://markdown.es/

Al visualizar el archivo, quedará de la siguiente manera:

Hola, estoy aprendiendo [Markdown][Enlace] para poder organizar mi código. Con [Markdown][Enlace] puedo lograr una organización digital más moderna y útil.

Si quieres conocer más, entra a [Markdown.es][Enlace] y conoce más de esta útil herramienta.

[Enlace]: https://markdown.es/

De esta manera, no tuve que colocar el mismo enlace para las 3 referencias que se crearon, haciendo que mi archivo Markdown sea más legible y organizado.

### Enlaces directos o automáticos

Si se quiere ingresar el enlace o _link_ directamente en el archivo y que sea funcional, se debe colocar el enlace entre los símbolos de **menor que (<) y mayor que (>)**:

\<https://Markdown.es>

Se visualizará así:

<https://Markdown.es>

---

## Código

Cuando se requiera agregar código de otros lenguajes, atajos de teclado o contenido que debe tratarse de una manera diferente a como normalmente se hace con Markdown, hay 2 maneras:

### Código puro

La manera más sencilla, similar a la etiqueta "\<code>" en HTML. Se coloca 1 comilla sencilla (`) al inicio y al final del texto que quiere convertirse en código.

Para agregar la comilla sencilla oprima \`alt + }` para poder utilizarlo.

Se mostrará de la siguiente manera:

Para agregar la comilla sencilla oprima `alt + }` para poder utilizarlo.

Es muy util cuando se quiere introducir código **en la misma línea o párrafo**

### Texto pre-formateado

La otra manera es utilizando **4 espacios** al inicio de un párrafo:

    Este es un texto pre-formateado
    Puede tener varias líneas siempre que empiecen con 4 espacios

Comparado con la etiqueta "\<pre>" de HTML

Los 4 espacios **deben** incluirse en cada línea que se escriba. Incluso es más recomendable utilizar la sintaxis de `código en bloque` visto anteriormente para agregar código en un bloque grande.

---

## Imágenes

Muy similar a los _links_ o enlaces. Se utiliza el símbolo de **exclamación (!)** al inicio de la linea que contendrá una imagen, seguido por el **texto alternativo** que se colocará dentro de **corchetes ([])** y, por último, entre **paréntesis ()** irá la ruta donde se encuentra la imagen.

![Drácula](assets/Dracula.jpg){width=250}

Además, se puede agregar el título alternativo **dentro de los paréntesis** para que, al pasar el cursor por la imagen, muestre el título. Simplemente después de agregar la imagen se agrega **un espacio** y, **entre comillas**, se agrega el título alternativo:

![Drácula](assets/Dracula.jpg "Drácula - Castlevania"){width=250}

A parte de esto, la imagen también funciona con enlaces URL, para agregar imágenes fuera de un entorno local o fuera de un repositorio de Github:

![Drácula](https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQJLXV1P5-DUALT_Z-Gk4NS6O1J9wmRCcJ_lw&s "Drácula - Castlevania")

Al igual que con los enlaces, se puede referenciar un nombre para guardar la dirección (de la ruta local o en repositorio, o URL web) de la imagen para ser referenciada en otros lugares del archivo:

![Richter Belmont][Richter]{width=250}

[Dracula]: https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQJLXV1P5-DUALT_Z-Gk4NS6O1J9wmRCcJ_lw&s
[Richter]: https://static.wikia.nocookie.net/castlevania/images/4/4a/Richter_rob_ad_cropped.jpg/revision/latest?cb=20140305174000&path-prefix=es "Richter Belmont"

**NOTA:** Dentro de las referencias se pueden agregar los títulos alternativos que se colocan dentro de paréntesis. Simplemente se agrega un espacio después de la URL o la ruta de la imagen y, entre comillas, colocar el título alternativo para cuando se deja el cursor.

### Redimensión de imágenes

- Para redimensionar imágenes se puede utilizar mediante la etiqueta HTML \<img> con los atributos _"width"_ (Ancho) y _"height"_ (Alto):

<img src="Dracula.jpg" width="300" height="300" alt="Dracula" title="Drácula - Castlevania">

\<img src="Dracula.jpg" width="300" height="300" alt="Dracula" title="Drácula - Castlevania">

- También se puede utilizar HTML con CSS en la misma línea:

<img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQJLXV1P5-DUALT_Z-Gk4NS6O1J9wmRCcJ_lw&s" style="width: 250; height: auto;" alt="Dracula" title="Drácula - Castlevania">

\<img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQJLXV1P5-DUALT_Z-Gk4NS6O1J9wmRCcJ_lw&s" style="width: 250; height: auto;" alt="Dracula" title="Drácula - Castlevania">

- O utilizar atributos extendidos (Dependiendo de la plataforma, podría funcionar o no):

![Richter Belmont][Richter]{width=30% height=30%}

!\[Richter Belmont]\[Richter]{width=30% height=30%}

### Posicionamiento de imágenes

Por defecto, Markdown posiciona las imágenes a la izquierda. Para mover el posicionamiento de las imágenes, se utilizan etiquetas HTML:

1. Con los atributos extendidos:

![Trevor Belmont](https://static.wikia.nocookie.net/castlevania/images/f/ff/Img_cv_curse_trevor_belmont_00.png/revision/latest?cb=20211010075431&path-prefix=pt-br "Trevor Belmont"){width=200 style="display: block; margin: 0 auto"}

\!\[Trevor Belmont](https://static.wikia.nocookie.net/castlevania/images/f/ff/Img_cv_curse_trevor_belmont_00.png/revision/latest?cb=20211010075431&path-prefix=pt-br "Trevor Belmont"){width=200 style="display: block; margin: 0 auto"}

2. Con el atributo en desuso "align":

<div align="Center">
   <img src="https://i.redd.it/of-all-the-belmonts-throughout-history-why-is-it-that-simon-v0-7wmzwo5esh0b1.png?width=645&format=png&auto=webp&s=585cea58d534d3dadc2a87c3a200eef66703cf4a" width="200" alt="Simon Belmont" title="Simon Belmont - Castlevania">
</div>

\<div align="Center">
\<img src="https://i.redd.it/of-all-the-belmonts-throughout-history-why-is-it-that-simon-v0-7wmzwo5esh0b1.png?width=645&format=png&auto=webp&s=585cea58d534d3dadc2a87c3a200eef66703cf4a" width="200" alt="Simon Belmont" title="Simon Belmont - Castlevania">
\</div>

3. Con estilos CSS:

<img src="https://static.wikia.nocookie.net/castlevania/images/a/af/AlucardSotN.jpg/revision/latest/scale-to-width-down/275?cb=20080506144926&path-prefix=es" style="display: block; margin-left: auto; margin-right: auto; float: none; width:200px" alt="Alucard" title="Alucard - Castlevania">

\<img src="https://static.wikia.nocookie.net/castlevania/images/a/af/AlucardSotN.jpg/revision/latest/scale-to-width-down/275?cb=20080506144926&path-prefix=es" style="display: block; margin-left: auto; margin-right: auto; float: none; width:200px" alt="Alucard" title="Alucard - Castlevania">

En sí, cualquier cambio o modificación que no pueda ser realizada nativamente por Markdown, se puede reemplazar con código HTML si es necesario. En este caso, se usaron 3 métodos para centrar diferentes imágenes.

**NOTA:** Al utilizar HTML, es recomendable agregar los atributos _"alt"_ para agregar el nombre de la imagen, en caso de que no cargue correctamente; y _"title"_ para guardar el texto que se mostrará cuando se coloque el cursor sobre la imagen.

---

## Omitir Markdown

En ocasiones, es necesario omitir la interpretación de Markdown sobre algunos caracteres. Para ello, se utiliza la **barra invertida (\\)**, de manera que, al colocarla **antes** de cualquier símbolo o elemento que pueda ser interpretado por Markdown. En este archivo se encuentran varios ejemplos, pero aquí hay algunos otros:

\\# Encabezados (Archivo)
\# Encabezados (Visualización)

\\\*\\\*negrita** (Archivo)
\*\*negrita** (Visualización)
