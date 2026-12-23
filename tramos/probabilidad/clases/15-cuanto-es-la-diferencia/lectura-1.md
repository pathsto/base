# Una bolsa para cada grupo (9 min)

Caso **ficticio**. Una tienda en línea quiere que alguien esté en casa cuando llega el pedido. Sorteó 200 pedidos en dos grupos de 100. En uno mandó un aviso con el horario; en el otro, no.

| | Entregado en la primera visita | Total |
|---|---|---|
| Con aviso | 78 | 100 |
| Sin aviso | 64 | 100 |

La diferencia es 78 % − 64 % = **14 puntos porcentuales** (*percentage points*): 14 pedidos más de cada 100. No se dice «14 % más», porque eso compararía con el 64: sería pasar de 64 a 73.

Restamos porcentajes y no cantidades para que la cuenta sirva también con grupos de distinto tamaño.

## Dos preguntas distintas

«¿Pudo ser azar?» se contesta juntando las respuestas y repartiéndolas de nuevo, como si el aviso no cambiara nada. Esa cuenta no dice **de cuánto** es la diferencia en todos los pedidos. Los 14 puntos son de esta muestra, y con otros 200 pedidos podría salir otro número.

Para esa pregunta usamos el **bootstrap**: volver a muestrear los datos que ya tenemos. Como hay dos grupos, hacen falta **dos bolsas**.

1. En la bolsa «con aviso» poné 100 papelitos, con 78 marcados. En la bolsa «sin aviso», otros 100, con 64 marcados.
2. De la primera, sacá un papelito, anotalo, **devolvelo** y mezclá, hasta tener 100 anotaciones. Hacé lo mismo con la segunda.
3. Pasá cada conteo a porcentaje y restá, siempre en el mismo orden: con aviso menos sin aviso.
4. Repetí muchas veces.

¿Por qué no una sola bolsa? Porque se perdería lo que distingue a los grupos, y las diferencias girarían alrededor de 0. Con dos bolsas, giran alrededor de 14.

Un programa escrito para esta clase lo hizo 1000 veces. Las primeras diez diferencias fueron:

16, 10, 11, −3, 16, 15, 11, 10, 15, 5

El −3 quiere decir que en esa remuestra ganó el grupo **sin** aviso por 3 puntos.

## De mil diferencias a un intervalo

| Diferencia en puntos | 0 o menos | 1 | 2 | de 3 a 27 | 28 o más |
|---|---|---|---|---|---|
| Remuestras | 11 | 7 | 10 | 947 | 25 |

Para quedarnos con el 95 % del medio, sacamos las 25 diferencias más bajas y las 25 más altas.

- **Abajo:** 11 + 7 = 18, y con las 10 que dan 2 llegamos a 28. La primera que queda da **2**. Es el percentil 2,5.
- **Arriba:** las que dan 28 o más son justo 25. La última que queda da **27**. Es el percentil 97,5.

El intervalo de confianza del 95 % para la diferencia va **de 2 a 27 puntos**. Se escribe así:

> Con un 95 % de confianza, el aviso logra entre 2 y 27 entregas más en la primera visita de cada 100 pedidos.

El **0** es el valor que correspondería si el aviso no cambiara nada. Acá quedó afuera, aunque cerca. Si hubiera quedado adentro, los datos serían compatibles con que no haya diferencia, y también con todos los otros valores del intervalo.

## Qué supone

- **El 95 % describe al método.** La diferencia real es un número fijo: está entre 2 y 27 o no está. Con muestras sorteadas y suficientes casos, cerca de 95 de cada 100 intervalos hechos así la contienen.
- **Cada pedido cuenta una sola vez y no influye en los otros.** Si una misma casa hizo diez pedidos, no son diez datos separados.
- **Los grupos salieron de un sorteo.** Por eso decimos «el aviso logra». Si cada cliente hubiera elegido recibirlo, el intervalo mediría la diferencia entre dos tipos de cliente, y la causa podría ser otra.

> **Fuente:** el método de volver a muestrear cada grupo por separado y los percentiles está adaptado de [Introduction to Modern Statistics, §17.2](https://openintro-ims.netlify.app/inference-two-props), de Mine Çetinkaya-Rundel y Johanna Hardin, en inglés, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen en castellano, caso y números propios, y 95 % en lugar del 90 % de su primer ejemplo.
