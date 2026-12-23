# Los casos que probaste y los que llegan (10 min)

De las diez bicicletas de la prueba, cuatro tenían una falla. Las eligieron así para poder ver fallas. En la calle son muchas menos. Supongamos que tienen falla **4 de cada 100**. Esa proporción, antes de mirar ningún puntaje, es la **tasa base** (*base rate*). Es un dato **ficticio**.

Si contás los errores en la prueba, las bicicletas sin falla pesan demasiado poco. Hay que repesarlas.

## Repesar

Pensá en 100 bicicletas de la calle: 4 con falla y 96 sin falla.

- En la prueba había 4 con falla. Cada una representa a 4 ÷ 4 = **1** de la calle.
- En la prueba había 6 sin falla. Cada una representa a 96 ÷ 6 = **16** de la calle.

Entonces cada falso negativo de la prueba vale 1 y cada falso positivo vale 16. Con los primeros costos, 1 hora por falso positivo y 3 por falso negativo:

| Umbral | Falsos positivos cada 100 | Falsos negativos cada 100 | Costo en horas cada 100 |
|---|---|---|---|
| 4 | 3 × 16 = 48 | 0 × 1 = 0 | 48 × 1 + 0 × 3 = **48** |
| 6 | 1 × 16 = 16 | 1 × 1 = 1 | 16 × 1 + 1 × 3 = **19** |
| 9 | 0 × 16 = 0 | 3 × 1 = 3 | 0 × 1 + 3 × 3 = **9** |

En la prueba ganaba el 4. En la calle gana el 9, y gana también entre los diez umbrales. No cambiaron ni el sistema ni los costos: cambió cuántas bicicletas sin falla hay por cada una con falla. Son tantas que mandar de más al taller sale caro.

Ganar por costo no quiere decir que el 9 detecte bien: deja pasar 3 de cada 4 fallas.

## Qué supone esta cuenta

Que el sistema acierta y se equivoca en la calle en la misma proporción que en la prueba, dentro de cada grupo. Con umbral 6 avisó por 3 de las 4 con falla y por 1 de las 6 sin falla. En símbolos:

- P(aviso | con falla) = 3/4. Se lee «probabilidad de aviso dado que hay falla».
- P(aviso | sin falla) = 1/6. Se lee «probabilidad de aviso dado que no hay falla».

La raya separa lo que se pregunta del grupo en el que se cuenta. Repesar cambia el tamaño de los grupos y deja quietas esas dos proporciones. Si en la calle hay otro modelo de bicicleta que da puntajes distintos, la cuenta ya no vale.

Y un límite más: un umbral elegido con diez o veinte casos puede no ser el mejor en los siguientes, así que hay que compararlo con otros en casos nuevos antes de confiar en él.

## Decidí sin ayuda

Cambió el proveedor: ahora muchas fallas rompen una pieza que hay que traer de lejos. Cada falla que sigue en la calle pasa a costar **20 horas** de trabajo. Un viaje de más al taller sigue en 1 hora y la tasa base, en 4 de cada 100. ¿Cuál de los tres umbrales elegís? Hacé la cuenta en papel y guardala para el chequeo.

## Para llevarte

- La regla es avisar si el puntaje es mayor o igual al umbral. En el empate, se avisa.
- Subir el umbral cambia falsos positivos por falsos negativos. Cuál conviene depende de lo que cuesta cada uno.
- Si los casos que probaste no tienen la misma tasa base que los que llegan, repesalos antes de elegir.
- Si cambia un costo o la tasa base, volvé a hacer la cuenta.

> **Fuente:** el caso, los datos y las cuentas son propios.
