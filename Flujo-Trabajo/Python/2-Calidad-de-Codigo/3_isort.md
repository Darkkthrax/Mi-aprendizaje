# Isort

Es una utilidad de Python que permite **ordenar las importaciones de librerías** dentro de los códigos. Cuando se tienen múltiples importaciones de diferentes librerías y están desordenadas, `isort` permite ordenarlas de manera legible y alfabéticamente, de manera que sea más comprensible cómo se están importando los módulos.

Permite el uso de pre-commit hooks (se hablará más adelante del tema), GitHub Actions y el formatter _black_, además de la creación de perfiles y configuraciones personalizadas.

> [!NOTE]
> Actualmente, `ruff` ha reemplazado a `isort` por su vasta cantidad de funcionalidades. Se explicará solo su funcionalidad fundamental.

---

## Instalación y Uso

Para instalar `isort`, basta con usar el comando `pip install isort`. Al instalarlo, se activará el comando `isort`.

Para utilizar el comando `isort`, se debe agregar la ruta en la que ordenará los archivos de Python de un directorio:

- `isort .` indica que todos los archivos Python del directorio actual (y sus subdirectorios) serán ordenados.
- `isort <archivo>` indica que se ordenará el archivo especificado.
- `isort <archivo1> <archivo2> ...` indica que se ordenarán todos los archivos especificados.
- `isort <ruta>` permite ordenar los archivos dentro un directorio o un archivo específico usando una ruta.

---

## Referencias

1. [Pypi - isort](https://pypi.org/project/isort/)
2. [isort Docs - Home](https://isort.readthedocs.io/en/latest/)

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/Darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
