# ¿Todos los casos pesan lo mismo?

Contar casos sirve para calcular una probabilidad con una división:

$$
P(A) = \frac{\text{casos en los que pasa } A}{\text{todos los casos}}
$$

P(A) se lee «probabilidad de A». La división vale **solo si todos los casos son igual de probables**. Si no lo son, la cuenta da un número prolijo y equivocado.

## Dos dados

Tirás un dado rojo y uno azul y sumás. Las sumas van de 2 a 12: son 11. ¿La probabilidad de sumar 7 es 1 de 11?

Para saberlo hay que mirar de dónde sale cada suma. Suponé que cada dado es parejo, o sea que sus seis caras son igual de probables, y que un dado no influye en el otro. Entonces los 36 pares de caras son igual de probables. Cada casilla es un par y muestra su suma.

| rojo \ azul | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| **1** | 2 | 3 | 4 | 5 | 6 | 7 |
| **2** | 3 | 4 | 5 | 6 | 7 | 8 |
| **3** | 4 | 5 | 6 | 7 | 8 | 9 |
| **4** | 5 | 6 | 7 | 8 | 9 | 10 |
| **5** | 6 | 7 | 8 | 9 | 10 | 11 |
| **6** | 7 | 8 | 9 | 10 | 11 | 12 |

El 7 está en 6 casillas y el 2, en una sola. P(suma 7) = 6/36, unas 17 de cada 100 tiradas. P(suma 2) = 1/36, unas 3 de cada 100. Las 11 sumas están bien contadas. Lo que falla es darles el mismo peso.

Los colores ayudan a ver algo más: rojo 3 y azul 4 no es la misma casilla que rojo 4 y azul 3. Aunque los dos dados fueran blancos, las dos cosas podrían pasar. «Un 3 y un 4» sale de dos casillas. «Dos veces 3» sale de una.

## ¿Con orden o sin orden?

Para calcular una probabilidad, elegí la lista en la que todos los casos pesan igual.

- **Dos dados.** Sin mirar el orden hay 21 pares, pero no pesan igual: los dobles salen de una casilla y los demás, de dos. Usá los 36.
- **Dos personas distintas sorteadas entre cuatro.** Las 6 parejas salen todas de dos casillas, así que pesan igual. Podés dividir por 6 parejas o por 12 pares ordenados y te da lo mismo.

Lo que no podés hacer es mezclar: si contás los casos favorables sin orden, contá también el total sin orden.

## ¿Y cómo sé que pesan igual?

Hace falta una razón, y conviene escribirla: el dado es parejo, los papelitos son iguales y están mezclados. Sin una razón, contar no alcanza. Un tren llega a horario o no llega a horario. Son dos casos, y eso no dice que llegue a horario la mitad de las veces. Para saberlo hay que mirar un registro de viajes.

Antes del chequeo, volvé al cartel de la feria de la pregunta previa. Buscá en la tabla las casillas que ganan y contalas.

## Para llevarte

- Un orden fijo (lista, tabla o árbol) le da a cada caso un solo lugar. Multiplicá solo si de todas las ramas sale la misma cantidad.
- Si elegís varias veces del mismo grupo, preguntá antes de contar si se puede repetir y si importa el orden.
- Si no importa el orden, buscá el caso que contaste dos veces.
- Dividir casos favorables por casos totales vale solo si todos pesan igual. Escribí por qué lo suponés.

> **Fuentes:** la suma de dos dados con 36 pares y la condición de que los resultados sean igual de probables están adaptadas de [Sample space](https://en.wikipedia.org/w/index.php?title=Sample_space&oldid=1361460384), sección «Equally likely outcomes», en inglés, de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). La misma condición está en el resumen de [Grado 7, unidad 8, lección 9](https://im.kendallhunt.com/MS_ES/students/2/8/9/index.html), de Illustrative Mathematics y Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, tabla, dados de colores y ejemplos propios.
