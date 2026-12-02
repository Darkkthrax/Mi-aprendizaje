# SINTAXIS DE MERMAID PARA MARKDOWN

## ¿Qué es Mermaid?

Es una herramienta de diagramación basado en JavaScript que permite crear diagramas dinámicamente. A partir de un código de Markdown, se realiza un diagrama en la visualización del código.

## ¿Cómo usarlo?

Para comenzar un diagrama, se utiliza un bloque ` ```mermaid ` en el que irá:

1. El tipo de diagrama
2. La secuencia lógica o estructura de cada diagrama

Ejemplo:

```mermaid
graph TD
A[Inicio] --> B[Proceso]
B --> C[Fin]
```

---

## Tipos de diagrama

En esta sección, se mostrarán los tipos más importantes de diagramas (al menos para programación)

### Diagrama de flujo (Flowchart)

Son diagramas ideales para **explicar la lógica de los programas**. Permite revisar los algoritmos y diagrama los procesos paso a paso.

#### Elementos

| Elemento          | Sintaxis    | Ejemplo         |
| ----------------- | ----------- | --------------- |
| Nodo              | `A[Texto]`  | Caja            |
| Flecha            | `-->`       | Conexión        |
| Decisión          | `{}`        | Condición       |
| Texto simple      | `()`        | Nodo redondeado |
| Texto en conexión | `\|Texto\|` | Descripción     |

#### Direcciones

| Tipo | Dirección            |
| ---- | -------------------- |
| TD   | Arriba -> abajo      |
| LR   | Izquierda -> derecha |

```mermaid
flowchart TD
    A(Start) --> B{Is it working?};
    B -->|Yes| C[Great!];
    B -->|No| D[Debug];
    C --> E(Deploy);
    D --> B;
```

#### Tipos de nodos

```mermaid
flowchart LR
    A[Rectángulo]-->B(Redondeado)
    B --> C{Decisión}
    C --> D[/Entrada/Salida/]
```

---

### Diagrama de secuencia (Sequence Diagram)

Diagramas ideales para **mostrar la interacción entre componentes**. Útil para explicar APIs o conexiones entre Backend y Frontend. Permite el flujo de requests

#### Elementos

| Elemento     | Sintaxis              |
| ------------ | --------------------- |
| Participante | `participant Usuario` |
| Mensaje      | `A->>B: mensaje`      |
| Respuesta    | `B->>A: respuesta`    |

```mermaid
sequenceDiagram
participant Usuario
participant Servidor

Usuario->>Servidor: Solicitud login
Servidor->>Usuario: Token JWT
```

---

### Diagrama de clases (Class Diagram)

Diagramas para **programación orientada a objetos (POO)**. Permite modelar las clases, los atributos y métodos.

#### Elementos

| Elemento  | Sintaxis       |
| --------- | -------------- |
| Clase     | `class Nombre` |
| Atributos | `+nombre`      |
| Métodos   | `+metodo()`    |
| Herencia  | `<\|--`        |

```mermaid
classDiagram

class Persona{
    +String nombre
    +int edad
    +saludar()
}

class Estudiante{
    +String carrera
}

Persona <|-- Estudiante
```

---

### Diagramas ER (Para bases de datos)

Permite **modelar bases de datos** y crear relaciones de tablas.

#### Elementos

| Elemento            | Sintaxis       |
| ------------------- | -------------- |
| Entidad             | `USERS`        |
| Relación 1 a 1      | `\|\|--\|\|`   |
| Relación 1 a muchos | `\|\|--o{`     |
| Campos              | dentro de `{}` |

```mermaid
erDiagram

USUARIOS{
    int id
    string name
}

ORDENES{
    int id
    int user_id
}

USUARIOS ||--o{ORDENES : hacen
```

---

### Diagramas de estados (State Diagrams)

Permite **modelar estados** de un sistema (Como logins, pedidos, videojuegos). Sirve para hacer diagramas de lógica en estados.

#### Elementos

| Elemento   | Sintaxis   |
| ---------- | ---------- |
| Estado     | `[Estado]` |
| Transición | `-->`      |

```mermaid
stateDiagram

[*]-->Login
Login-->Dashboard
Dashboard-->Logout
Logout-->[*]
```

---

### Diagramas de Gantt

Sirven para **planificar proyectos** y **roadmaps**.

```mermaid
gantt
title Proyecto Markdown
dateFormat DD-MM-YYYY

section Desarrollo
API:a1, 01-03-2026, 5d
GUI:a2, 02-03-2026, 3d
Base de datos:a3, after a1, 3d
```

---

### Diagrama de circular

Sirven para representar **porcentajes** en un diagrama circular:

```mermaid
pie
title Uso de Lenguajes
"Python" : 50
"JS" : 30
"C++" : 20
```

Para cambiar los colores de la gráfica por colores prediseñados, se puede agregar al inicio el comando `%%{init: {'theme': 'nombre_de_tema_prediseñado'}}%%`. Algunos temas prediseñados con los que cuenta mermaid son:

- **default:** Colores por defecto
- **neutral:** Escalas de grises
- **dark:** Colores para fondos oscuros
- **forest:** Escala de verdes

```mermaid
%%{init: {'theme': 'neutral'}}%%
pie
title Uso de Lenguajes
"Python" : 50
"JS" : 30
"C++" : 20
```

También se pueden cambiar los colores de la gráfica de manera personalizada de la siguiente manera:

```mermaid
%%{init{
    'theme' : 'base',
    'themeVariables': {
        'pie1' : '#ff0000',
        'pie2' : '#00ff00',
        'pie3' : '#0000ff'
    }
}}%%
pie
title Uso de Lenguajes
"Python" : 50
"JS" : 30
"C++" : 20
```
---

### Journey (UX)

Este tipo de diagramas permite crear un **diario de experiencia de usuario** en el que se puede graficar el nivel de gratificación (del 0 al 9) del usuario para cada una de las funciones y/o resultados que se presenten dentro de un programa. Pueden haber varios usuarios o sistemas interactuando en el diagrama. Sirve mucho para User Experiences (UX), análisis y métricas

```mermaid
journey
title Experiencia usuario
section Login
    Usuario entra: 9: Usuario
    Error login: 0: Usuario
```

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
