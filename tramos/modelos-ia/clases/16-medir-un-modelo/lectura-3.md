# ¿Y si hubieran tocado otros casos?

Caso ficticio. Dos modelos contestaron 12 preguntas. El 1 acertó 8 y el 2, 6. ¿Es mejor el 1, o le tocaron preguntas que le convenían?

Con las respuestas guardadas se puede probar. Se ponen los 12 casos en una bolsa, se saca uno, se anota y **se devuelve**. Se repite hasta tener 12. Algunos salen dos veces y otros no salen. Es el mismo método con que en estadística se calcula cuánto puede moverse un porcentaje, y se llama *bootstrap*. Acá se usa para contar otra cosa: en cuántos sorteos el que ganaba deja de ganar.

## Cada caso va con sus dos respuestas

Se sortean casos, no aciertos sueltos. Si sale el caso 7, cuentan las respuestas de los dos modelos al caso 7. Por eso solo mueven la diferencia los casos donde acertó uno y falló el otro:

| Qué pasó | Casos | Cambia la diferencia |
| --- | --- | --- |
| Acertaron los dos | 4 | no |
| Solo el 1 | 4 | suma 1 para el 1 |
| Solo el 2 | 2 | suma 1 para el 2 |
| Ninguno | 2 | no |

## Mil sorteos

Un programa hizo 1000 sorteos de 12 casos:

| Gana el 1 | Empatan | Gana el 2 | El 1 no gana |
| --- | --- | --- | --- |
| 746 | 104 | 150 | 104 + 150 = **254** |

En uno de cada cuatro sorteos, el que ganaba deja de ganar. La ventaja depende mucho de qué casos tocaron.

Ahora la misma proporción con diez veces más casos: 120 preguntas, 80 aciertos contra 60. El 1 deja de ganar en **2** de 1000. Lo que cambió fue la cantidad de casos. Hacer más sorteos con los mismos 12 no agrega ninguno.

## Una regla escrita antes

En esta clase usamos esta: **preferimos al que gana solo si deja de ganar en 25 sorteos o menos de cada 1000.** El 25 es una convención, no una ley. Otra persona puede pedir más o menos, si lo escribe antes de sortear.

25 de 1000 es 1 de cada 40: pedimos que la ventaja se pierda muy pocas veces. Ese número cuenta sorteos hechos con estos casos. **No es la probabilidad de que el otro modelo sea mejor.**

Si no se cumple, la conclusión es «con estos casos no alcanza para preferir uno». No es «son iguales»: podría haber una diferencia que tan pocos casos no dejan ver.

## Lo que el sorteo no puede saber

La bolsa tiene solo los casos que pusiste. Eso trae dos límites:

- **Pocos casos pueden parecer seguros.** Si en la bolsa no hay ningún caso donde solo acertó el 2, el 2 no gana en ningún sorteo. Eso puede ser porque hay pocos casos.
- **No dice nada de casos de otro tipo.** Si los 120 son sumas, mil sorteos de sumas no hablan de porcentajes. Tampoco avisa si los casos estaban en el entrenamiento: eso se revisa antes.

## Decidí antes de seguir

Caso ficticio, con otros dos modelos y números inventados. En 200 preguntas de horarios, P le gana a Q y deja de ganar en 9 de 1000 sorteos. Lo quieren usar para contestar reclamos. ¿Qué podés afirmar y qué falta medir? Guardá tu respuesta para el chequeo.

> **Fuente:** volver a sortear los propios datos, con repetición, está adaptado de [Introduction to Modern Statistics, sección 12.1](https://openintro-ims.netlify.app/foundations-bootstrapping), de Mine Çetinkaya-Rundel y Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen, comparación de dos modelos y casos propios. Los sorteos salen de un programa propio, con la semilla 16 y los casos en el orden de la tabla.
