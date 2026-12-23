# Tres papeles para una palabra

Vas a seguir un token, de punta a punta, por un modelo muy chico que ya está armado. En esta clase cada palabra es un token. Es una simplificación: los modelos que usás todos los días parten el texto en pedazos.

El modelo recibe `té pan primero` y calcula una probabilidad para cada token que podría seguir. Los números los elegí a mano para que respondiera cuál de las dos comidas vino primero. Un modelo real los ajusta con ejemplos.

Tres ideas, por si llegás directo a esta clase:

- **Tabla de pares:** predice con la última palabra sola. Después de `primero` da siempre lo mismo, sin importar qué había antes.
- **Atención** (*attention*): compara el último token con cada uno del texto, él incluido. Las comparaciones se pasan a pesos que suman 1, y con esos pesos se promedia.
- **Comparar dos vectores:** multiplicar posición por posición y sumar. (1, 2) con (3, 1) da 1 × 3 + 2 × 1 = 5.

## El vector y la posición

Cada token del vocabulario tiene su **vector**, una lista de dos números. Cada lugar del texto tiene otro. Se suman.

| Lugar | Token | Su vector | Posición (*position*) | Suma |
| --- | --- | --- | --- | --- |
| 1 | `té` | (2, 0) | (0, −1) | (2, −1) |
| 2 | `pan` | (−1, 0) | (0, 1) | (−1, 1) |
| 3 | `primero` | (0, 1) | (0, 0) | (0, 1) |

El primer número quedó para distinguir la comida. En el segundo entra el lugar. En un modelo entrenado nadie reparte los papeles así de prolijo.

## Pasar un vector por una tabla

De cada suma se sacan otros vectores con una tabla de dos filas. **Multiplicá la primera fila por el primer número, la segunda por el segundo, y sumalas.**

Hay tres tablas, y cada una da un papel distinto:

- **Query** (consulta): qué busca el token que se está siguiendo. Se compara con las keys.
- **Key** (clave): con qué comparan a cada token del texto.
- **Value** (valor): qué aporta cada token al promedio, una vez que tiene su peso.

| | Query | Key | Value |
| --- | --- | --- | --- |
| Fila 1 | (0, 1) | (0, 1) | (3, 0) |
| Fila 2 | (−1, 0) | (1, 0) | (0, 0) |

La key de `té`, que entra como (2, −1), es 2 × (0, 1) + (−1) × (1, 0) = **(−1, 2)**.

## De las comparaciones a los pesos

La query de `primero` es 0 × (0, 1) + 1 × (−1, 0) = (−1, 0).

| Token | Key | Comparación | Potencia de 2 | Peso |
| --- | --- | --- | --- | --- |
| `té` | (−1, 2) | (−1) × (−1) + 0 × 2 = 1 | 2 | 2/3 = 0.667 |
| `pan` | (1, −1) | −1 | 0.5 | 1/6 = 0.167 |
| `primero` | (1, 0) | −1 | 0.5 | 1/6 = 0.167 |

Para tener pesos positivos que sumen 1, se eleva 2 a cada comparación y se divide por el total, 3. Elevar 2 a −1 es partir 1 al medio: 0.5. En esta clase se redondea a 3 decimales, y una diferencia de 1 en el último vale.

`té` pesa más porque está en el lugar 1. En el primer número de su key quedó el −1 de la posición, y eso es lo que mira esta query.

## Por qué key y value van separados

La key de `té` empieza con −1, que salió del **lugar**. Su value es 2 × (3, 0) + (−1) × (0, 0) = (6, 0), que salió de la **comida**. Lo que sirve para elegirlo no es lo que hace falta llevarse. Si acá usaras la key también como value, el lugar quedaría en el primer número del promedio y la comida, en el segundo. Las unidades de este modelo esperan la comida en el primero, y con `té pan primero` ganaría `pan`.

Con otras unidades se podría arreglar, así que tener dos tablas no es la única salida. Lo que permite es elegir por una cosa y llevarse otra, y ajustar cada tabla sin tocar la otra.

> **Fuentes:** query, key y value como una búsqueda que devuelve un promedio con pesos adaptan [Dive into Deep Learning, §10.1](https://d2l.ai/chapter_attention/queries-keys-values.html), y la posición que se suma al vector, [§10.4.2](https://d2l.ai/chapter_attention/positional-information.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, base 2, tablas y ejemplo propios. Los tres papeles se contrastaron con [Speech and Language Processing, §7.1.1](https://web.stanford.edu/~jurafsky/slp3/), de Dan Jurafsky y James H. Martin, en inglés. Solo enlace.
