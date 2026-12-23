# Lo que sabías antes y lo que sabés después

Caso ficticio, con números inventados. A una cancha entran 10.000 personas. Por lo que pasó en partidos anteriores, el club calcula que 200 llevan una bengala, 2 de cada 100. En la entrada hay un arco que detecta metal.

- Suena con 90 de cada 100 personas que llevan bengala, porque la bengala tiene una parte de metal.
- Suena también con 10 de cada 100 que no llevan, casi siempre por la hebilla del cinturón.

## Un caso resuelto

Repartí a las 10.000 personas en dos filas y calculá cada casillero.

| | Suena | No suena | Total |
|---|---|---|---|
| Con bengala | 180 | 20 | 200 |
| Sin bengala | 980 | 8.820 | 9.800 |
| Total | 1.160 | 8.840 | 10.000 |

1. **Antes del aviso**, de una persona cualquiera solo sabés la **tasa base** (*base rate*), cuántas llevan bengala en el total: 200 de 10.000, un 2 %. Es la **probabilidad a priori** (*prior probability*), lo que sabías antes del dato.
2. El arco suena. Ya no te importan las 10.000 personas, sino las 1.160 que lo hicieron sonar.
3. **Después del aviso**, entre esas 1.160 hay 180 con bengala: 180 ÷ 1.160 = 15,5 %. Es la **probabilidad a posteriori** (*posterior probability*), lo que sabés con el dato.

El aviso cambió mucho lo que sabías, de 2 % a 15,5 %. Igual, la mayoría de las personas que hacen sonar el arco no lleva bengala: son 980 de 1.160.

El silencio también es un dato. Entre las 8.840 personas que no lo hicieron sonar hay 20 con bengala, un 0,2 %.

En esta clase redondeamos los porcentajes a un decimal, y recién al final. Si te da distinto el último decimal, está bien.

## La misma tabla en una línea

El **teorema de Bayes** (*Bayes' theorem*) resume lo que acabás de hacer. A es «lleva bengala» y B es «el arco sonó».

**P(A | B) = P(B | A) × P(A) ÷ P(B)**

| Parte | Qué es en la tabla | Valor |
|---|---|---|
| P(A) | A priori: 200 de 10.000 | 2 % |
| P(B \| A) | Cuántas de las que llevan bengala hacen sonar el arco: 180 de 200 | 90 % |
| P(B) | Cuántas personas lo hacen sonar en total: 1.160 de 10.000 | 11,6 % |
| P(A \| B) | A posteriori: 180 de 1.160 | 15,5 % |

Con números: 0,90 × 0,02 ÷ 0,116 = 0,155. No hace falta que la memorices. En esta clase alcanza con la tabla, que además muestra de dónde sale cada número.

**Qué supone esta cuenta:** que el 2 % sirve para el partido de hoy, y que el 90 % y el 10 % valen para la gente que entra a esta cancha.

> **Fuente.** Fórmula y nombres «a priori» y «a posteriori» adaptados de [Teorema de Bayes](https://es.wikipedia.org/w/index.php?title=Teorema_de_Bayes&oldid=175677607), de colaboradores de Wikipedia, versión del 5 de octubre de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: dos sucesos en lugar de una lista, caso ficticio y tabla propia.
