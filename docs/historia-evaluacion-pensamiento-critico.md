# Historia de la evaluación de Pensamiento crítico

Para quien mantenga este repo. Cuenta qué pidió la evaluación en cada momento y por qué `lista_posiciones`, en `tramos/pensamiento-critico/tramo.json`, tiene solo dos versiones. No es material del tramo: el sitio no lo publica y no hay que enlazarlo desde sus páginas.

Las fechas son las de cada commit en `main`, en UTC. No dicen desde cuándo se vio cada cambio en el sitio.

## Las cuatro reglas

| Regla | Commit | Fecha (UTC) | Qué pedía |
|---|---|---|---|
| 1 | `b7de5b5a0361705983b1f53eccbef1142dc99336` | 15/12/2026 13:30:23 | Había una lista de 21 casillas, sin casos, y una prueba de 20 afirmaciones que se aprobaba con 16 puntos. Ninguna regla juntaba las dos cosas. |
| 2 | `eae3fb66baad025728fe97d6757bcfbd02341575` | 15/12/2026 14:39:46 | Los cinco criterios logrados en un caso y en su variante (A y A2, o B y B2), en días distintos, y la prueba aprobada con 16 de 20. |
| 3 | `67326e58fd89522434a0fc735bb9f6a0d9629cad` | 16/12/2026 01:17:39 | Lo mismo que la 2. Además, cada criterio de la prueba dice qué clases lo enseñan. |
| 4 | `bc941b6d769d9f282c334414e95ea5ae7aa3548d` | 23/12/2026 02:19:07 | Lo mismo que la 3, con al menos 2 puntos en cada criterio de la prueba. Es la que sigue vigente. |

En las reglas 1, 2 y 3, un criterio con menos de 2 puntos se marcaba para repasar «aunque el total apruebe». El mínimo por criterio no estaba escrito como condición para aprobar.

## El cambio de los casos A2 y B2

El commit `e6f662c56e583d00f6bae6f27e88a56b16aedfe3` (16/12/2026 01:00:55 UTC), entre las reglas 2 y 3, reemplazó las dos variantes por otras. Los casos A y B quedaron iguales. También cambió lo que había que reconocer en la pregunta 2:

| Variante | Antes | Después |
|---|---|---|
| A2 | Las viandas de una escuela. La conclusión no se seguía y había que encontrar varias fallas. | Los caños de una cooperativa de agua. La conclusión se sigue, con límites, y hay que explicar por qué y hasta dónde. |
| B2 | El horario de un equipo de natación. Había que nombrar las fallas, si las había. | El plazo de préstamo de una biblioteca. Además de nombrar las fallas, hay que decir si la conclusión podría ser cierta igual. |

Las citas, en los dos idiomas:

- **A2 antes.** ES: «Esta vez hay más de una falla: nombralas y mostralas con el caso.» EN: “This time there is more than one flaw: name them and show them with the case.”
- **A2 después.** ES: «Si no la hay, explicá qué hace que se siga y hasta dónde.» EN: “If there isn't, explain what makes it follow and how far.”
- **B2 antes.** ES: «¿Se sigue la conclusión? Si hay fallas, nombralas y mostralas con el caso.» EN: “Does the conclusion follow? If there are flaws, name them and show them with the case.”
- **B2 después.** ES: «Decí también si la conclusión podría ser cierta igual.» EN: “Also say whether the conclusion could be true anyway.”

No es otra regla que se pueda aplicar: las 21 casillas, los cinco criterios, la prueba y lo que se pedía para aprobar no cambiaron. Las casillas conservan su significado. Pero que un intento diga A2 o B2 no prueba que la persona haya resuelto el caso de hoy: pudo haber resuelto el anterior.

Por eso, en `tramo.json` el par de A lleva `"consigna_incierta": ["A2"]` y el de B, `"consigna_incierta": ["B2"]`. Con esa marca, el sitio avisa que no quedó registrado qué texto se resolvió, si el intento no guarda la huella del caso. Es solo un aviso: no cambia aprobados ni puntajes. A y B no la llevan porque ahí no se cambió un caso por otro.

## Cambios que no llevan versión

El commit `a2113327236c4f9885a9059fdf72092709b2325a` (23/12/2026 01:19:21 UTC) cambió, dentro de la evaluación, solo qué clases repasar. Sumó la clase 13 al criterio de evidencia y corrigió las clases que nombran tres explicaciones de la prueba. Las afirmaciones, las respuestas, las casillas, los casos y los puntajes siguieron iguales.

Tampoco llevan versión estos cambios, porque no cambian lo que pide cada casilla ni los puntos para aprobar:

- `17b6e457c63666704902f49211efb98179ef11e9` (23/12/2026 01:24:25 UTC): una afirmación de la prueba pasó a decir «el log (registro técnico)» en español.
- `340a1eb82965951e5ad097b3caa48460407744ec` (23/12/2026 01:41:40 UTC): la casilla c12 decía «(confirmado, probable o sin datos)» y pasó a «(por ejemplo, confirmado, probable, posible o sin datos)».
- `147ed61d5282bc4c52e911636ec3c5ccb3ee65e5` (23/12/2026 13:25:14 UTC): la regla dejó de nombrar las pruebas automáticas de los desafíos. Este tramo no tenía ninguna.
- `10df15b15a0eed82fcdbd770ab1cc4ba4444acbc` (26/12/2026 21:48:23 UTC): el banco pasó de 50 a 52 afirmaciones, y los cuatro casos suman qué es una fuente primaria o secundaria y qué es confirmación o anclaje.

## Qué no se sabe

- Qué versión del contenido estuvo publicada en cada momento de diciembre: no hay un registro que lo muestre.
- Qué mínimo por criterio aplicaba el sitio publicado en cada momento. En el código de la app, el mínimo de 1 está desde `0d840ce5b9bb55e9ead499a7c992649e45185b0b` (15/12/2026 17:32:20 UTC); antes no había ninguno. No hay registro de cuándo se publicó.
- Cuándo salió por primera vez pathsto.org.

Por eso, la fecha de un intento no alcanza para saber qué consigna se resolvió.

## Por qué hay solo dos versiones

La primera vez que se anotan versiones, la herramienta de la app acepta una sola evaluación anterior a la de hoy. GUFA aceptó estas dos como mapa operativo:

- **Versión 1:** la regla 3, con mínimo 1 por criterio. El contenido no escribía ese mínimo: 1 es el valor que la app de hoy usa cuando falta.
- **Versión 2:** la regla 4, con mínimo 2.

Eso no quiere decir que las reglas 1 y 2 sean equivalentes a la 3. Quedan documentadas acá y no en `lista_posiciones`.

`sin_version` vale 2 y es solo un mapa de posiciones: dice a qué casilla corresponde cada número de un intento que no trae versión. No dice qué evaluación hizo la persona, y un intento viejo no es evidencia de criterios nuevos.

Con este mapa, un intento sin versión que tiene solo la prueba, con 16 de 20, no aprueba por la regla 1: también faltan los casos. Si la persona ya tenía una aprobación guardada, se conserva.
