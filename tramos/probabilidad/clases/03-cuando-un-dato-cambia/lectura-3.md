# Cuando el dato no cambia nada (10 min)

Caso **ficticio**. Una panadería anotó 200 compras: con qué se pagó y si la persona trajo su bolsa. A es «trajo bolsa» y B es «pagó con tarjeta».

| | Trajo bolsa | No trajo | Total |
|---|---|---|---|
| **Tarjeta** | 20 | 60 | 80 |
| **Otro medio** | 30 | 90 | 120 |
| **Total** | 50 | 150 | 200 |

Sin saber nada, P(A) = 50/200 = 25 %. Si sabés que pagó con tarjeta, P(A | B) = 20/80 = 25 %. Cambió el total, cambió la parte y la probabilidad quedó igual. Enterarte del medio de pago no te dice nada sobre la bolsa.

Eso es ser **[independientes](https://es.wikipedia.org/wiki/Independencia_(probabilidad))** (*independent*): P(A | B) = P(A). Entonces la regla de la multiplicación se acorta, porque en lugar de la condicional podés poner P(A):

$$
P(A \text{ y } B) = P(A) \times P(B) \quad \text{solo si son independientes}
$$

Acá da 0,25 × 0,40 = 0,10, y la tabla dice lo mismo: 20 de 200.

En la oficina de antes, esa cuenta corta fallaba. 0,20 × 0,30 = 0,06 anuncia 12 personas de 200. En la tabla hay 36.

Dos cuidados:

- **Independientes no es «sin casos en común».** Si dos cosas nunca pasan juntas, saber que pasó una te asegura que la otra no. Es un dato que cambia la probabilidad de la otra: la lleva a cero.
- **En datos reales casi nunca da igual hasta el último decimal.** En esta clase decimos si son independientes *en la tabla*, es decir, al elegir un caso al azar de ella. Cuánta diferencia puede deberse al azar es otra pregunta.

## Una multiplicación que llegó a un juicio

Este caso es **real**. En un juicio por un robo, en California, en la década de 1960, declaró un docente de matemática y explicó la regla corta. La fiscalía propuso una probabilidad para cada uno de seis rasgos que, según los testigos, tenían la pareja que huyó y su auto. Entre ellos, 1/4 para el bigote y 1/10 para la barba. Al multiplicar los seis, llegó a «una en 12 millones». Hubo condena.

En 1968, la Corte Suprema del estado anuló la condena que revisaba. Sobre la cuenta señaló dos defectos:

1. **Nadie mostró de dónde salían los números.** No había datos que respaldaran ese 1/4 ni ese 1/10.
2. **Nadie probó que los rasgos fueran independientes.** La sentencia señala que tener barba y tener bigote son categorías que se superponen. Si la mayoría de los hombres con barba que consideraba la cuenta tenía también bigote, dice, no hay base para multiplicar 1/4 por 1/10.

La sentencia señala también un error en cómo se interpretó el resultado, que esta clase no trata. No dice quién cometió el robo: dice que la culpabilidad no se podía decidir así.

¿Cuánto puede cambiar la cuenta? Tomemos 1000 hombres **inventados**, 250 con bigote y 100 con barba. La regla corta da 1/4 × 1/10 = 1/40, es decir, 25 con las dos cosas. Si 90 de los 100 que tienen barba tuvieran también bigote, serían 90. El 90 es un número inventado para ver el efecto; el dato real no lo tenía nadie.

## Antes de multiplicar

1. ¿Tenés la tabla? Contá la celda y dividí por el total. No hace falta multiplicar.
2. ¿Tenés una condicional? Multiplicala por la probabilidad de **su** dato.
3. ¿Tenés solo P(A) y P(B)? Escribí por qué el dato no cambiaría nada. Si no tenés una razón o una tabla que lo muestre, la cuenta queda sin hacer y anotás qué dato falta.

## Decidí sin ejemplo resuelto

Caso **ficticio**. Un museo registró 150 visitas. En 45 hubo una compra en la tienda. 50 visitas fueron de grupos escolares y, de esas, 15 compraron. En 60 se usó la audioguía y, de esas, 30 compraron.

Decidí en papel: ¿«compró» es independiente de «grupo escolar» en este registro? ¿Y de «usó la audioguía»? Guardá las fracciones para el chequeo.

## Para llevarte

- El dato elige el total: P(A | B) se cuenta solo entre los casos donde B se cumple.
- P(A | B) y P(B | A) comparten la parte y dividen por totales distintos.
- Para que pasen las dos cosas, multiplicá la probabilidad de una por la condicional de la otra que toma a la primera como dato.
- Multiplicar P(A) por P(B) directamente supone independencia, y eso hay que mostrarlo.

> **Fuentes:** la definición de independencia está adaptada de los colaboradores de Wikipedia, [Independencia (probabilidad)](https://es.wikipedia.org/w/index.php?title=Independencia_(probabilidad)&oldid=173106460), versión del 22 de abril de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen y ejemplos propios. El juicio está contado con palabras propias a partir de la [sentencia de la Corte Suprema de California del 11 de marzo de 1968](https://scocal.stanford.edu/opinion/people-v-collins-22583) (68 Cal.2d 319), en inglés, consultada el 23 de diciembre de 2026. La panadería, los 1000 hombres y el museo son ficticios.
