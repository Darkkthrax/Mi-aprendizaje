# SINTAXIS DE MATH PARA MARKDOWN

## ¿Qué es Math?

Es una herramienta que permite crear y diseñar fórmulas matemáticas utilizando las sintaxis de MathJax o LaTeX. Permite documentar de mejor manera las fórmulas utilizadas dentro de los códigos, mejorando la legibilidad del código y la documentación de proyectos, haciendo que sea más fácil comprender la funcionalidad de un código o proyecto.

## ¿Cómo utilizarlo?

Para utilizarlo, hay 4 diferentes maneras:

### Notación en la misma línea

1. Para insertar una fórmula dentro de una línea que **NO** utiliza simbología nativa de Markdown, se colocan 1 **símbolo de dolar ($)** al inicio y al final de la fórmula:

Esta fórmula no tiene símbolos nativos de Markdown: \$E=mc^2$

Esta fórmula no tiene símbolos nativos de Markdown: $E=mc^2$

2. Para insertar fórmulas que contengan simbología nativa de Markdown, también se colocan 1 símbolo de dolar (\$) al inicio y al final de la fórmula, pero al inicio se coloca **después** del símbolo de dolar una **comilla simple de código (\`)** (con `alt + }`) de la siguiente manera: \$\`, y al final, se coloca **antes** del símbolo de dolar: \`$

Área de un círculo: \$\`A = \pi * r^2`$

Área de un círculo: $A = \pi \cdot r^2$

### Notación en un bloque diferente

3. Para crear un bloque con una expresión matemática, se utilizan **2 símbolos de dolar ($$)** al inicio y final de la expresión:

Fórmula de integral:

\$\$\int_{a}^{b} f(x)dx$$

$$\int_{a}^{b} f(x)dx$$

4. Se puede utilizar la expresión ` ```math ` para abrir un bloque de matemáticas. Para cerrarlo, se utilizan 3 comillas simples ` ``` `:

Fórmula de límite:

\```math
\lim_{x \to \infty} \frac{1}{x} = 0
\```

```math
\lim_{x \to \infty} \frac{1}{x} = 0
```

**NOTA:** Al hacer fórmulas por medio de bloques, siempre aparecerán centradas.

### Uso de símbolo de dolar dentro de línea

Para utilizar un símbolo de dolar ($) dentro de una función, se coloca una **barra inclinada invertida (\\)** antes del símbolo que irá antes:

raíz de $4:

\$\sqrt{\$4}: $\sqrt{\$4}$

---

## Operaciones básicas

Una vez visto cómo funciona, empezaremos con las funciones básicas:

1. **Suma:** Se coloca un valor (puede ser numérico o algebraico), el **símbolo de suma (+)** y otro valor cualquiera: \$\$ R = a + b $$

$$ R = a + b $$

2. **Resta:** Se coloca un valor cualquiera, un **guión (-)** como símbolo de sustracción y otro valor cualquiera: \$\$ R = a - b $$

$$ R = a - b $$

3. **Multiplicación:** Se coloca cualquier valor, se utiliza el elemento **\cdot** para crear un punto que represente la multiplicación (en lugar del asterisco) y luego otro valor cualquiera: \$\$ R = a \cdot b $$

$$ R = a \cdot b $$

4. **División:** Se utiliza el elemento **\frac**; en este caso, los valores irán dentro de llave, el primer valor será el numerador y el segundo valor será el denominador: \$\$ R = \frac{a}{b} $$

$$ R = \frac{a}{b} $$

### Agrupación de operaciones

Para cualquier operación o fórmula, se pueden agrupar operaciones y valores utilizando **paréntesis ()** para ordenar correctamente las operaciones que deben realizarse:

- Suma:

$$R=(a+b) + (c+d)$$

- Resta:

$$R=(a+b)-(c-d)$$

- Multiplicación:

$$R=(a+b)\cdot(c-d)$$

Para las fórmulas que contienen **llaves ({})** se pueden agrupar las operaciones directamente dentro de las llaves para que queden ordenados correctamente sin necesidad de usar paréntesis:

- División:

$$R=\frac{a+b}{c}$$

---

### Potencias y raíces

1. **Potencias:** Se utiliza el **acento circunflejo (o sombrerito ^)**, aparecen haciendo ` alt gr + { ` en teclados latinoamericanos. El primer valor será la base y el segundo valor será la potencia. Los valores pueden ser operaciones (agrupadas con paréntesis para la base, con llaves para el exponente) o números cualquiera:

$$2^3 = 8$$
$$x^2 = 9$$
$$(x + 5)^2$$
$$e^{x^2 + 3}$$

2. **Raíces:** Para hacer raíces, se utiliza el elemento **\sqrt**. Luego de escribir el elemento, se puede colocar un valor o una operación dentro de **llaves ({})**. Si se quiere cambiar el valor de la raíz, se debe colocar **entre el elemento y las llaves** un par de **corchetes ([])** y dentro, poner el nuevo valor de la raíz

$$\sqrt{a}$$
$$h=\sqrt{a^2 + b^2}$$
$$\sqrt[3]{2}$$
$$\sqrt[4]{x^3}$$

---

### Subíndices

Para colocar subíndices, se utiliza un **guión bajo (_)** después de un valor o una variable. Se pueden agrupar los subíndices utilizando **llaves**:

$$x_1, a_{i2}, i_{jk}$$

---

### Fracciones y combinaciones

1. Para crear las fracciones es **igual** que la división:

$$\frac{a}{b}$$

2. Para las combinaciones, se utiliza el elemento **\binom**. Utiliza 2 valores que irán **después del elemento** y ambos estarán entre **llaves por separado**. El primer valor representa la *población (n)* y el segundo valor representa la *muestra (k)*:

$$\binom{n}{k}$$

$$\binom{n}{k} = \frac{n!}{k!(n-k)!}$$

---

### Letras griegas

Para agregar letras griegas, se cuentan con elementos que representan cada una de las letras:

$$\alpha, \beta, \gamma, \delta, \theta, \lambda, \mu, \pi, \sigma, \omega$$

De izquierda a derecha: Alfa (\alpha), Beta (\beta), Gamma (\gamma), Delta (\delta), Theta (\theta), Lambda (\lambda), Mu (\mu), Pi (\pi), Sigma (\sigma) y Omega (\omega).

$$\theta = \frac{\pi}{2}$$

---

### Límites

Para representar límites, se cuenta con el elemento **\lim_**, cuenta con el guión bajo y se utiliza las **llaves** para colocar la variable y el valor al que tiende. Dentro de las llaves, primero se coloca la variable, luego el elemento **\to** para crear la flecha y por ultimo, el valor al que tiende (puede ser 0 o, para representar al infinito, se coloca el elemento **\infty**):

$$\lim_{x \to 0} \frac{\sin x}{x}$$

$$\lim_{x \to \infty} \frac{1}{x} = 0$$

---

### Derivadas

Se representan como una **fracción entre d y dx de una función**. Para colocar la f prima de una función, simplemente se coloca "f'(x)":

$$f'(x) = \frac{d}{dx} f(x)$$

$$f'(x) = \frac{d}{dx} x^2 = 2x$$

---

### Integrales

Se utiliza el elemento **\int** para crear una integral sin limites.

$$\int f(x)\,dx$$

Para crear una integral con límites, se coloca un **guión bajo (_)** inmediatamente después del elemento y se escriben los límites de la siguiente manera: a^b, donde "a" es el límite inferior y "b" es el límite superior:

$$\int_0^1 x^2 dx = \left[\frac{x^3}{3} \right]_0^1\,\left(\frac{1^3}{3} \right) - \left(\frac{0^3}{3}\right)  = \frac{1}{3} - 0 =\frac{1}{3}$$

**NOTA:** Para hacer que los corchetes y los paréntesis cubran todos los elementos, se colocan el atributo **\left** antes de abrir los paréntesis y corchetes, y el atributo **\right** antes de cerrarlos.

---

### Sumatorias y productorias

1. Para las sumatorias, se utiliza el elemento **\sum_** con el guión bajo para colocar el **valor inicial** utilizando **llaves** inmediatamente después del elemento. Luego, se coloca el **sombrerito (^)** y, entre llaves, se coloca el valor final de la sumatoria y, después, separado y por fuera de las llaves, la fórmula que le sigue.

$$\sum_{i=1}^{n} i$$

$$ \sum_{i=1}^{n} i = \frac{n(n+1)}{2}$$

2. Para las productorias, se utiliza el elemento **\prod_** con el guión bajo también colocar el **valor inicial** utilizando llaves, seguido por el **sombrerito** nuevamente para colocar el **valor final** entre llaves. Al igual que la sumatoria, se coloca la fórmula siguiente fuera de las llaves.

$$\prod_{i=1}^{n} i$$

---

### Matrices

Para crear matrices, se utilizan los elementos **\begin{bmatrix}** y **\end{bmatrix}**. Cada uno se utiliza para iniciar y terminar la matriz, respectivamente. Para separar cada elemento de una fila, se utiliza un **ampersand (&)** y para separar las filas, se utiliza **doble barra inclinada invertida** al final de cada una de las filas (excepto en la última).

$$\begin{bmatrix}
a & b \\
c & d
\end{bmatrix}$$

$$\begin{bmatrix}
1 & 2 \\
3 & 4
\end{bmatrix}$$

---

### Sistemas de ecuaciones

Se utilizan los elementos **\begin{cases}** y **\end{cases}**. Tienen la misma utilidad de iniciar y finalizar, respectivamente, los sistemas de ecuaciones. Al igual que en las matrices, para separar cada una de las ecuaciones se utilizan **dos barras inclinadas invertidas** al final de cada ecuación (excepto de la última).

$$\begin{cases}
x + y = 2 \\
x - y = 0
\end{cases}$$

---

### Paréntesis y corchetes dinámicos

Como vimos con las integrales, se utilizan los elementos **\left** y **\right** antes de abrir y cerrar paréntesis o corchetes, respectivamente, para que se adapten y se ajusten a su contenido.

$$\left( \frac{a}{b} \right)$$

$$\left[ x^2 \right]$$

---

### Funciones comunes

Algunas de las funciones comunes que se utilizan en matemáticas:

- Seno: $\sin(x)$
- Coseno: $\cos(x)$
- Tangente: $\tan(x)$
- Logaritmo natural: $\ln(x)$
- Logaritmo: $\log(x)$
- Euler elevado a x: $e^x$

#### Símbolos importantes a tener en cuenta

- Infinito: $\infty$
- Aproximado: $\approx$
- Diferente: $\neq$
- Mayor o igual: $\ge$
- Menor o igual: $\le$
- Pertenece: $\in$
- No pertenece: $\notin$

---

### Probabilidad y estadística

Para los símbolos de probabilidades:

- Probabilidad de ocurrencia de un evento A: $P(A)$
- Probabilidad de condicional de un evento A: $P(A \mid B)$
- Valor esperado (o esperanza) de un valor aleatorio: $\mathbb{E}[X]$
- Varianza: $\text{Var}(X)$

---

### Texto dentro de una fórmula

Se utiliza el elemento **\text{}**, dentro de las llaves va el texto a mostrar **dentro de la fórmula**.

$$\text{El valor de X es: }5$$

Un pequeño tip es utilizar el una **barra inclinada invertida con una coma (\\,)** para separar un poco las fórmulas o valores que puedan estar muy juntos para que sean más legibles.

---

© 2026 Jerónimo Orozco Urrego | [Darkkthrax (GitHub)](https://github.com/darkkthrax)

Este documento está licenciado bajo [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) — Puedes compartirlo libremente dando crédito, sin fines comerciales y sin modificarlo.
