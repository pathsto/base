# Más mezclas no son más personas (8 min)

Caso **ficticio**. Una empresa de colectivos sortea dos carteles entre 40 pasajeros, 20 y 20, para que suban por la puerta de adelante. Con el primero suben por ahí 13; con el segundo, 8. La diferencia es 5.

Con 40 tarjetas hay más de cien mil millones de repartos. En lugar de escribirlos todos, se mezcla muchas veces y se cuenta. El resultado es una **aproximación** al valor p.

## Cuánto baila la aproximación

Un programa calculó el valor exacto: 20,5 de cada 100. También calculó entre qué valores cae la aproximación en al menos 95 de cada 100 intentos:

| Mezclas por intento | Cuántas cuentan | En porcentaje |
|---|---|---|
| 20 | entre 1 y 8 | de 5 % a 40 % |
| 100 | entre 13 y 29 | de 13 % a 29 % |
| 1000 | entre 180 y 230 | de 18 % a 23 % |

La cuenta supone que cada mezcla es pareja y no depende de la anterior.

Con 20 mezclas, dos personas con las mismas tarjetas pueden anotar 5 % y 40 % sin que ninguna se haya equivocado. Veinte sirven para entender el método. Para informar un número, hacé muchas más.

Y si en 20 mezclas no sale ninguna, escribí «0 de 20». Eso no quiere decir que sea imposible: quizás con 1000 aparezcan varias.

## Lo que mil mezclas no arreglan

**Siguen siendo 40 pasajeros.** Pasar de 20 a 1000 mezclas deja más firme el valor p de *esta* prueba. No agrega información sobre los carteles. Para eso hacen falta más pasajeros.

**La mezcla imita un sorteo.** Si los grupos se armaron de otra forma, el valor p no alcanza para señalar al cartel. Supongamos que el primero se usó un lunes a la mañana y el segundo, un domingo. Un valor p chico diría que esa diferencia es rara en un reparto al azar. Pero lo que cambió pudo ser el cartel, el horario o el tipo de pasajero.

**Cada tarjeta es alguien que decide por su cuenta.** Si los 40 pasajeros fueran 10 familias que suben juntas, mezclar persona por persona rompería grupos que en la realidad van pegados. Habría que sortear y mezclar familias enteras.

## Para decidir

Caso **ficticio**. Una escuela pone un cartel en la entrada de primaria y otro en la de secundaria, para que las familias dejen la bicicleta en el bicicletero. La diferencia es grande y el valor p, muy chico. Alguien propone usar el cartel de primaria en las dos puertas. Pensá qué sabés, qué no sabés y qué harías antes. Después seguí con el chequeo.

## Para llevarte

- Mezclar las tarjetas repite el sorteo como si el cartel no cambiara nada. Así se ve qué diferencias da el azar solo.
- El valor p es la frecuencia de una diferencia igual o más grande, a favor de cualquiera, **si el cartel no cambia nada**. No es la probabilidad de que haya sido azar ni de que el cartel funcione.
- Un valor alto no prueba que los carteles den lo mismo. Puede ser que falten personas. Ningún umbral, tampoco el 5 %, separa por sí solo lo cierto de lo falso.
- Más mezclas afinan el número. No agregan personas ni reemplazan un sorteo que no se hizo.

> **Fuente:** que mezclar supone que las observaciones se pueden intercambiar, y que eso falla con familias, está contado con palabras propias a partir de [Statistical Thinking for the 21st Century, §9.3.5.4.1](https://statsthinking21.github.io/statsthinking21-core-spanish-site/hypothesis-testing.html), de Russell A. Poldrack, CC BY-NC 2.0. Solo enlace. Los casos y la tabla son propios.
