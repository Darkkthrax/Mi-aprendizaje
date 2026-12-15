# COMANDOS ESENCIALES DE BASH (LINUX - GIT BASH)

Bash (**B**ourne **A**gain **SH**ell) es un _shell_, una interfaz que permite al usuario interactuar con el sistema operativo mediante comandos, utilizado principalmente para sistemas GNU/Linux. Nació como un reemplazo del Bourne Shell de Unix (**sh**) para el proyecto GNU.

Por defecto, cada comando contiene un símbolo que indica la espera por la entrada de un comando por parte del usuario, dependiendo del símbolo, puede indicar 2 cosas: si tiene un símbolo de dólar (**$**), indica que se accedió al _shell_ como un usuario normal; si tiene un símbolo de almohadilla (**#**), indica que se accedió como un _"super usuario"_ en el **root** del sistema.

> [!NOTE]
> Estos símbolos pueden ser configurados, se recomienda usar el comando `whoami` para mayor certeza del usuario que se utiliza.

Es ampliamente utilizado en sistemas operativos como Linux (usando Ubuntu) o MacOS, y es utilizado en emulaciones de Bash (como **Git Bash** para ejecutar comandos de Git en Windows). Debido a que Linux es un sistema operativo gratuito, es utilizado en muchas ocasiones por servidores de empresas debido a su eficiencia y rapidez en comparación con otros sistemas operativos.

Además, Bash permite crear _scripts_ (archivos de ejecución de comandos) a partir de archivos de texto que contienen secuencias de comandos para ejecutar una acción concreta, lo que permite almacenar y reutilizar comandos sin necesidad de volver a repetirlos manualmente.

---

## Tabla de Comandos Esenciales

A continuación, se mostrará una tabla de comandos esenciales para el manejo de Bash (sacados de [esta documentación](https://gist.github.com/bradtraversy/cc180de0edee05075a6139e42d5f28ce) del usuario _bradtraversy_ en GitHub Gist):

> [!TIP]
> Algunos atajos de teclado y notaciones antes de utilizar cualquier comando:
>
> - **`Flecha arriba (↑)`:** Escribe el último comando utilizado. Si se oprime varias veces, va mostrando y escribiendo los últimos comandos utilizados en la sesión actual.
> - **`Flecha abajo (↓)`:** Escribe el siguiente comando. Si no existe algún comando siguiente, simplemente dejará en blanco la entrada de comandos.
> - **`Tab (Tabulador)`:** Completa automáticamente comandos.
> - **`Ctrl + L`:** Limpia la terminal.
> - **`Ctrl + C`:** Cancela la ejecución de un comando.
> - **`Ctrl + R`:** Busca un comando del historial.
> - **`Ctrl + D`:** Permite marcar el final de un archivo (_End-of-file_, `EOF`) para indicarle a la terminal cuándo guardar los cambios realizados en un archivo.
> - Para hacer que un comando se ejecute varias veces, se puede usar un ciclo de la siguiente manera:
>
> ```bash
> for i in {1..5}; do
>   echo "$i"
> done
> ```
>
> **NOTA:** La expansión de secuencia (`{x..y}`, donde `x` es el valor inicial y `y` es el valor final) es una abreviación de secuencias numéricas, por ejemplo: `{1..5}` da como resultado `1 2 3 4 5`.
>
> - ***

> [!NOTE]
>
> - Para los comandos que tienen múltiples banderas, se pueden agregar **después del guión**, por ejemplo: `ls -la`.
> - El directorio o carpeta actual puede ser invocado usando un punto `.`.
> - El directorio principal se invoca con la virgulilla `~`.

| Comando                               | Función                                                                                          | Uso en Git Bash                         |
| ------------------------------------- | ------------------------------------------------------------------------------------------------ | --------------------------------------- |
| `man`                                 | Mostrar el manual sobre un comando                                                               | No, pero cuenta con la bandera `--help` |
| `whatis`                              | Da un resumen de la funcionalidad de un comando                                                  | ?                                       |
| `help`                                | Da información de comandos _builtins_                                                            | ?                                       |
| `whoami`                              | Muestra el usuario que inició la sesión                                                          | Sí                                      |
| `date`                                | Muestra la hora y fecha actual de la sesión                                                      | Sí                                      |
| `uname`                               | Permite saber la información del sistema operativo (sin opciones, solo dice el nombre)           | ?                                       |
| `clear`                               | Limpia las salidas y los comandos de la terminal (sin eliminar el historial)                     | ?                                       |
| `chmod`                               | Permite asignar permisos de acceso a directorios y archivos                                      | ?                                       |
| `chown`                               | Permite cambiar el propietario o el grupo de directorios y archivos (o ambos)                    | ?                                       |
| `sudo`                                | Ejecuta los comandos con privilegios de administrador                                            | ?                                       |
| `ps`                                  | Permite visualizar un reporte instantáneo (no es a tiempo real) de los procesos en ejecución     | ?                                       |
| `kill`                                | Por lo general, se usa para finalizar procesos mediante sus ID (`pid`)                           | ?                                       |
| `pwd`                                 | Muestra la ruta del directorio en el que se trabaja                                              | Sí                                      |
| `df`                                  | Muestra un reporte del uso del disco de almacenamiento del sistema                               | ?                                       |
| `du`                                  | Realiza una estimación del almacenamiento usado por un archivo o directorio (En Kb)              | ?                                       |
| `which <comando>`                     | Localiza la ruta de un ejecutable o comando según el PATH                                        | ?                                       |
| `file <arch.>`                        | Muestra el tipo de archivo de cualquier archivo                                                  | ?                                       |
| `curl`                                | Transfiere datos desde y hacia servidores mediante protocolos como HTTP, HTTPS, FTP, etc.        | ?                                       |
| `sort <arch.>`                        | Ordena las líneas de texto de un archivo o, si no se declara un archivo, las palabras ingresadas | ?                                       |
| `wc <arch.>`                          | Imprime número de líneas, palabras y bytes para cada archivo                                     | ?                                       |
| `tee`                                 | Copia la entrada de datos en varios archivos y emite los datos como una salida estándar          | ?                                       |
| `ls`                                  | Lista el contenido de un directorio                                                              | Sí                                      |
| `ls -a`                               | Lista el contenido de un directorio **incluyendo archivos ocultos**                              | Sí                                      |
| `ls -l`                               | Lista el contenido de un directorio **con más información**                                      | Sí                                      |
| `ls -r`                               | Lista el contenido de un directorio **con el orden inverso**                                     | Sí                                      |
| `cd`                                  | Cambia del directorio actual al directorio "base" (home)                                         | Sí                                      |
| `cd [dir]`                            | Cambia del directorio actual al directorio especificado                                          | Sí                                      |
| `cd ~`                                | Cambia al directorio "base" (home)                                                               | Sí                                      |
| `cd ..`                               | Cambia al directorio padre                                                                       | Sí                                      |
| `cd -`                                | Cambia al directorio anterior                                                                    | Sí                                      |
| `start [dir]`                         | **Windows:** Abre cualquier directorio, archivo o página web                                     | Sí                                      |
| `open [dir]`                          | **MacOS:** Abre cualquier directorio, archivo o página web                                       | No                                      |
| `xdg-open [dir]`                      | **Linux (con xdg-utils):** Abre cualquier directorio, archivo o página web                       | No                                      |
| `mkdir [dir]`                         | Crea un directorio                                                                               | Sí                                      |
| `mkdir -p [dir]`                      | Crea un directorio con sus directorios padres (en caso de que no existan)                        | ?                                       |
| `touch [arch.]`                       | Crea un archivo                                                                                  | Sí                                      |
| `rm [arch.]`                          | Elimina un archivo                                                                               | Sí                                      |
| `rm -i [arch.]`                       | Elimina un directorio o archivo, solicitando confirmación antes de eliminar                      | Sí                                      |
| `rm -ri [dir]`                        | Elimina directorios recursivamente solicitando confirmación                                      | ?                                       |
| `rm -r [dir]`                         | Elimina un directorio de manera recursiva                                                        | Sí                                      |
| `rm -rf [dir]`                        | Elimina un directorio recursivamente **¡SIN SOLICITAR CONFIRMACIÓN!**                            | Sí                                      |
| `rm ./*`                              | Elimina todos los archivos en la carpeta actual (Excepto archivos ocultos o directorios)         | Sí                                      |
| `cp [arch.] [dir]`                    | Copia un archivo o directorio a un directorio específico                                         | Sí                                      |
| `cp -r [dir] [dir]`                   | Copia recursivamente todos los archivos y directorios dentro de una carpeta a otra               | ?                                       |
| `mv [arch.] [dir]`                    | Mueve un archivo a un directorio específico                                                      | Sí                                      |
| `mv [dir] [dir]`                      | Mueve un directorio a otro                                                                       | Sí                                      |
| `mv [nombre_elemento] [nuevo_nombre]` | Cambia el nombre de carpetas o archivos                                                          | Sí                                      |
| `mv [arch.] [arch.] -v`               | Ejecuta las acciones y muestra los cambios realizados en la salida del comando                   | Sí                                      |
| `> [arch.]`                           | Permite almacenar la salida de un comando en un archivo (sobreescribiendo el contenido anterior) | Sí                                      |
| `cat [arch.]`                         | Muestra la información de un archivo                                                             | Sí                                      |
| `cat [arch.] [arch.]`                 | Muestra la información de varios archivos                                                        | Sí                                      |
| `cat > [arch.]`                       | Crea un archivo y permite modificarlo directamente (`Ctrl+D` para terminar)                      | Sí                                      |
| `cat >> [arch.]`                      | Modifica un archivo con la terminal (`Ctrl+D` para terminar)                                     | Sí                                      |
| `cat -n [arch.]`                      | Muestra la información de un archivo con los números de líneas                                   | Sí                                      |
| `less`                                | Muestra la información de un archivo permitiendo usar **scroll** (`q` para salir)                | Sí                                      |
| `echo 'texto'`                        | Muestra información dada por el usuario en la terminal                                           | Sí                                      |
| `echo 'texto' > [arch.]`              | Crea un archivo con el texto como contenido inicial                                              | Sí                                      |
| `echo 'texto' >> [arch.]`             | Añade el texto a un archivo existente                                                            | Sí                                      |
| `nano`                                | Editor de texto independiente (Debe ser instalado antes de poder usarse)                         | Sí                                      |
| `nano [arch.]`                        | Crea o edita un archivo usando "nano" (`Ctrl+X` termina; `Y` confirma, `N` descarta)             | Sí                                      |
| `head [arch.]`                        | Muestra las primeras 10 líneas de contenido de un archivo                                        | Sí                                      |
| `head -n x [arch.]`                   | Se reemplaza `x` por el número de primeras líneas que se quieren mostrar                         | Sí                                      |
| `tail [arch.]`                        | Muestra las últimas 10 líneas de contenido de un archivo                                         | Sí                                      |
| `tail -n x [arch.]`                   | Se reemplaza `x` por el número de últimas líneas que se quieren mostrar                          | Sí                                      |
| `grep [texto] [arch.]`                | Busca un patrón de texto en un archivo                                                           | Sí                                      |
| `grep [texto] [arch.] [arch.]`        | Busca un patrón de texto en varios archivos                                                      | Sí                                      |
| `find [dir] -name [arch.]`            | Busca un archivo dentro de un directorio                                                         | Sí                                      |
| `find [dir] -name 'nombre-*'`         | Busca los archivos que **empiecen con "nombre-"**                                                | Sí                                      |
| `find [dir] -empty`                   | Busca los archivos que **no** tengan contenido                                                   | Sí                                      |
| `find [dir] -name [arch.] -delete`    | Elimina los archivos encontrados                                                                 | Sí                                      |
| `ln -s [arch.] [symlink]`             | Crea un archivo que apunta a otro, creando atajos (`symlinks`)                                   | Sí                                      |
| `rm [symlink]`                        | Elimina un archivo tipo "atajo"                                                                  | Sí                                      |
| `mklink [symlink] [arch.]`            | Crea un archivo que apunta a otro                                                                | No                                      |
| `tar`                                 | Comando usado para crear archivos "de archivado" (contenedor con múltiples archivos y carpetas)  | Sí                                      |
| `tar czvf [dir].tar.gz [dir]`         | Crea un _tarball_                                                                                | Sí                                      |
| `tar tzvf [dir]`                      | Muestra el contenido de un _tarball_                                                             | Sí                                      |
| `tar xzvf [dir].tar.gz`               | Extrae un _tarball_                                                                              | Sí                                      |
| `history`                             | Muestra el historial de comandos ejecutados                                                      | Sí                                      |
| `!x`                                  | Ejecuta el comando en la posición `x` del historial                                              | Sí                                      |

> [!NOTE]
> En el caso del comando `tar`, existen varias banderas a tener en cuenta. A continuación, se mencionarán:
>
> - `-c` crea un archivo.
> - `-x` extrae un archivo.
> - `-f` crea un archivo con un nombre asignado.
> - `-t` lista los archivos dentro de un _tarball_.
> - `-u` añade y archiva un archivo (nuevo o existente más actualizado) a un _tarball_ **sin comprimir**.
> - `-v` muestra información adicional.
> - `-A` concatena los archivos almacenados.
> - `-z` comprime un _tarball_ en formato gzip.
> - `-j` comprime un _tarball_ usando bzip2.
> - `-W` verifica un archivo almacenado.
> - `-r` añade o actualiza un archivo o directorio en un archivo _.tar_ existente.

---

## Fundamentos de Bash

Además de los comandos, Bash cuenta con múltiples elementos que permiten realizar archivos ejecutables (normalmente terminados en `.sh`) o para crear líneas de comandos más complejas en una sola ejecución, sin necesidad de ejecutar múltiples líneas diferentes. Básicamente, como otro lenguaje de programación, pero enfocado en la terminal y los sistemas operativos Unix.

Para crear un archivo de _scripting_, se crea un nuevo archivo con la extensión `.sh`. Para editarlos, basta con un editor de texto o con un IDE.
Una vez creado, se **tienen que dar permisos de ejecución** (por defecto, todo archivo recién creado no cuenta con permiso de ejecución). Se otorga de la siguiente manera:

```bash
chmod +x <ruta_script> # Agrega la ejecución de archivos al propietario y el grupo perteneciente
```

> [!NOTE]
> `+x` permite que Bash ejecute el script una vez que sea llamado. En Bash, los permisos están representados por las siguientes letras:
>
> - **`r` (_read_):** permite ver el contenido de un archivo.
> - **`w` (_write_):** permite modificar el contenido de un archivo.
> - **`x` (_eXecute_):** permite ejecutar un archivo.
> 
> Para verificar los permisos de un archivo, se usa el comando `ls -l <ruta_archivo>`; a la izquierda, aparecerá un conjunto de 10 caracteres:
> 1. Por lo general, el primer carácter indica que es un archivo (`-`)
> 2. Los 3 caracteres siguientes indican **los permisos del creador del archivo** (al crear un nuevo archivo: `rw-`)
> 3. Los siguientes 3 caracteres son **los permisos para el mismo grupo del creador** (al crear un nuevo archivo: `r--`)
> 4. Los últimos 3 caracteres son **los permisos para los otros usuarios** (al crear un nuevo archivo: `r--`)

### Variables

Son elementos utilizados para almacenar información para ser utilizada a través de un script. En Bash, no son tipificados, por lo que las variables pueden contener cualquier tipo de dato.
Para declarar y asignar el valor a una variable, se utiliza el símbolo igual (`=`) antes del nombre de la variable:

```bash
nombre = "Jero"
```

Para llamar el valor de la variable, se utiliza el símbolo de dólar (`$`):

```bash
echo "Mi nombre es $nombre"
```

#### Variables de entorno

Son variables del sistema que contienen información del propio sistema para su correcto funcionamiento, normalmente almacenan ubicaciones de ejecutables o de aplicaciones por defecto. Algunos de los más importantes son:

- **`$PATH`:** Almacena una lista de directorios que la terminal consulta cuando va a ejecutar un comando. Si un comando no se encuentra, es probable que su ruta no se encuentre en esta variable.
- **`$export`:**

#### Variables locales y globales

Son 2 tipos distintos de variables, definidas por su enfoque (_scope_). Las variables locales únicamente pueden ser utilizadas y llamadas dentro de secciones de código (como las funciones), mientras que una variable global puede ser utilizada desde cualquier sección del código.
Por ejemplo de una función:

```bash
saludo(){
    local name="Jerónimo"
    echo "Hola $name"
}
saludo
```

#### Operaciones

Con las variables, se pueden operar mediante **concatenación** (unión de información de variables) y operaciones **aritméticas**:

```bash
# Operación de concatenación
nombre="Jerónimo"
apellido="Orozco"
echo "Mi nombre es $nombre $apellido"

# Operación aritmética
base=3
altura=4
area=$(((base*altura)/2))
echo $area
```

> [!IMPORTANT]
> En Bash, para ejecutar operaciones aritméticas se utilizan 2 paréntesis `(( ))`, y se utiliza el símbolo de dólar `$` al inicio para que la variable almacene dicho valor. Este término se conoce como **expansión aritmética**.

---

### Listas de comandos y operadores de control

Son una secuencia de comandos separados por caracteres especiales, los cuales tienen diferentes funcionalidades y utilidades para el _scripting_.
Los caracteres son: `;`, `&`, `&&` (AND) y `||` (OR); siendo `;` y `&` los únicos caracteres que pueden usarse para terminar una secuencia de comandos.

- **`;`:** Cuando 2 comandos están separados por un punto y coma, Bash los ejecutará secuencialmente (de izquierda a derecha), esperando que cada comando termine y **sin tener en cuenta si alguno terminó con error**.
- **`&`:** Cuando un comando termina con este operador, Bash lo ejecutará en segundo plano (_background_) y son utilizados para comandos asíncronos. La terminal no espera a que terminen para continuar ejecutando otros comandos.
- **`&&` (AND):** Permite ejecutar comando secuencialmente, de izquierda a derecha, únicamente si el comando de la derecha termina correctamente; si no, el comando de la derecha no se ejecuta. Por ejemplo: `comando1 && comando2`, si `comando1` termina correctamente, `comando2` se ejecutará; de lo contrario, no lo hará.
- **`||` (OR):** Ejecutará el comando de la derecha únicamente si el comando de la izquierda termina con un error. Por ejemplo: `comando1 || comando2`, solamente ejecutará `comando2` si `comando1` falla o no termina correctamente.

### Tuberías (_Pipelines_)

Son los caracteres `|` y `|&` que sirven para conectar las salidas de los comandos con otros secuencialmente (de izquierda a derecha).

- **`l`:** Únicamente envía la salida normal (_standard output_, abreviado comúnmente como `stdout`) a la entrada estándar (_standard input_, `stdin`) del siguiente comando. Por ejemplo: `cat -n ./Herramientas/Terminales/2_Bash.md | grep "Pipelines"`.
- **`l&`:** Envía la salida estándar de un comando y sus posibles errores (_standard error_, `stderr`) al siguiente comando, separando las salidas y evitando contaminar la entrada del siguiente comando. Por ejemplo: `cat a |& grep 'No'`; `cat a` dará un error que podrá utilizarse en la búsqueda de `grep 'No'`.

---

## Referencias

1. [GNU - Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html)
2. [Opensource - What is Bash?](https://opensource.com/resources/what-bash)
3. [UNIR - ¿Qué es bash script?](https://unirfp.unir.net/revista/ingenieria-y-tecnologia/bash-script/)
4. [Wikipedia - Bash](https://es.wikipedia.org/wiki/Bash)
5. [Bradtraversy (GitHub Gist) - terminal-commands.md](https://gist.github.com/bradtraversy/cc180de0edee05075a6139e42d5f28ce)
6. [Hostinger - How to use the Tar command in Linux](https://www.hostinger.com/tutorials/linux-tar-command-with-examples/)
7. [Ionos - Introducción a la asignación de permisos de directorios en Linux](https://www.ionos.com/es-us/digitalguide/servidores/know-how/asignacion-de-permisos-de-acceso-con-chmod/)
8. [Hostinger - Cómo usar el comando chown en Linux](https://www.hostinger.com/co/tutoriales/comando-chown-linux/)
9. [PhoenixNAP - How to Use the Linux sudo Command](https://phoenixnap.com/kb/linux-sudo)
10. [W3schools - Bash ps Command - Snapshot of Current Processes](https://www.w3schools.com/bash/bash_ps.php)
11. [W3schools - Bash kill Command - Terminate Processes](https://www.w3schools.com/bash/bash_kill.php)
12. [W3schools - Bash du Command - File Space Usage](https://www.w3schools.com/bash/bash_du.php)
13. [voidNull - which: localiza la ruta de un comando](https://voidnull.es/which-localiza-la-ruta-de-un-comando/)
14. [Wikipedia - Comandos Bash](https://es.wikipedia.org/wiki/Comandos_Bash)
15. [Linuxize - Linux uname Command: Print System Information](https://linuxize.com/post/uname-command-in-linux/)
16. [W3schools - Bash curl Command - Transfer a URL](https://www.w3schools.com/bash/bash_curl.php)
17. [W3schools - Bash sort Command - Sort Line of Text Files](https://www.w3schools.com/bash/bash_sort.php)
18. [Geeks for Geeks - wc command in Linux with examples](https://www.geeksforgeeks.org/linux-unix/wc-command-linux-examples/)
19. [Ionos - Comando tee en Linux: cómo escribir la salida estándar en varios archivos a la vez](https://www.ionos.com/es-us/digitalguide/servidores/configuracion/comando-tee-en-linux/)
20. [KodeKloud - How to Make a Bash Script File Executable in Linux](https://kodekloud.com/blog/make-bash-script-file-executable-linux/)
21. [W3schools - Bash Variables](https://www.w3schools.com/bash/bash_variables.php)
22. [Boot.Dev - The PATH Environment Variable in Linux Explained](https://www.boot.dev/blog/devops/linux-path-variable)

> [!NOTE]
> Se consultaron los manuales locales de Bash mediante `man` y `help`.

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
