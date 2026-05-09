# COMANDOS ESENCIALES DE LA TERMINAL (POWERSHELL)

A diferencia de Command Prompt (cmd.exe), PowerShell cuenta con comandos Cmdlet (comandos compuestos por un verbo y un sustantivo, separados por guión de la siguiente manera: `Verbo-Sustantivo`; además de contar con parámetros opcionales, separados con un espacio). Son comandos livianos y más potentes que los nativos de Command Prompt debido a que, en lugar de devolver texto plano, devuelven **objetos .NET**, permitiendo la automatización de tareas administrativas, el manejo de configuraciones y el control sobre Windows y sus componentes.

Los cmdlet no distinguen entre mayúsculas y minúsculas (aunque hay que tener en cuenta que algunos valores y banderas **sí lo son**), tienen alias cortos para ser utilizados eficientemente y cuentan con el uso de `pipeline`, permitiendo pasar la salida de un cmdlet (los objetos .NET) a otro mediante el símbolo `|`.

Actualmente, son ampliamente utilizados por los programadores y se recomienda ampliamente por sus ventajas con respecto a CMD.

## Lista de Comandos Esenciales

A continuación, estarán los comandos esenciales para su uso día a día.

> [!NOTE]
> Cuando aparezcan 2 alias separados por una barra inclinada (`/`) significa que ambos alias **funcionan para el mismo cmdlet y tienen su misma funcionalidad**.

| Cmdlet         | Alias      | Función                                                                                 |
| -------------- | ---------- | --------------------------------------------------------------------------------------- |
| ForEach-Object | %          | Realiza una operación para cada elemento en una colección de objetos de entrada         |
| Where-Object   | ?          | Selecciona objetos de una colección a partir del valor de sus propiedades               |
| Add-Content    | ac         | Agrega contenido a un archivo (pueden ser palabras o datos)                             |
| Add-PSSnapIn   | asnp       | Añade uno o más snap-ins (funcionalidades adicionales) a la sesión actual de PowerShell |
| Get-Content    | cat        | Muestra el contenido de un archivo                                                      |
| Set-Location   | cd / chdir | Cambia la localización de trabajo actual a otra específica (. es la carpeta actual)     |

---

## Referencias

1. [Ionos - Comandos de PowerShell: Los 40 cmdlets más importantes](https://www.ionos.com/es-us/digitalguide/servidores/configuracion/powershell-befehle/).
2. [netwrix - PowerShell vs CMD: Key Differences, Use Cases, and Benefits](https://netwrix.com/en/resources/blog/powershell-vs-cmd/)
3. [Microsoft Blog - Table of Basic PowerShell Commands](https://devblogs.microsoft.com/scripting/table-of-basic-powershell-commands/)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.