# El informe de las bicicletas (18 min)

**Ayuda permitida: sin ayuda.** Podés usar calculadora. Todo el caso es **ficticio**.

Un sistema de bicicletas compartidas quiere que más gente las deje bien trabadas. Sorteó 800 avisos entre dos mensajes, 400 y 400, cada uno a una persona distinta. Las trabaron bien 340 con el mensaje nuevo y 312 con el de siempre.

Antes de empezar, escribió que cambiaría el mensaje si el nuevo lograba al menos **5 puntos** más. Después, un programa hizo 1000 remuestras para armar el intervalo de la diferencia, nuevo menos siempre:

| Diferencia en puntos | 1,5 o menos | 1,75 | de 2 a 6,75 | 7 | de 7,25 a 12,5 | 12,75 | 13 o más |
|---|---|---|---|---|---|---|---|
| Remuestras | 21 | 8 | 466 | 33 | 446 | 6 | 20 |

El mismo programa armó un intervalo del 95 % para cada mensaje: de 81,25 % a 88,75 % con el nuevo y de 73,75 % a 82,25 % con el de siempre.

Con eso, una persona escribió un informe de nueve frases. **Tres tienen un error.**

1. En la prueba, el mensaje nuevo logró 7 bicicletas bien trabadas más por cada 100 avisos.
2. El intervalo del 95 % para la diferencia va de 1,75 a 12,75 puntos.
3. En cada remuestra, el programa juntó las 800 respuestas, las mezcló y las repartió en dos grupos de 400.
4. Con estos datos no queda asegurado que la mejora llegue a los 5 puntos que se habían fijado antes de empezar.
5. Los intervalos de cada mensaje se superponen un poco, así que los datos son compatibles con que no haya diferencia.
6. Si antes de la prueba se hubieran fijado 15 puntos, se podría decir que la mejora no llega a lo que importaba.
7. Una diferencia real de 3 puntos es compatible con estos datos.
8. Si antes de la prueba se hubieran fijado 10 puntos, se podría decir que la mejora no llega a lo que importaba.
9. Con 10.000 remuestras de estos mismos avisos, el intervalo tendría un ancho parecido.

Para cada frase, escribí si la aceptás y con qué cuenta o dato. En las tres que tienen un error, señalá qué parte está mal, **qué dato lo muestra** y cómo la corregirías. Antes de abrir la solución, anotá cuál te hizo dudar más.
