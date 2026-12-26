# Para comparar tus cuentas

Todas las cuentas son exactas, salvo donde dice «cerca de».

## 1. Qué error preferís evitar (optativa)

1. **A:** evitar el falso positivo, que sería operar a alguien que no lo necesita. Empuja el umbral hacia arriba. **B:** evitar el falso negativo, que sería dejar sin aislar a alguien que contagia. Empuja el umbral hacia abajo.
2. Al subir el umbral crece la especificidad y baja la sensibilidad, o quedan igual: hay menos falsos positivos y más falsos negativos, o los mismos. Esa es la dirección para A; para B, es la contraria. El artículo lo dice con otras palabras: prueba muy específica para el primer caso y muy sensible para el segundo.
3. Faltan **la tasa base** y **el costo de cada error**. Con una especificidad del 80 % hay aviso en 20 de cada 100 personas que no tienen lo que se busca. Si casi nadie lo tiene, esos 20 son la mayoría de los avisos. Si además cada aviso falso lleva a algo grave, no alcanza. Si anotaste la sensibilidad, también vale: sin ella no sabés cuántos casos se escapan. Igual hacen falta la tasa base y los costos para hacer la cuenta.

Si en A pensaste también en el daño de no operar a quien lo necesita, tenés razón en que existe. El ejemplo supone que pesa menos; con otros costos, la elección cambia.

## 2. Contar con tres umbrales

Orden, con las estafas en negrita: 6, 12, 18, 25, 30, **30**, 36, **41**, 44, 47, **50**, **58**, 61, **63**, 66, **70**, **76**, **83**, **91**, **97**.

| Umbral | Falsos positivos | Falsos negativos |
|---|---|---|
| 30 | 6 (30, 36, 44, 47, 61, 66) | 0 |
| 50 | 2 (61, 66) | 2 (30, 41) |
| 70 | 0 | 5 (30, 41, 50, 58, 63) |

Hay cuatro mensajes con puntaje igual a un umbral: los dos de 30, el de 50 y el de 70. Todos reciben aviso cuando ese es el umbral. Si contaste con «mayor que», te dieron 5 y 1 con el 30, 2 y 3 con el 50, y 0 y 6 con el 70.

## 3. Sumar los costos

| Umbral | Falso negativo a 40 minutos | Falso negativo a 5 minutos |
|---|---|---|
| 30 | 6 × 5 + 0 × 40 = **30** | 6 × 5 + 0 × 5 = 30 |
| 50 | 2 × 5 + 2 × 40 = 90 | 2 × 5 + 2 × 5 = **20** |
| 70 | 0 × 5 + 5 × 40 = 200 | 0 × 5 + 5 × 5 = 25 |

1. Conviene el 30.
2. Conviene el 50. Dejar pasar una estafa molesta menos que antes, así que el umbral sube.
3. **10 minutos.** El 30 cuesta 30 siempre. El 50 cuesta 10 más dos falsos negativos: 10 + 2 × 10 = 30. Con menos de 10 el 50 le gana al 30, y con más de 10 gana el 30. Cuando dos umbrales empatan, el costo no decide: elegí por otra razón y decila.

En los puntos 1 y 2, el ganador entre los tres gana también entre todos los umbrales. Cualquier umbral desde 48 hasta 50 da los mismos avisos que el 50.

## 4. Cambiar la tasa base

1. En 1000 mensajes hay 100 estafas y 900 legítimos. Cada estafa de la prueba representa a 100 ÷ 10 = 10, y cada legítimo, a 900 ÷ 10 = 90.
2. Cada 1000 mensajes:

| Umbral | Falsos positivos | Falsos negativos | Costo en minutos |
|---|---|---|---|
| 30 | 6 × 90 = 540 | 0 | 540 × 5 = 2700 |
| 50 | 2 × 90 = 180 | 2 × 10 = 20 | 180 × 5 + 20 × 40 = **1700** |
| 70 | 0 | 5 × 10 = 50 | 50 × 40 = 2000 |

   Conviene el 50. En la prueba convenía el 30: con más mensajes legítimos, los avisos falsos pesan más.
3. Con 2 de cada 100 hay 20 estafas y 980 legítimos. Cada una representa a 2 y a 98. Da 30: 588 × 5 = 2940. 50: 196 × 5 + 4 × 40 = 1140. 70: 10 × 40 = **400**. Conviene el 70, también entre todos. Deja pasar la mitad de las estafas y aun así cuesta menos.
4. Supone que las estafas que llegan tienen puntajes repartidos como las 10 de la prueba, y los legítimos, como los otros 10. Si quienes estafan aprenden a escribir mensajes con puntaje bajo, deja de valer.

Con estos costos y estos 20 mensajes, el 30 gana si las estafas son más de 20 de cada 100. El 50 gana entre cerca de 7,7 y 20 de cada 100. El 70 gana por debajo de eso. No hacía falta encontrarlo.

Elegir con 20 mensajes tiene un límite: el que ganó acá puede no ganar con los próximos. Hay que compararlo con otros umbrales en mensajes nuevos ya clasificados.

### Recorrer todos los umbrales (optativa)

1. El umbral 6 avisa por los 20 mensajes: 10 falsos positivos y ningún falso negativo. Cuesta 10 × 90 × 5 = 4500. Dejar atrás un legítimo baja el costo 90 × 5 = 450. Dejar atrás una estafa lo sube 10 × 40 = 400.

| Umbral | Costo | Umbral | Costo |
|---|---|---|---|
| 6 | 4500 | 50 | **1700** |
| 12 | 4050 | 58 | 2100 |
| 18 | 3600 | 61 | 2500 |
| 25 | 3150 | 63 | 2050 |
| 30 | 2700 | 66 | 2450 |
| 36 | 2650 | 70 | 2000 |
| 41 | 2200 | 76 | 2400 |
| 44 | 2600 | 83 | 2800 |
| 47 | 2150 | 91 | 3200 |
| | | 97 | 3600 |
| | | 98 | 4000 |

   De 30 a 36 quedan atrás una estafa y un legítimo: 2700 + 400 − 450 = 2650.
2. En 98 pasan las 100 estafas: 100 × 40 = 4000. El 50 gana entre todos.

## 5. El hotel

Cada 1000 baños hay 40 con pérdida y 960 sin pérdida. Cada baño de la prueba con pérdida representa a 40 ÷ 10 = 4, y cada uno sin pérdida, a 960 ÷ 40 = 24.

| Umbral | Falsos positivos | Falsos negativos | Costo en minutos |
|---|---|---|---|
| 3 | 16 × 24 = 384 | 0 | 384 × 10 = **3840** |
| 5 | 6 × 24 = 144 | 2 × 4 = 8 | 144 × 10 + 8 × 600 = 6240 |
| 7 | 1 × 24 = 24 | 6 × 4 = 24 | 24 × 10 + 24 × 600 = 14.640 |

Entre los tres, conviene el 3. Es verdad que las pérdidas son raras y que eso empuja el umbral hacia arriba. Pero acá un falso negativo cuesta 60 veces lo que un falso positivo, y eso pesa más.

**Un ejemplo de respuesta:**

> Entre los tres conviene el 3. Cada 1000 baños, el 7 evita casi todas las visitas de más, pero deja 24 pérdidas sin aviso: 14.640 minutos contra 3840 con el 3. El 5 cuesta 6240. Cambiaría al 5 si una pérdida sin aviso costara menos de 300 minutos, y no 600. Con el 3 habría 384 visitas de más cada 1000 baños: hay que ver si el equipo puede hacerlas o si deja de prestarle atención al aviso. La prueba tuvo solo 10 baños con pérdida y no sé qué pasa con otros umbrales.

**No puede faltar:** que con los costos dados gana el 3, los tres costos o al menos el del 3 y el del 7, un cambio que mueva la elección y un límite.

**Otros cambios que valen:** que ir a mirar lleve más de 20 minutos, o que las pérdidas sean menos de cerca de 2 de cada 100 baños. Los dos hacen que el 5 le gane al 3. También vale elegir otro umbral si explicás un costo que falta en la tabla, como que nadie pueda hacer 384 visitas, y mostrás cómo cambia la cuenta.

> **Fuente:** las situaciones A y B están adaptadas de [Sensibilidad y especificidad](https://es.wikipedia.org/wiki/Sensibilidad_y_especificidad), de colaboradores de Wikipedia, versión del 12 de agosto de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen. Lo demás es propio.
