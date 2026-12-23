# Si las tres van en el mismo camión

La florería **ficticia** pone los tres ramos en un solo camión. Cada entrega sigue fallando en 200 de cada 1000 mañanas. ¿Sigue siendo 48,8 % la probabilidad de que falle al menos una?

No se puede saber con esos datos. El 0,8 × 0,8 × 0,8 suponía que saber qué pasó con unas no dice nada de las demás. Si comparten camión, puede decir mucho. Mirá dos casos extremos.

## Fallan siempre juntas

La única causa de falla es que el camión no arranca. Pasa en 200 de cada 1000 mañanas, y esas mañanas no llega ningún ramo. Las otras 800 llegan los tres.

Falla al menos una en 200 mañanas: **20 %**. Es menos que 48,8 %, porque todas las fallas caen en los mismos días.

## No fallan nunca juntas

Ahora el camión arranca siempre, pero en 600 de cada 1000 mañanas va lleno y deja un ramo afuera, uno solo. A cada dirección le toca quedarse sin ramo en 200 de esas mañanas, siempre distintas: 200 + 200 + 200 = 600.

Falla al menos una en 600 mañanas: **60 %**. Es más que 48,8 %, porque ninguna falla coincide con otra. En este caso la suma de la dueña es correcta.

| Cómo fallan | Ninguna falla | Al menos una falla |
|---|---|---|
| Independientes | 512 de 1000 | 488 de 1000 |
| Siempre juntas | 800 de 1000 | 200 de 1000 |
| Nunca juntas | 400 de 1000 | 600 de 1000 |

En las tres filas, cada entrega falla en 200 de cada 1000 mañanas. Lo que cambia es cuánto coinciden. Compartir camión no empuja siempre para el mismo lado: depende de **por qué** fallan.

## Qué se cae y qué queda en pie

- **Se cae** multiplicar 0,8 tres veces. Eso pedía independencia.
- **Queda en pie** 1 − P(ninguna). Fijate en la tabla: cada fila suma 1000. Si contaste las mañanas sin fallas en un registro, podés restar aunque compartan camión.
- **Quedan en pie los límites.** «Falla al menos una» nunca puede dar menos que la entrega que más falla, porque esas mañanas ya cuentan. Tampoco puede dar más que la suma de las tres. Si la suma pasa de 100 %, el límite es 100 %.

Ir en camiones distintos tampoco asegura que sean independientes. Una lluvia fuerte o una demora en el depósito pueden arruinar las tres entregas igual. Para saber cuánto coinciden hay que mirar un registro que anote las tres **cada mañana**, no un total por entrega.

## Decidí sin ayuda

Dos entregas ficticias comparten camión. La primera falla en 40 de cada 100 mañanas y la segunda, en 25 de cada 100. No hay registro de cuántas veces fallaron juntas. En tu hoja, anotá:

1. el valor más bajo y el más alto que puede tener «falla al menos una», con una historia para cada extremo;
2. cuánto daría si fueran independientes.

Guardá tus respuestas antes del chequeo.

## Para llevarte

- «Al menos uno» incluye que pasen dos, tres o todos.
- Al sumar, restá lo que contaste dos veces. Si dos cosas no pueden pasar a la vez, no hay nada que restar.
- P(al menos una) = 1 − P(ninguna) vale siempre. Multiplicar para obtener P(ninguna) pide independencia.
- Sin saber cuánto coinciden, decí un rango y no un solo número.

> **Fuente:** el cuidado de no multiplicar sin comprobar la independencia está en Rafael A. Irizarry, [Introducción a la ciencia de datos, §13.5.2](https://rafalab.dfci.harvard.edu/dslibro/probabilidad.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es): solo se enlaza y se cuenta con palabras propias. Los dos casos extremos, la tabla y los límites son desarrollo propio, contando mañanas.
