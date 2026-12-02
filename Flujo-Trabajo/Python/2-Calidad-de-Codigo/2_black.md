# Black

Es un formateador (_formatter_) de código que **organiza la presentación y la estructura** del código de manera automática, permitiendo tener un código limpio y legible, siguiendo el estándar de organización **PEP 8**.

Ha sido una de las utilidades más utilizadas e importantes al crear código de Python por su facilidad de uso y su automatización.

> [!NOTE]
> Actualmente, `black` está siendo reemplazado por `ruff` debido a que es más rápido y cuenta con más funcionalidades. Solo se mencionarán las funcionalidades principales de `black`.

---

## Instalación y uso

Para instalar `black`, se utiliza el comando `pip install black`.

> [!TIP]
> Si se quieren formatear **cuadernos de Jupyter**, se instala mediante `pip install black[jupyter]`.

Una vez instalado, se habilita el comando `black` para formatear código. Para usarlo, basta con agregar el archivo, el directorio o la ruta que contenga el o los archivos a formatear:

- `black <archivo>` formatea el archivo especificado.
- `black <directorio>` formatea los archivos del directorio (y sus subdirectorios).
- `black <ruta>` formatea los archivos o el directorio (y sus subdirectorios) mediante una ruta dada.

---

## Referencias

1. [GitHub - Repositorio de Black](https://github.com/psf/black)
2. [Black Docs - Home](https://black.readthedocs.io/en/stable/?st_source=ai_mode#)
3. [Black Docs - The basics](https://black.readthedocs.io/en/stable/usage_and_configuration/the_basics.html)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/Darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
