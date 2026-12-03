# COMANDOS ESENCIALES DE LA TERMINAL (POWERSHELL)

A diferencia de Command Prompt (cmd.exe), PowerShell cuenta con comandos Cmdlet (comandos compuestos por un verbo y un sustantivo, separados por guión de la siguiente manera: `Verbo-Sustantivo`; además de contar con parámetros opcionales, separados con un espacio). Son comandos livianos y más potentes que los nativos de Command Prompt debido a que, en lugar de devolver texto plano, devuelven **objetos .NET**, permitiendo la automatización de tareas administrativas, el manejo de configuraciones y el control sobre Windows y sus componentes.

Los cmdlet no distinguen entre mayúsculas y minúsculas (aunque hay que tener en cuenta que algunos valores y banderas **sí lo son**), tienen alias cortos para ser utilizados eficientemente y cuentan con el uso de `pipeline`, permitiendo pasar la salida de un cmdlet (los objetos .NET) a otro mediante el símbolo `|`.

Actualmente, son ampliamente utilizados por los programadores y se recomienda ampliamente por sus ventajas con respecto a CMD.

## Lista de Comandos Esenciales

A continuación, estarán los comandos esenciales para su uso día a día.

> [!NOTE]
> Cuando aparezcan 2 o más alias separados por una barra inclinada (`/`) significa que ambos alias **funcionan para el mismo cmdlet y tienen su misma funcionalidad**.

| Cmdlet                          | Alias                              | Función                                                                                                          |
| ------------------------------- | ---------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| ForEach-Object                  | % / foreach                        | Realiza una operación para cada elemento en una colección de objetos de entrada                                  |
| Where-Object                    | ?                                  | Selecciona objetos de una colección a partir del valor de sus propiedades                                        |
| Add-Content                     | ac                                 | Agrega contenido a un archivo (pueden ser palabras o datos)                                                      |
| Add-History                     | ahy                                | Añade comandos de PowerShell a la sesión actual                                                                  |
| Add-PSSnapIn                    | asnp                               | Añade uno o más snap-ins (funcionalidades adicionales) a la sesión actual de PowerShell                          |
| Get-Content                     | cat / gc                           | Muestra el contenido de un archivo                                                                               |
| Set-Location                    | cd / chdir                         | Cambia la localización de trabajo actual a otra específica (. es la carpeta actual)                              |
| Clear-Content                   | clc                                | Elimina el **contenido** de un elemento, pero **no elimina el elemento**. Usado para **archivos**                |
| Clear-Host                      | clear / cls                        | Limpia el display del programa del host (Limpia la terminal)                                                     |
| Clear-History                   | clhy                               | Elimina las entradas del historial de comandos                                                                   |
| Clear-Item                      | cli                                | Elimina el contenido de un elemento, pero no elimina el elemento. Usado para **variables o llaves de registros** |
| Clear-ItemProperty              | clp                                | Elimina el valor de la propiedad de un elemento, pero no elimina la propiedad como tal                           |
| Clear-Variable                  | clv                                | Elimina el valor de una variable                                                                                 |
| Clear-RecycleBin                |                                    | Limpia la papelera de reciclaje                                                                                  |
| Connect-PSSession               | cnsn                               | Reconecta las sesiones desconectadas                                                                             |
| Compare-Object                  | compare / diff                     | Compara dos conjuntos de objetos                                                                                 |
| Copy-Item                       | copy / cp / cpi                    | Copia un elemento de una localización a otra                                                                     |
| Copy-ItemProperty               | cpp                                | Copia la propiedad y el valor de una localización específica a otra                                              |
| Invoke-WebRequest               | curl / iwr                         | Obtiene el contenido de una página web en Internet                                                               |
| Convert-Path                    | cvpa                               | Convierte una ruta de PowerShell a una ruta de proveedor de PowerShell                                           |
| ConvertTo-HTML                  | cth                                | Convierte los resultados en archivos HTML de manera organizada                                                   |
| ConvertTo-XML                   |                                    | Representa un objeto en formato XML                                                                              |
| Debug-Process                   |                                    | Permite depurar procesos de PowerShell                                                                           |
| Disable-PSBreakpoint            | dbp                                | Deshabilita los _breakpoints_ en la consola actual                                                               |
| Remove-Item                     | del / erase / rd / ri / rm / rmdir | Elimina archivos y carpetas                                                                                      |
| Get-ChildItem                   | dir / gci / ls                     | Obtiene los archivos y carpetas en un disco de almacenamiento                                                    |
| Disconnect-PSSession            | dnsn                               | Desconecta una sesión                                                                                            |
| Enable-PSBreakpoint             | ebp                                | Habilita los _breakpoints_ en la consola actual                                                                  |
| Write-Output                    | echo                               | Envía los objetos específicos al siguiente comando. Si es el último comando, muestra los objetos en la consola   |
| Export-Alias                    | epal                               | Exporta la información de los alias actuales a un archivo                                                        |
| Export-Csv                      | epcsv                              | Convierte objetos en una serie de cadenas separadas por comas (CSV) y las almacena en un archivo CSV             |
| Export-PSSession                | epsn                               | Importa los comandos de otra sesión y las guarda en un módulo de PowerShell                                      |
| Enter-PSSession                 | etsn                               | Comienza una sesión interactiva con un computador remoto                                                         |
| Exit-PSSession                  | exsn                               | Termina una sesión interactiva con un computador remoto                                                          |
| Format-Custom                   | fc                                 | Usa una vista personalizada para aplicar un formato a la salida                                                  |
| Format-List                     | fl                                 | Formatea una salida como una lista de propiedades, las cuales aparecerán cada una en una línea nueva             |
| Format-Table                    | ft                                 | Formatea la salida como una tabla                                                                                |
| Format-Wide                     | fw                                 | Formatea los objetos como una tabla larga que muestra solamente una propiedad por cada objeto                    |
| Get-Alias                       | gal                                | Obtiene todos los alias de la sesión actual                                                                      |
| Get-PSBreakpoint                | gbp                                | Obtiene los _breakpoints_ establecidos en la sesión actual                                                       |
| Get-Command                     | gcm                                | Obtiene todos los comandos                                                                                       |
| Get-ComputerInfo                | gin                                | Muestra la información sobre las propiedades del sistema y del sistema operativo                                 |
| Get-Counter                     |                                    | Muestra datos de rendimiento                                                                                     |
| Get-PSCallStack                 | gcs                                | Muestra la pila de llamadas actual                                                                               |
| Get-PSDrive                     | gdr                                | Obtiene las unidades de almacenamiento de la sesión actual                                                       |
| Get-Help                        | help / man                         | Muestra la información acerca de los comandos y conceptos de PowerShell                                          |
| Get-History                     | ghy / h / history                  | Obtiene una lista de los comandos usados durante la sesión actual                                                |
| Get-Item                        | gi                                 | Obtiene archivos y carpetas                                                                                      |
| Get-Job                         | gjb                                | Obtiene trabajos en segundo plano de PowerShell que están ejecutándose en la sesión actual                       |
| Get-Location                    | gl / pwd                           | Obtiene información a cerca de la localización de trabajo actual o de una pila de localización                   |
| Get-Member                      | gm                                 | Obtiene las propiedades y métodos de los objetos                                                                 |
| Get-Module                      | gmo                                | Obtiene el módulo que ha sido importado o que puede ser importado en la sesión actual                            |
| Get-ItemProperty                | gp                                 | Obtiene las propiedades de un elemento específico                                                                |
| Get-Process                     | gps / ps                           | Obtiene los procesos que se están ejecutando en la computadora local o remota                                    |
| Group-Object                    | group                              | Agrupa objetos que contienen el mismo valor para propiedades específicas                                         |
| Get-PSSession                   | gsn                                | Obtiene las sesiones de PowerShell en computadoras locales y remotas                                             |
| Get-PSSnapIn                    | gsnp                               | Obtiene los complementos de PowerShell en la computadora                                                         |
| Get-Service                     | gsv                                | Obtiene los servicios en una computadora local o remota                                                          |
| Get-Unique                      | gu                                 | Devuelve elementos únicos de una lista ordenada                                                                  |
| Get-Variable                    | gv                                 | Obtiene las variables en la consola actual                                                                       |
| Get-WinEvent                    |                                    | Obtiene uno o varios registros de eventos de Windows                                                             |
| Get-WmiObject                   | gwmi                               | Obtiene las instancias de las clases de WMI o la información de las clases disponibles                           |
| Invoke-Command                  | icm                                | Ejecuta comandos en computadoras locales y remotas                                                               |
| Invoke-Expression               | iex                                | Ejecuta comandos o expresiones en la computadora local                                                           |
| Invoke-History                  | ihy / r                            | Ejecuta comandos a partir de un historial de sesión                                                              |
| Invoke-Item                     | ii                                 | Ejecuta la acción predefinida sobre el elemento especificado                                                     |
| Import-Alias                    | ipal                               | Importa una lista de alias de un archivo                                                                         |
| Import-Csv                      | ipcsv                              | Crea objetos con estilo de tabla a partir de los elementos en un archivo CSV                                     |
| Import-Module                   | ipmo                               | Añade módulos a la sesión actual                                                                                 |
| Import-PSSession                | ipsn                               | Importa comandos de otra sesión a la sesión actual                                                               |
| Invoke-RestMethod               | irm                                | Envía una solicitud HTTP o HTTPS a un servicio web RESTful                                                       |
| Invoke-WMIMethod                | iwmi                               | Llama a los métodos de Windows Management Instrumentation (WMI)                                                  |
| Stop-Process                    | kill                               | Detiene uno o más procesos que están ejecutándose                                                                |
| Out-File                        |                                    | Almacena los comandos de PowerShell utilizados para un resultado                                                 |
| Out-Printer                     | lp                                 | Envía las salidas a una impresora                                                                                |
| Measure-Object                  | measure                            | Calcula las propiedades numéricas de un objeto, y los caracteres, palabras y lineas de objetos _string_          |
| Move-Item                       | mi / move / mv                     | Mueve un item de una localización a otra                                                                         |
| New-PSDrive                     | mount / ndr                        | Crea unidades de red mapeadas temporales y persistentes                                                          |
| Move-ItemProperty               | mp                                 | Mueve una propiedad de una localización a otra                                                                   |
| New-Alias                       | nal                                | Crea un nuevo alias                                                                                              |
| New-Item                        | ni / md / mkdir                    | Crea un nuevo elemento                                                                                           |
| New-Module                      | nmo                                | Crea un nuevo módulo dinámico que existe únicamente en memoria                                                   |
| New-Object                      | no                                 | Crea instancias .NET y Component Object Model (COM)                                                              |
| New-PSSessionConfiguration-File | npssc                              | Crea un archivo que define una configuración de sesión                                                           |
| New-PSSession                   | nsn                                | Crea una conexión persistente a una computadora local o remota                                                   |
| New-Variable                    | nv                                 | Crea una nueva variable                                                                                          |
| Out-GridView                    | ogv                                | Manda la salida a una tabla interactiva en una ventana separada                                                  |
| Out-Host                        | oh                                 | Manda la salida a la línea de comandos                                                                           |
| Pop-Location                    | popd                               | Cambia la ubicación actual a la más reciente agregada a la pila (puede ser la predeterminada o una creada)       |
| Push-Location                   | pushd                              | Añade la ubicación actual a la cima de la pila de localización                                                   |
| Remove-PSBreakpoint             | rbp                                | Elimina los _breakpoints_ de la consola actual                                                                   |
| Receive-Job                     | rcjb                               | Obtiene el resultado de los trabajos en segundo plano de PowerShell en la sesión actual                          |
| Receive-PSSession               | rcsn                               | Obtiene los resultados de los comandos en sesiones desconectadas                                                 |
| Remove-PSDrive                  | rdr                                | Elimina unidades temporales de PowerShell y desconecta las unidades de red mapeadas                              |
| Rename-Item                     | ren / rni                          | Renombra un elemento en un proveedor de espacio de nombre de PowerShell                                          |
| Remove-Job                      | rjb                                | Elimina un proceso en segundo plano de PowerShell                                                                |
| Remove-Module                   | rmo                                | Elimina módulos de la sesión actual                                                                              |
| Rename-ItemProperty             | rnp                                | Renombra una propiedad de un elemento                                                                            |
| Remove-ItemProperty             | rp                                 | Elimina una propiedad y su valor de un elemento                                                                  |
| Remove-PSSession                | rsn                                | Cierra una o más sesiones de PowerShell                                                                          |
| Remove-PSSnapin                 | rsnp                               | Elimina un complemento de PowerShell de la sesión actual                                                         |
| Resume-Job                      | rujb                               | Reinicia un trabajo suspendido                                                                                   |
| Remove-Variable                 | rv                                 | Elimina una variable y su valor                                                                                  |
| Resolve-Path                    | rvpa                               | Resuelve los caracteres especiales en una ruta y muestra el contenido de la ruta                                 |
| Remove-WMIObject                | rwmi                               | Elimina una instancia de una clase WMI existente                                                                 |
| Restart-Computer                |                                    | Reinicia la computadora local o remota                                                                           |
| Restart-Service                 |                                    | Detiene o reinicia un servicio                                                                                   |
| Start-Job                       | sajb                               | Empieza un proceso en segundo plano de PowerShell                                                                |
| Set-Alias                       | sal                                | Crea o cambia un alias para un cmdlet u otro elemento de comandos en la sesión actual                            |
| Set-AuthenticodeSignature       |                                    | Dota una firma digital para proteger los archivos finales                                                        |
| Set-Service                     |                                    | Permite gestionar servicios (iniciar, detener, pausar o cambiar propiedades)                                     |
| Set-TimeZone                    | stz                                | Cambia la zona horaria de la computadora                                                                         |
| Start-Process                   | saps                               | Empieza uno o más procesos en la computadora local                                                               |
| Start-Service                   | sasv                               | Arranca uno o más servicios detenidos                                                                            |
| Start-Sleep                     | sleep                              | Pausa la ejecución de scripts y sesiones                                                                         |
| Set-PSBreakpoint                | sbp                                | Define un _breakpoint_ en una línea, comando o variable                                                          |
| Set-Content                     | sc                                 | Reemplaza el contenido de un archivo con contenido que el usuario defina                                         |
| Select-Object                   | select                             | Selecciona objetos o propiedades de objetos                                                                      |
| Set-Variable                    | set                                | Define el valor de una variable. Crea una variable si no existe la variable a definir                            |
| Show-Command                    | shcm                               | Crea comandos de PowerShell en una ventana de comandos gráfica                                                   |
| Set-Item                        | si                                 | Cambia el valor de un elemento por un valor definido por el usuario                                              |
| Test-Path                       |                                    | Verifica si existe una ruta (de archivo o carpeta). Devuelve Falso o Verdadero                                   |
| Test-Connection                 |                                    | Evalúa conexiones de red mediante ICMP                                                                           |

---

## Referencias

1. [Windows Learn - Windows Commands](https://learn.microsoft.com/es-es/windows-server/administration/windows-commands/windows-commands)
2. [Windows Learn - ¿Qué es PowerShell?](https://learn.microsoft.com/es-es/powershell/scripting/overview?view=powershell-7.6)
3. [Ionos - Comandos de PowerShell: Los 40 cmdlets más importantes](https://www.ionos.com/es-us/digitalguide/servidores/configuracion/powershell-befehle/).
4. [netwrix - PowerShell vs CMD: Key Differences, Use Cases, and Benefits](https://netwrix.com/en/resources/blog/powershell-vs-cmd/)
5. [Microsoft Blog - Table of Basic PowerShell Commands](https://devblogs.microsoft.com/scripting/table-of-basic-powershell-commands/)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
