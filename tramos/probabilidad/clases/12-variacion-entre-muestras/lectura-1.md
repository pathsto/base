# Los datos por un lado, las medias por otro (9 min)

Sacás una muestra, calculás la media (el promedio) y obtenés un número. Si sacás otra muestra del mismo lugar, el número cambia. En esta clase medimos cuánto cambia.

## Un caso resuelto

Caso **ficticio**. En una parada, el colectivo tarda 4, 10 o 16 minutos, y las tres esperas son igual de probables. Las escribimos en tres papelitos y los ponemos en una bolsa. La media de la bolsa es 10.

**Cuánto se dispersan los datos.** Una medida es el **desvío estándar** (*standard deviation*): dice, a grandes rasgos, a qué distancia de la media suelen estar los valores. Se calcula en tres pasos:

1. La distancia de cada valor a la media: −6, 0 y 6.
2. El promedio de esas distancias al cuadrado: (36 + 0 + 36) ÷ 3 = 24.
3. La raíz cuadrada, para volver a minutos: √24 ≈ **4,9**.

**Ahora sacamos muestras de dos.** Sacamos un papelito, lo anotamos, **lo devolvemos**, mezclamos y sacamos otro. Hay 9 muestras posibles, todas igual de probables. Esta tabla tiene la media de cada una:

| | segundo: 4 | segundo: 10 | segundo: 16 |
|---|---|---|---|
| **primero: 4** | 4 | 7 | 10 |
| **primero: 10** | 7 | 10 | 13 |
| **primero: 16** | 10 | 13 | 16 |

Dibujadas una al lado de la otra, con un punto por caso:

```
datos de la bolsa          medias de muestras de 2

                                    •
                                •   •   •
•       •       •           •   •   •   •   •
4      10      16           4   7  10  13  16
```

## Qué cambió y qué no

**El centro es el mismo.** El promedio de las 9 medias es 10, igual que el de la bolsa. Si la muestra se saca al azar, no empuja para ningún lado.

**La dispersión es menor.** Para que la media dé 16, los dos papelitos tienen que ser 16: pasa en 1 de 9 muestras. Para que dé 10 hay tres maneras, y en dos de ellas una espera corta se compensa con una larga. El desvío estándar de las 9 medias es √12 ≈ **3,5**, menos que los 4,9 de los datos.

Los tres papelitos siguen siendo 4, 10 y 16. Una muestra más grande no hace que las esperas se parezcan entre sí. Lo que se junta son las **medias**.

## Tres cosas con nombres parecidos

| Qué se mira | En el ejemplo | Qué contesta |
|---|---|---|
| Los datos | 4, 10 y 16 minutos | ¿Cuánto puede tardar **un** colectivo? |
| Una muestra | 4 y 16 | ¿Qué me tocó esta vez? |
| Las medias de muchas muestras | de 4 a 16; 7 de las 9, a 3 minutos o menos de 10 | ¿Cuánto puede cambiar **mi estimación** si repito? |

Quien está en la parada necesita la primera fila. Quien estima la espera media y quiere saber cuánto confiar en su número necesita la tercera.

La cuenta supone que la bolsa no cambia y que cada papelito se saca al azar, sin que el primero influya en el segundo. Por eso se devuelve antes de volver a sacar.

> **Fuente:** el caso, la tabla y el dibujo son propios. La idea de comparar los datos con las medias de muchas muestras está en la [lección 17](https://im.kendallhunt.com/MS_ES/students/2/8/17/index.html) de Illustrative Mathematics, grado 7, unidad 8, de Open Up Resources e Illustrative Mathematics, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es).
