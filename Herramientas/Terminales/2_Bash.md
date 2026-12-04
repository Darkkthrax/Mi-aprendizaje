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
| `whoami`                              | Muestra el usuario que inició la sesión                                                          | Sí                                      |
| `date`                                | Muestra la hora y fecha actual de la sesión                                                      | Sí                                      |
| `pwd`                                 | Muestra la ruta del directorio en el que se trabaja                                              | Sí                                      |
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
| `touch [arch.]`                       | Crea un archivo                                                                                  | Sí                                      |
| `rm [arch.]`                          | Elimina un archivo                                                                               | Sí                                      |
| `rm -i [arch.]`                       | Elimina un directorio o archivo, solicitando confirmación antes de eliminar                      | Sí                                      |
| `rm -ri [dir]`                        | Elimina directorios recursivamente solicitando confirmación                                      | ?                                       |
| `rm -r [dir]`                         | Elimina un directorio de manera recursiva                                                        | Sí                                      |
| `rm -rf [dir]`                        | Elimina un directorio recursivamente **¡SIN SOLICITAR CONFIRMACIÓN!**                            | Sí                                      |
| `rm ./*`                              | Elimina todos los archivos en la carpeta actual (Excepto archivos ocultos o directorios)         | Sí                                      |
| `cp [arch.] [dir]`                    | Copia un archivo a un directorio específico                                                      | Sí                                      |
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
| `nano`                                | Editor de texto integrado en distribuciones de Linux, MacOS y Git Bash                           | Sí                                      |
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
| `tar`                                 | Programa que concatena muchos archivos en uno solo (llamado _tarball_) y viceversa               | Sí                                      |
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

1. [Opensource - What is Bash?](https://opensource.com/resources/what-bash)
2. [GNU - Bash Reference Manual](https://www.gnu.org/software/bash/manual/bash.html)
3. [UNIR - ¿Qué es bash script?](https://unirfp.unir.net/revista/ingenieria-y-tecnologia/bash-script/)
4. [Wikipedia - Bash](https://es.wikipedia.org/wiki/Bash)
5. [Bradtraversy (GitHub Gist) - terminal-commands.md](https://gist.github.com/bradtraversy/cc180de0edee05075a6139e42d5f28ce)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
