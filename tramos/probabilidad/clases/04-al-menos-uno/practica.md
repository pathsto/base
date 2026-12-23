**Ayuda permitida:** sin ayuda en el primer intento de cada parte, con papel y calculadora común. Después, documentación: las dos páginas que se indican. No hace falta crear ninguna cuenta.

# Dos caminos para la misma cuenta

Todos los casos son **ficticios**. Antes de cada cuenta, anotá qué número esperás. No borres lo que te dio mal: tachalo y escribí al lado qué cambió. Redondeá los porcentajes a un decimal. Una diferencia en el último decimal está bien. Podés cortar al terminar cualquier parte y seguir otro día con lo que guardaste en «Para retomar».

## Primera parte: los socios de un club (25 min)

Un club tiene 120 socios. 54 usan la pileta, 45 usan el gimnasio y 18 usan las dos cosas.

1. Dibujá los dos conjuntos y escribí cuántas personas van en cada una de las cuatro zonas. Marcá con un color la zona que se cuenta dos veces si sumás 54 + 45.
2. Se elige un socio al azar, todos con la misma chance. Calculá P(usa la pileta o el gimnasio) con la regla de la adición. Comprobala sumando zonas del dibujo.
3. Calculá la probabilidad de que use **exactamente una** de las dos cosas y la de que no use **ninguna**.
4. Cada socio paga una sola cuota. 36 pagan la juvenil y 30, la de jubilados. Calculá la probabilidad de que pague una de esas dos. ¿Qué restaste? ¿Por qué?
5. Leé el §13.5.3 de [Introducción a la ciencia de datos](https://rafalab.dfci.harvard.edu/dslibro/probabilidad.html), de Irizarry. Son tres líneas. Escribí a qué zona de tu dibujo se refiere cuando habla de la intersección. Si la página no abre, usá la fórmula de la primera lectura.

**Para retomar:** guardá el dibujo con las cuatro zonas.

## Segunda parte: nadie coincide (30 min)

Leé «Estimación de la probabilidad» en [Paradoja del cumpleaños](https://es.wikipedia.org/w/index.php?title=Paradoja_del_cumplea%C3%B1os&oldid=176609898), hasta donde dice que para 23 personas da alrededor de 0,507. Podés saltear las fórmulas con el signo «!». Si la página no abre, seguí con el punto 2: trae lo que necesitás.

1. Anotá qué calcula primero, qué resta después, qué casos deja afuera y qué supone sobre los 365 días.
2. Ahora hacelo con meses. Hay cuatro personas y mirás en qué mes nació cada una. Suponé que los 12 meses son igual de probables y que el mes de una persona no depende de los meses de las demás. Antes de calcular, anotá: ¿creés que es más probable que al menos dos compartan mes, o que no?
3. Calculá la probabilidad de que las cuatro hayan nacido en meses distintos. La primera puede ser de cualquier mes: 12 de 12. A la segunda le quedan 11 de 12. Seguí vos y multiplicá.
4. Calculá la probabilidad de que al menos dos compartan mes.
5. ¿Con cuántas personas pasa de la mitad?
6. Nombrá una razón por la que la suposición de los meses no es exacta en la vida real.

**Para retomar:** guardá la frase que escribiste como complemento de «al menos dos comparten mes».

## Tercera parte: tres entregas (45 min)

Una panadería hace tres entregas cada mañana, en tres vehículos distintos. Según su registro, la 1 falla en el 10 % de las mañanas, la 2 en el 20 % y la 3 en el 30 %. Suponé que son independientes. Pensá en 1000 mañanas en las que todo sale como el promedio.

1. **Complemento.** Calculá en cuántas mañanas no falla ninguna y, con eso, en cuántas falla al menos una.
2. **Árbol.** Armá el árbol de ocho puntas, con la probabilidad en cada rama y las mañanas en cada punta. Sumá las puntas con al menos una falla y compará con el punto 1. Si no coincide, primero revisá que las ocho puntas sumen 1000. Si suman 1000, revisá qué puntas elegiste.
3. **Por cantidad.** ¿En cuántas mañanas falla exactamente una? ¿Exactamente dos? ¿Las tres?
4. **Conjuntos.** Dibujá tres círculos que se superpongan, uno por entrega, y ubicá las ocho puntas del árbol. Marcá qué zonas se cuentan dos veces y cuál se cuenta tres veces si sumás 100 + 200 + 300. Mostrá con números cómo pasás de 600 al resultado del punto 1.
5. **Sumar y restar de a pasos.** Usá la regla de la adición para «falla la 1 o la 2». Después usala otra vez entre ese resultado y la 3. ¿Da lo mismo?

**Para retomar:** guardá el árbol y el número del punto 1. Los vas a comparar.

## Cuarta parte: el mismo camión (35 min)

La panadería pasó a usar un solo camión para las tres. Durante 200 mañanas anotó qué entregas fallaron:

| Fallaron | Mañanas |
|---|---|
| Ninguna | 130 |
| Solo la 1 | 2 |
| Solo la 2 | 6 |
| Solo la 3 | 24 |
| La 1 y la 2, no la 3 | 2 |
| La 1 y la 3, no la 2 | 4 |
| La 2 y la 3, no la 1 | 20 |
| Las tres | 12 |

1. Comprobá que cada entrega sigue fallando en el 10 %, el 20 % y el 30 % de las mañanas.
2. Calculá en qué porcentaje de las mañanas falló al menos una, por dos caminos. ¿Alguno de los dos supone independencia?
3. Compará con la tercera parte. ¿Qué paso de aquella cuenta no describe estas mañanas? ¿Cuál sigue valiendo?
4. Sin mirar el registro, solo con 10 %, 20 % y 30 %: ¿cuál es el valor más bajo y cuál el más alto que podría tener «falla al menos una»? Contá una historia para cada extremo.
5. La encargada dice: «Con un solo camión estamos mejor: hay menos mañanas con alguna falla». Compará también en cuántas mañanas fallan las tres. ¿Qué le dirías?
6. Escribí una cosa que este registro **no** demuestra.

**Para retomar:** guardá tu respuesta a la encargada.

## Quinta parte: un caso sin preguntas guía (25 min)

Un comercio quiere avisar cuando se abre la puerta de atrás. Puso dos sensores conectados a la misma central. En 500 aperturas de prueba, el sensor 1 no avisó en 50, el sensor 2 no avisó en 50, y en 35 no avisó ninguno de los dos. El caso es para practicar la cuenta, no para elegir una alarma.

El vendedor escribió: «Cada sensor falla en 1 de cada 10 aperturas. Que fallen los dos es 1 en 100. Entonces, al menos uno avisa en el 99 % de las aperturas».

Escribí un dictamen de hasta media página: si firmarías esa frase, qué número pondrías vos, cómo lo comprobaste y qué supone. Alguien que no vio esta clase tiene que poder repetir tu cuenta. Antes de abrir la solución, anotá qué parte de tu dictamen te deja más dudas.

> **Fuentes:** la segunda parte adapta el método de [Paradoja del cumpleaños](https://es.wikipedia.org/w/index.php?title=Paradoja_del_cumplea%C3%B1os&oldid=176609898), de colaboradores de Wikipedia, versión del 5 de diciembre de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: meses en lugar de días y grupos chicos. El §13.5.3 de Irizarry, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es), solo se enlaza. El club, la panadería, el comercio y sus números son propios y ficticios.
