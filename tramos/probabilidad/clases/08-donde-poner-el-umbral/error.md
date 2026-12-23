# El informe de la caja (20 min)

**Ayuda permitida: sin ayuda, con papel y calculadora común.** Todo el caso es **ficticio**.

En las cajas de autoservicio de un supermercado, un programa le pone a cada compra un puntaje del 1 al 10. Avisa si el puntaje es **mayor o igual al umbral**, y entonces una persona controla la compra. Para probarlo se revisaron doce compras completas:

- Con error de cobro (4): puntajes 3, 6, 7 y 9.
- Sin error de cobro (8): puntajes 1, 2, 2, 4, 5, 5, 6 y 8.

Costos: controlar una compra sin error lleva 2 minutos. Un error de cobro que se escapa lleva 15 minutos de reclamos y ajustes.

Tasa base: en el supermercado tienen un error 4 de cada 100 compras.

| Umbral | Falsos positivos | Falsos negativos |
|---|---|---|
| 3 | 5 | 0 |
| 6 | 2 | 1 |
| 9 | 0 | 3 |

La tabla está bien. Con eso, una persona escribió un informe de ocho frases. **Dos tienen un error.**

1. Con umbral 6 hay cinco avisos, contando las dos compras que tienen justo 6 puntos.
2. Con umbral 6 se escapa una sola compra con error de cobro, que es la que tiene 3 puntos.
3. Al subir el umbral de 6 a 9 los falsos positivos bajan de 2 a 0 y los falsos negativos suben de 1 a 3.
4. El umbral 6 es mejor que el 3 sin mirar los costos: suma 3 errores contra 5.
5. En estas doce compras, con los costos dados, conviene el umbral 3: cuesta 10 minutos, contra 19 del 6 y 45 del 9.
6. En 1000 compras del supermercado, cada compra con error de la prueba representa a 10 y cada una sin error, a 120.
7. Con esa tasa base conviene el umbral 9, así que con el 9 se escapan menos errores de cobro que con el 6.
8. Antes de usar el umbral elegido hay que compararlo con otros en compras nuevas ya revisadas, porque salió de solo doce.

Para cada frase, escribí si la aceptás y por qué. En las dos que tienen un error, señalá qué parte está mal, **qué número del caso lo muestra** y cómo la corregirías. Antes de abrir la solución, anotá cuál te hizo dudar más.
