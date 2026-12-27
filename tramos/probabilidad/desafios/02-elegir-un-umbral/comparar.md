La parte 1 trae resultados. Desde la parte 2 aparece la solución. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. La tabla

| Umbral | Falsos positivos, de 60 | Falsos negativos, de 20 | Costo en el monte | Costo en la llanura | Los dos campos |
|---|---|---|---|---|---|
| 1 | 60 | 0 | 1800 | 1920 | 3720 |
| 2 | 38 | 1 | 1240 | 1256 | 2496 |
| 3 | 23 | 2 | 890 | 816 | 1706 |
| 4 | 12 | 4 | 760 | 544 | 1304 |
| 5 | 5 | 8 | 950 | 480 | 1430 |
| 6 | 1 | 13 | 1330 | 552 | 1882 |
| 7 | 0 | 20 | 2000 | 800 | 2800 |

Los costos son horas por semana. **Si no te coinciden los errores,** revisá primero el puntaje igual al umbral: ese avisa. **Si coinciden los errores y no los costos,** revisá a cuántas colmenas representa cada una de la prueba:

| | Cada tranquila representa a | Cada una por enjambrar representa a |
|---|---|---|
| Monte | 900 ÷ 60 = 15 | 100 ÷ 20 = 5 |
| Llanura | 960 ÷ 60 = 16 | 40 ÷ 20 = 2 |

Una fila completa, el umbral 4 en el monte: 12 × 15 = 180 visitas de más y 4 × 5 = 20 colmenas sin aviso. 180 × 2 + 20 × 20 = 360 + 400 = 760.

## 2. La decisión

- **Monte: umbral 4**, con 760 horas. **Llanura: umbral 5**, con 480.
- **¿Uno o dos?** Con dos umbrales se gastan 760 + 480 = 1240 horas, más 30 de mantenerlos: 1270. Con uno solo, el mejor es el 4, con 1304. **Convienen dos**, por 34 horas por semana. Si la diferencia te parece chica para el trabajo que da, también podés recomendar el 4 en los dos campos, si decís que cuesta 34 horas más.

**A Nadia.** «Es cierto: con el 6, de 50 avisos son ciertos 35, 7 de cada 10. Con el 4 son ciertos 80 de 260, unos 3 de cada 10. Pero con el 6 enjambran sin aviso 65 de las 100 colmenas y con el 4, 20. Esas 45 cuestan 900 horas. El 6 ahorra 165 visitas de más, que son 330. Sale más caro: 1330 horas contra 760».

El porcentaje de avisos ciertos solo mira las colmenas con aviso. No cuenta las que se fueron en silencio.

## 3. Qué haría cambiar la elección

Hay muchas respuestas correctas. Estos son los bordes, redondeados. Cambia una sola cosa por vez:

| Campo | Pasa a convenir uno más bajo si… | Pasa a convenir uno más alto si… |
|---|---|---|
| Monte (4) | una colmena sin aviso cuesta más de 33 horas, o están por enjambrar más de 15 o 16 de cada 100 | una colmena sin aviso cuesta menos de 10,5 horas, o están por enjambrar menos de 5 o 6 de cada 100 |
| Llanura (5) | una colmena sin aviso cuesta más de 28 horas, o están por enjambrar más de 5 o 6 de cada 100 | una colmena sin aviso cuesta menos de 12,8 horas, o están por enjambrar menos de 2 o 3 de cada 100 |

Si elegiste el costo de la visita, da vuelta la dirección: una visita más cara empuja el umbral hacia arriba. Para comprobar tu cambio, rehacé la cuenta de tu umbral y la del vecino con el valor nuevo. También vale cambiar lo que cuesta mantener dos umbrales: si lleva más de 1304 − 1240 = 64 horas por semana, conviene uno solo, el 4.

**Qué supone.** Que el micrófono reconoce y se equivoca en cada campo en la misma proporción que en la prueba. Si en el monte hay más viento, más colmenas tranquilas pueden sacar puntajes altos. También supone que las tasas de 10 y de 4 valen para esa semana. Y la prueba tuvo solo 20 colmenas por enjambrar: con otras 20, los umbrales vecinos podrían cambiar de lugar.

## 4. Cómo decidir

- **Objetivo 1, logrado:** coinciden los siete pares de errores y los costos de los dos campos, y está escrita la cuenta de una fila.
- **Objetivo 2, logrado:** decís 4 y 5, comparás 1270 con 1304 (si recomendás otra cosa, decís cuántas horas más cuesta) y le contestás a Nadia con un número de costo o de colmenas sin aviso. Tu respuesta también dice que su 7 de cada 10 es cierto.
- **Objetivo 3, logrado:** tu cambio dice cuál, hacia dónde y con qué valor, y al rehacer la cuenta cambia tu elección. El supuesto nombra algo de las colmenas, los campos o la semana.

**Si alguno queda en «todavía no»,** corregí esa parte. Si necesitaste copiar, cerrá la solución y rehacela otro día, sin mirar.

**Si usás un asistente y te dice otra cosa,** pedile la cuenta de ese umbral y compará paso por paso con la fila completa de la parte 1.

> **Fuente:** el caso y los números son propios.
