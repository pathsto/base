# Repetir el sorteo (9 min)

Caso **ficticio**. Una biblioteca quiere que le devuelvan los libros a tiempo. Escribe dos mensajes de aviso y sortea a 10 personas: 5 reciben el mensaje A y 5, el B. Esto pasó:

| | Devolvió a tiempo | No devolvió a tiempo | Total |
|---|---|---|---|
| Mensaje A | 4 | 1 | 5 |
| Mensaje B | 1 | 4 | 5 |

¿El mensaje A es mejor, o le tocaron de casualidad las personas que iban a devolver igual?

## Primero, una sola cuenta para comparar

Vamos a mirar la **diferencia**: cuántas devolvieron con A menos cuántas devolvieron con B. Acá es 4 − 1 = **3**. Si diera −3, la ventaja sería de B.

Podemos restar cantidades porque los dos grupos tienen 5 personas. Con grupos de distinto tamaño habría que restar porcentajes.

## Después, un mundo donde el mensaje no cambia nada

Supongamos que el mensaje da igual. Entonces cada persona habría hecho lo mismo con cualquiera de los dos. Hay 5 que devolvían y 5 que no, y lo único que decidió el azar fue **en qué grupo cayó cada una**.

Ese sorteo se puede repetir con tarjetas:

1. Escribí 5 tarjetas con «sí» y 5 con «no». Son las respuestas que hubo, y no se tocan.
2. Mezclalas y repartí 5 para A y 5 para B.
3. Calculá la diferencia y anotala.
4. Juntá todo y volvé a empezar.

Con tan pocas tarjetas no hace falta sortear: un programa puede escribir todos los repartos. Son 252, igual de probables si el sorteo es parejo.

| Diferencia, A menos B | −5 | −3 | −1 | 1 | 3 | 5 |
|---|---|---|---|---|---|---|
| Cuántos repartos | 1 | 25 | 100 | 100 | 25 | 1 |

## Qué repartos se cuentan

Queremos saber con qué frecuencia sale una diferencia **así**. Hay dos decisiones que tomar, y conviene tomarlas antes de ver el resultado:

- **Igual o más grande.** Si 3 nos llamó la atención, 5 nos habría llamado más. Contamos los dos.
- **A favor de cualquiera.** La biblioteca no sabía cuál de los mensajes iba a ganar. Un 4 a 1 para B la habría hecho dudar igual. Por eso también entran −3 y −5.

Son 25 + 1 + 1 + 25 = 52 repartos de 252: cerca de **21 de cada 100**.

Ese número se llama **valor p** (*p-value*). Es la frecuencia con la que sale una diferencia igual o más grande que la observada, **si el mensaje no cambia nada**. Con la notación de la probabilidad condicional:

P(diferencia de 3 o más, a favor de cualquiera | el mensaje no cambia nada) ≈ 0,21

La barra se lee «dado que», y lo que está a su derecha es lo que se da por supuesto.

Este método se llama **prueba de permutación** (*permutation test*). También vas a leer «prueba de aleatorización» (*randomization test*).

O sea: aunque los dos mensajes fueran iguales, uno de cada cinco sorteos daría una ventaja como esta. Con 10 personas, un 4 a 1 impresiona más de lo que prueba.

> **Fuente:** la idea de mezclar las respuestas y volver a repartirlas en dos grupos sigue el [§11.2 de Introduction to Modern Statistics](https://openintro-ims.netlify.app/foundations-randomization), de Mine Çetinkaya-Rundel y Johanna Hardin, en inglés, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen, otro caso y cuenta hacia los dos lados. La biblioteca y sus números son propios.
