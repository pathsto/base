# Temperatura: más parejo o más concentrado

La **temperatura** (*temperature*) es un número que cambia las proporciones **antes** de sortear. Con una temperatura baja, el sorteo se concentra en lo que ya era más probable. Con una alta, se empareja. Con temperatura 1 queda todo igual.

Hoy usamos dos, porque se hacen con una calculadora común:

| Temperatura | Qué se hace con cada proporción | Efecto |
| --- | --- | --- |
| 1/2 | elevarla al cuadrado: multiplicarla por sí misma | concentra |
| 2 | sacarle la raíz cuadrada | empareja |

Ojo con el cruce: el cuadrado es la temperatura **1/2**, no la 2.

## Un ejemplo resuelto

Una fila tiene dos opciones, con 0,8 y 0,2. Redondeamos a 3 decimales.

**Temperatura 1/2.** Los cuadrados son 0,64 y 0,04. Suman 0,68, así que ya no son proporciones. **Hay que volver a dividir** por esa suma: 0,64 / 0,68 = 0,941 y 0,04 / 0,68 = 0,059.

**Temperatura 2.** Las raíces son 0,894 y 0,447. Suman 1,341. Al dividir quedan 0,667 y 0,333.

| Opción | T 1/2 | T 1 | T 2 |
| --- | --- | --- | --- |
| la primera | 0,941 | 0,8 | 0,667 |
| la segunda | 0,059 | 0,2 | 0,333 |

Si una cuenta te da distinto solo en el último decimal, está bien: depende de cuándo redondeaste.

## Completá la otra mitad

La fila `la` tiene 0,5, 0,3 y 0,2. Con temperatura 1/2, los cuadrados son 0,25, 0,09 y 0,04. Suman 0,38 y quedan 0,658, 0,237 y 0,105.

Hacé la de temperatura 2 en tu hoja. Las raíces son 0,707, 0,548 y ____. Suman ____. Quedan ____, ____ y ____. Después decidí qué sale con el número 0,45 en cada una de las tres temperaturas. Guardá todo para el chequeo.

## Qué no cambia

- **El orden.** Si una opción era más probable que otra, lo sigue siendo. Por eso la regla de elegir siempre la más probable escribe lo mismo con cualquiera de estas temperaturas.
- **Los empates.** Dos opciones con 0,5 siguen con 0,5.
- **Lo que nunca apareció.** `moja` no está en la fila `la`: vale 0. El cuadrado y la raíz de 0 son 0.

## Temperatura baja no quiere decir más cierto

La temperatura no consulta nada sobre el mundo. Solo mira las proporciones de la fila. Si lo más repetido en el texto es verdadero, bajarla hace que salga más seguido. Si es falso, también: lo falso sale más seguido.

Jurafsky y Martin cuentan que las personas suelen juzgar más acertados, y también más aburridos, los textos hechos con las opciones más probables. Eso describe muchos textos juntos. No garantiza que una respuesta sea cierta.

## En Python

`**` eleva a una potencia. `9 ** 2` da `81` y `9 ** 0.5` da `3.0`: elevar a 0.5 es sacar la raíz cuadrada. En la práctica vas a ver `parte ** (1 / temperatura)`. Con temperatura 0.5, `1 / 0.5` es 2 y sale el cuadrado. Con temperatura 2, `1 / 2` es 0.5 y sale la raíz.

La clase 7 retoma la temperatura con **puntajes** (*scores*), los números que un modelo tiene antes de llegar a las proporciones.

## Para llevarte

- El modelo da proporciones. La regla que elige es otra pieza y se puede cambiar sola.
- Elegir siempre la más probable puede quedar dando vueltas. Poné un límite de largo.
- La semilla repite los números del sorteo. No hace mejor la respuesta.
- Temperatura 1/2: cuadrado y volver a dividir. Temperatura 2: raíz y volver a dividir. Ninguna sabe qué es cierto.

La temperatura y lo que se dice sobre cómo se juzgan los textos salen, con palabras propias, de Jurafsky y Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), §7.6.3, en inglés. Ahí se dividen los puntajes por la temperatura; para 1/2 y 2 da lo mismo que el cuadrado y la raíz. Solo enlace. Los ejemplos son propios.
