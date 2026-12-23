# ¿Qué cuenta hace falta?

En las otras clases sabías qué herramienta tocaba: era la del título. Acá nadie te lo dice. Te llega una salida rara y tenés que decidir qué mirar primero.

Conviene empezar por la pregunta y no por la herramienta:

| Lo que querés saber | Qué mirar | Clases |
| --- | --- | --- |
| Qué recibió el modelo | Los tokens, los que no están en su vocabulario y lo que quedó en la ventana | 2, 8, 13 y 14 |
| De dónde salió cada probabilidad | La tabla de pares, o los pesos de atención, los lugares y los puntajes | 1, 3, 7 y 9 a 12 |
| Cómo eligió | La más probable o un sorteo, y con qué temperatura | 4 y 7 |
| Cuánto se equivoca | La sorpresa, en el entrenamiento y en lo que no vio | 5, 6 y 8 |
| Si lo que dice es cierto | Una fuente de afuera | 15 |
| Si alcanza para preferirlo | Una referencia simple, los casos repetidos y los sorteos | 16 |

La cuenta de una fila no contesta la pregunta de otra. Una probabilidad de 0.9 no dice que la frase sea cierta. Un promedio bueno no dice qué entró en la ventana hoy.

## El modelo de esta clase

Caso ficticio. En un acuario, la cocina anota animales en una pizarra. El **último animal anotado** es el que come ahora. Un modelo chico recibe el aviso y calcula qué comida sigue: el pulpo come cangrejo y la foca, pescado.

Los números los elegí a mano, como si el modelo ya estuviera entrenado. Cada palabra es un token; es una simplificación. En toda la clase los decimales van con punto, como en Python, y se redondean a 3 al final de cada cuenta.

| Token | Key | Value |
| --- | --- | --- |
| `pulpo` | 3 | (4, 0) |
| `foca` | 3 | (0, 4) |
| `menú` | 1 | (0, 0) |

A la key se le suma un número según el **lugar** en el aviso: 0 en el primero, 1 en el segundo y 2 en el tercero.

Es más corto que el modelo de la clase 12. La query de `menú`, que siempre va al final, es 1, así que la comparación es la key con su lugar. Tampoco suma el vector propio de `menú` ni tiene capa de unidades, y solo calcula puntajes para tres salidas.

## Una predicción completa

El aviso es `pulpo foca menú`.

| Lugar | Token | Comparación | Potencia de 2 | Peso |
| --- | --- | --- | --- | --- |
| 1 | `pulpo` | 3 + 0 = 3 | 8 | 8/32 = 0.25 |
| 2 | `foca` | 3 + 1 = 4 | 16 | 16/32 = 0.5 |
| 3 | `menú` | 1 + 2 = 3 | 8 | 8/32 = 0.25 |

Cada value se multiplica por su peso y se suman: 0.25 × (4, 0) + 0.5 × (0, 4) + 0.25 × (0, 0) = **(1, 2)**.

Para cada salida se multiplica posición por posición, se suma y se reparte con potencias de 2:

| Salida | Su fila | Puntaje | Potencia de 2 | Probabilidad |
| --- | --- | --- | --- | --- |
| `cangrejo` | (2, −1) | 2 − 2 = 0 | 1 | 0.1 |
| `pescado` | (−1, 2) | −1 + 4 = 3 | 8 | 0.8 |
| `<fin>` | (0, 0) | 0 | 1 | 0.1 |

Si se elige siempre la más probable, sale `pescado`. Si se sortea, 1 de cada 10 veces sale `cangrejo`, y las cuentas del modelo están bien igual. **El mismo error puede venir de dos lugares distintos de la cadena.** De eso trata la próxima lectura.

> **Fuente:** el recorrido de tokens y lugares a puntajes y elección adapta, con palabras propias, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), de Dan Jurafsky y James H. Martin, §§7.1 y 7.4 a 7.6, en inglés (borrador del 19 de agosto de 2026; sin licencia abierta: solo enlace). El acuario, los números y las tablas son propios.
