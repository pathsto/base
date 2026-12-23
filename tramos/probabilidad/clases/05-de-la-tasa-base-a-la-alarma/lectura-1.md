# ¿Qué quiere decir que se encienda la luz?

Caso ficticio. En los molinetes de una terminal de ferris, un lector controla el pase de cada persona. Cuando lo toma por vencido, enciende una luz. De una prueba anterior se sabe esto:

- De cada 100 personas con el pase vencido, la luz se enciende con 90.
- De cada 100 personas con el pase al día, se enciende por error con 5.

La luz se enciende con Vera. ¿Qué tan probable es que su pase esté vencido? Con esos dos datos no se puede saber. Falta uno: cuánta gente viaja con el pase vencido. Esa es la **tasa base** (*base rate*): qué parte del grupo tiene lo que se busca, antes de mirar ningún aviso. En esta terminal, una revisión a mano de la semana pasada encontró 2 de cada 100.

## Un caso resuelto

Imaginá que pasan 1.000 personas y contalas.

1. **Separá con la tasa base.** 2 de cada 100 son 20 personas con el pase vencido. Las otras 980 lo tienen al día.
2. **Repartí a las 20.** La luz se enciende con 90 de cada 100: 18 personas. Con las otras 2, no.
3. **Repartí a las 980.** Se enciende por error con 5 de cada 100: 49 personas. Con las otras 931, no.
4. **Sumá cada fila.** Hay 18 + 49 = 67 avisos y 2 + 931 = 933 personas sin aviso.

| | Pase vencido | Pase al día | Total |
|---|---|---|---|
| **Avisa** | 18 | 49 | 67 |
| **No avisa** | 2 | 931 | 933 |
| **Total** | 20 | 980 | 1.000 |

Las cuatro casillas del medio tienen nombre.

- **Verdadero positivo** (*true positive*): avisa y el pase está vencido. Son 18.
- **Falso positivo** (*false positive*): avisa y el pase está al día. Son 49.
- **Falso negativo** (*false negative*): no avisa y el pase está vencido. Son 2.
- **Verdadero negativo** (*true negative*): no avisa y el pase está al día. Son 931.

«Positivo» quiere decir que hubo aviso, no que sea una buena noticia. «Falso» quiere decir que el lector se equivocó.

## Dos preguntas que se confunden

**De las 20 personas con el pase vencido, ¿con cuántas avisa?** Con 18: el 90 %. Habla de cuánto reconoce el lector.

**De las 67 personas que recibieron el aviso, ¿cuántas tienen el pase vencido?** 18: el 27 %. Es la pregunta de Vera.

El 18 es el mismo. Cambia el grupo entre el que se cuenta, que es el número por el que se divide. En símbolos, P(A | B) se lee «probabilidad de A dado B», y B, lo que va después de la barra, es ese grupo.

- P(aviso | vencido) = 18 / 20 = 90 %
- P(vencido | aviso) = 18 / 67 ≈ 27 %

Hay un tercer número que también se confunde con la respuesta. El lector acierta con 18 + 931 = 949 personas de 1.000, casi el 95 %. Ese número junta a todas las personas, y la mayoría nunca recibió un aviso.

El aviso igual informa. Antes de la luz, el pase de Vera tenía 2 chances en 100 de estar vencido. Después, unas 27.

## Qué supone la cuenta

- Que hoy viaja gente parecida a la de la semana pasada: de ahí sale el 2 de cada 100.
- Que Vera pasó como cualquiera. Si la mandaron a ese molinete porque su pase parecía viejo, su grupo es otro.
- Que son cantidades esperadas, es decir, promedios. Un día real puede haber 14 avisos ciertos, o 21.

En esta clase los porcentajes se redondean al entero más cercano, salvo que se indique otra cosa. Si te da una diferencia en el último decimal, vale.

> **Fuente.** La cuenta con personas en lugar de fórmulas adapta el ejemplo de los conductores de [Falacia de la frecuencia base](https://es.wikipedia.org/w/index.php?title=Falacia_de_la_frecuencia_base&oldid=170569549), de los colaboradores de Wikipedia, versión del 19 de noviembre de 2025, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: otro caso, ficticio, con falsos negativos y con la tabla de cuatro casillas.
