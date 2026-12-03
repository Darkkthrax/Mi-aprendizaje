# SINTAXIS BÁSICA DE GIT (BASH)

Este documento será una **guía práctica** para manejar Git y Github utilizando Bash como lenguaje de terminal. Recopilaré los comandos que estaré utilizando y los organizaré de manera que sea práctico y útil poder utilizarlos.

---

## Creación de Repositorio en Git y Enlace en Github

### Configuración Inicial

Primero que nada, se debe configurar Git, para ello, se utilizan los siguientes comandos:

```bash
git config --global user.name "Nombre"
git config --global user.email "un@email.com"
```

- **user.name:** Es el nombre o alias que utilizará Git para mostrar **quién realizó los cambios**. Si ya se cuenta con una cuenta de Github, es recomendable **colocar el alias de la cuenta** en este apartado.
- **user.email:** Es el correo que **identificará** la cuenta asociada a los cambios. Prácticamente, Git lo toma como un identificador **único**.

> [!NOTE]
> Para ver la configuración global existente en Git, se utiliza el comando `git config --global --list`

> [!TIP]
> Si quieres cambiar el nombre de usuario en un repositorio específico, solo debes ejecutar el código **sin utilizar el parámetro** `global`
>
>    ```bash
>    git config user.name "Alias"
>    ```

### Creación de carpeta del proyecto

Una vez configurado Git, podemos comenzar a crear nuestro proyecto. Primero, se crea la carpeta donde se almacenará este repositorio:

```bash
mkdir nombre-del-proyecto
cd nombre-del-proyecto
```

>[!NOTE]
> Si se quiere crear una carpeta **que contenga espacios**, podemos utilizar comillas simples ('nombre con espacios') o dobles ("nombre con espacios") de manera que bash pueda comprender el nombre en su totalidad. De lo contrario, creará una carpeta nueva **para cada una** de las palabras del nombre.
>
>   ```bash
>   mkdir 'Mi carpeta'
>   cd 'Mi carpeta'
>   ```

Luego, se inicializa el **repositorio local**:

```bash
git init
```

### Creación del primer commit (local)

Al crear el primer commit de manera local, podemos crear el archivo **README.md** del proyecto inicialmente utilizando el comando `echo " # Mi Proyecto " >> README.md` (Dentro de las comillas va el título del proyecto en lenguaje Markdown).

Luego, se utilizan los comandos `git add .` para añadir **todos** los archivos a la *"Staging area"* (Una área intermedia entre el trabajo local y el repositorio para revisar cambios y añadir modificaciones o archivos específicos antes de subir los cambios a Github).

Por último, utilizamos el comando `git commit` para crear el primer commit.

> [!TIP]
> Si queremos que un **commit** tenga un mensaje incrustado, podemos agregar el parámetro `-m` seguido del mensaje (entre comillas).

```bash
echo "# Mi Proyecto" >> README.md
git add .
git commit -m "Creación de repositorio" # O cualquier mensaje de primer commit.
```

### Creación de repositorio en Github

Una vez creado el primer commit local, podemos crear y configurar el **repositorio en Github**. En este caso, se puede crear desde la página web, pero aquí se detallará cómo crearlo utilizando [**GitHub CLI**][CLI] para hacerlo directamente desde la consola:

[CLI]: https://cli.github.com/

#### Configuración de GitHub CLI

Al instalar [GitHub CLI][CLI] por primera vez, tenemos que **iniciar sesión**. Para ello, utilizamos el siguiente comando:

```bash
gh auth login
```
Aquí, nos permitirá configurar cómodamente nuestro cliente de GitHub con pasos sencillos.

Una vez realizada la configuración, podemos crear el repositorio de nuestro proyecto utilizando el siguiente comando:

```bash
gh repo create nombre-del-repositorio --public # --private para repositorios privados
```

> [!NOTE]
> Al igual que al crear la carpeta de nuestro proyecto, si queremos que el repositorio tenga un nombre con espacios podemos colocar el nombre **entre comillas** (dobles o simples).

### Conexión del repositorio local con Github

Luego de crear el repositorio de nuestro proyecto, tenemos que enlazar el repositorio **local** con el repositorio **remoto** de GitHub. Para hacerlo, utilizamos el siguiente comando:

```bash
git remote add origin https://github.com/nombre_de_usuario/nombre_del_repositorio.git
git branch -M main
git push -u origin main
```
<details>
<summary><b>Mira qué hace el comando a detalle aquí</b></summary>

#### Detalles del código

Lo que hará este comando es lo siguiente:

```bash
git remote add origin https://github.com/nombre_de_usuario/nombre_del_repositorio.git
```
Creará la conexión entre el repositorio local con el remoto de GitHub:

- `remote add` agrega una conexión remota.
- `origin` es el alias de la conexión. Puede ser diferente, pero se utiliza `origin` por convención.
- La URL del proyecto al que queremos conectar.

```bash
git branch -M main
```
Cambiará el nombre de la rama actual a "main"

- `branch -M` cambiará el nombre de la rama de manera forzada.
- `main` es el nombre estándar para la rama principal de un proyecto.

```bash
git push -u origin main
```

Sube el código del repositorio local a Github por primera vez.

- `push` es el comando para **enviar commits** al repositorio remoto.
- `-u` vinculará permanentemente la rama local "main" con la remota. De esta manera, se podrá ejecutar el comando `push` sin necesidad de agregar más parámetros.
- `origin` le indica a Git a qué repositorio se subirá el proyecto (en este caso, la misma URL solo que con el alias `origin`)
- `main` le indica a Git a qué rama del proyecto se subirá

</details>
<br>

De esta manera, podremos subir y conectar el proyecto al repositorio remoto de GitHub para mantenerlo actualizado y tener un versionamiento ordenado.

---

## Subir Commits y Traer Código del Repositorio

### Staging Area

Para subir commits, primero se debe pasar por el *stage area* para verificar qué cambios se quieren implementar al repositorio. Para añadir archivos al *staging area*, se utilizan los comandos `git add` o `git stage` (Cualquiera de los 2 funciona, tienen el mismo propósito). Dependiendo de qué agreguemos, puede realizar diferentes acciones:

- `git add .` -> Agregará **todos los cambios** y **todos los archivos**.
- `git add *.formato` -> Agregará **todos los archivos** que cuenten con el **formato deseado** (*.py, *.js, etc).
- `git add nombre-archivo.formato` -> Agregará únicamente **el archivo nombrado en específico** (Puede ser un archivo de código, documentación, etc).

A cualquiera de estas formas se le puede agregar el comando `-p` después de `git add` para abrir una interfaz que permitirá escoger y depurar los cambios que se quieren comentar (o hacer *"commit"*) de los archivos seleccionados, permitiendo mantener el orden y la organización de las modificaciones realizadas hasta el momento de hacer commit.

<!-- TODO: Ahondar en los comandos dentro de `git add -p .` -->

#### Restaurar Elementos del Staging Area

Para restaurar elementos del _staging area_ (ya sea para agregarles más cambios antes de hacer commits u ordenar correctamente los archivos que irán en un commit), se utilizan los siguientes comandos:

- `git restore --staged .` restaurará TODOS los archivos del _staging area_.
- `git restore --staged {nombre_archivo}` restaurará únicamente el archivo nombrado del _staging area_.

---

## Reiniciar Commits Locales

En caso de querer **reiniciar** una cantidad de commits específicos (comenzando desde el último realizado), se utiliza el commando `git reset --soft HEAD~n` (donde `n` representa la cantidad de commits a reiniciar).

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
