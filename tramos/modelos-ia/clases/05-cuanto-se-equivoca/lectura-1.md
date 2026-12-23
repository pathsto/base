# Cuántas mitades hay hasta ahí

Caso ficticio. Un modelo de lenguaje muy chico leyó «el» y le dio una **probabilidad** a cada palabra que podía seguir. Es un número entre 0 y 1: cuanto más alto, más esperaba el modelo esa palabra. Las de todas las opciones suman 1.

| Después de «el» | gato | perro | tren | pan |
| --- | --- | --- | --- | --- |
| Probabilidad | 1/2 | 1/4 | 1/8 | 1/8 |

El texto seguía con «perro». ¿Cuánto se equivocó el modelo?

Un modelo de estos trabaja con **tokens**, los pedazos en que parte el texto. Acá cada palabra es un token, para simplificar. Los modelos grandes también usan pedazos de palabras.

## Una sola casilla

No alcanza con decir «falló, porque esperaba gato». También esperaba «perro», aunque menos. Si le hubiera dado 1/1000, la falla sería mucho mayor.

Por eso se mira **la probabilidad que le daba al token que de verdad siguió**. Acá, 1/4. Las otras casillas no entran en la cuenta de este token.

## La sorpresa

La **sorpresa** (*surprise*) es cuántas veces hay que partir 1 al medio para llegar a esa probabilidad. Se mide en **bits**: cada mitad es un bit.

| Siguió | Probabilidad | Cómo se llega | Sorpresa |
| --- | --- | --- | --- |
| gato | 1/2 | 1 → 1/2 | 1 bit |
| perro | 1/4 | 1 → 1/2 → 1/4 | 2 bits |
| tren | 1/8 | 1 → 1/2 → 1/4 → 1/8 | 3 bits |

Con «perro», el modelo tuvo 2 bits de sorpresa.

- Si le daba **1**, estaba seguro y acertó: 0 bits. No hubo que partir nada.
- **Menos probabilidad es más sorpresa.** Cada vez que la probabilidad baja a la mitad, se suma 1 bit.
- «Sorpresa» es el nombre de una cuenta. El modelo no siente nada.

## Cuando no cae justo

Supongamos que le daba 1/3. Un tercio está entre 1/2 y 1/4. Entonces la sorpresa está entre 1 y 2 bits: una mitad no alcanza y dos se pasan.

El valor intermedio sale de partir en pasos más chicos que una mitad. Esa cuenta ya está hecha en la tabla que viene ahora: para 1/3, cerca de 1,6 bits.

Antes de buscar en la tabla, decí siempre entre qué enteros tiene que caer. Si el número que encontraste no está ahí, leíste mal la fila o la columna.

> **Fuente:** la definición de sorpresa, el bit y la regla de que bajar a la mitad suma un bit están adaptados de [Information Theory, §25.1.1.1](https://d2l.ai/chapter_appendix-mathematics-for-deep-learning/information-theory.html), en *Dive into Deep Learning*, de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, explicación con mitades en lugar de la fórmula, y caso y tablas propios.
