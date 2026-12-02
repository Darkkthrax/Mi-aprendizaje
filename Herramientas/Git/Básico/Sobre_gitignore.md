# SOBRE .gitignore

Git permite ignorar archivos de un directorio local utilizando el archivo `.gitignore`. Dentro de éste archivo, se colocarán los **nombres y formatos** de archivos que **no se rastrearán** al utilizar Git, es decir, Git **los ignorará y no los tendrá en cuenta al subir archivos a un repositorio, ya sea local o remoto**.

Es importante utilizarlo porque evita subir archivos repetitivos que no son necesarios o **variables de entorno** con claves necesarias para el funcionamiento de un proyecto (tales como **llaves de autenticación**, **contraseñas de bases de datos** o **claves de encriptación**).

Existe una página llamada [**gitignore.io**](https://www.toptal.com/developers/gitignore) en el que genera plantillas automáticamente para ignorar archivos que comúnmente no se necesitan (o no se suben) a los repositorios remotos. Basta con buscar la tecnología que se utiliza y creará la plantilla para dicha tecnología.

> [!NOTE]
> Aunque sirve para tener una base inicial, lo ideal es descartar lo que no se esté utilizando para que quede más limpio.
