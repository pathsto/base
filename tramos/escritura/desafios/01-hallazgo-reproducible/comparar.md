La parte 1 trae la otra copia del registro. Desde la parte 2 aparece la solución. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. Hacé de Bettina

Tomate un descanso, un día si podés. Después dejá a la vista solo tus pasos y la tabla que toque, y seguilos al pie de la letra: primero con `cocciones.csv` y después con esta otra copia, hecha el domingo 29 de noviembre de 2026 a las 20:00. Si un control nombra una cantidad de filas, acá son 13.

| Fila | Cocción | Día | Inicio | Programa | Estado |
|---|---|---|---|---|---|
| 1 | 313 | Lunes 23 | 08:40 | P1 | STOP |
| 2 | 313 | Lunes 23 | 09:20 | P1 | END |
| 3 | 314 | Lunes 23 | 19:00 | P3 | END |
| 4 | 315 | Martes 24 | 10:00 | T0 | END |
| 5 | 316 | Martes 24 | 18:10 | P2 | STOP |
| 6 | 317 | Jueves 26 | 09:00 | P1 | STOP |
| 7 | 317 | Jueves 26 | 09:25 | P1 | STOP |
| 8 | 317 | Jueves 26 | 10:05 | P1 | END |
| 9 | 318 | Viernes 27 | 20:30 | P3 | STOP |
| 10 | 318 | Viernes 27 | 21:10 | P3 | STOP |
| 11 | 319 | Sábado 28 | 12:00 | P2 | END |
| 12 | 320 | Domingo 29 | 18:50 | P1 | STOP |
| 13 | 320 | Domingo 29 | 19:20 | P1 | |

Copiá esta tabla y completala. En la segunda columna van **palabras de tu informe**, no lo que quisiste decir. Si una celda queda vacía, ahí Bettina se traba.

| Qué le pasó a la cocción | Qué palabras tuyas deciden | Qué hago con ella |
|---|---|---|
| Se cortó y después llegó al final: 302, 306, 313 y 317 | | |
| Se cortó y no siguió: 304, 310 y 316 | | |
| Se cortó, siguió y se volvió a cortar: 308 y 318 | | |
| Es una prueba: 305 y 315 | | |
| Seguía en marcha: 312 | | |
| Se cortó, siguió y estaba en marcha: 320 | | |

Una palabra como «terminada» o «de prueba» vale solo si tu informe dice cómo se ve en la tabla. Anotá tus dos resultados con sus números de cocción y recién entonces seguí.

## 2. Qué tiene que dar

| Copia | Sin terminar | Ya habían cerrado | Aparte |
|---|---|---|---|
| `cocciones.csv` | 3: 304, 308 y 310 | 10 | 312 en marcha; 305 es una prueba |
| La otra | 2: 316 y 318 | 6 | 320 en marcha; 315 es una prueba |

También vale contar la que estaba en marcha dentro del total, si el informe lo dice: 3 de 11 y 2 de 7. No vale contarla como sin terminar: todavía no se sabe cómo acaba.

Si te dio otra cosa, buscá tu número:

| Qué hiciste | En la primera | En la otra | Qué releer |
|---|---|---|---|
| Contaste filas con `STOP` | 8 de 16 | 7 de 13 | *Power cuts* |
| Contaste cocciones con algún `STOP`, sin las que seguían en marcha | 5 de 10 | 4 de 6 | *Power cuts* |
| Dejaste la prueba | 4 de 11 | 2 de 7 | *Programs* |
| Contaste como sin terminar todo lo que no tiene `END` | 4 de 11 | 3 de 7 | *Status*, la última frase |
| Borraste la fila vacía y no la cocción entera | 3 de 10 | 3 de 7 | *Status* y *Power cuts*, juntas |

La última es la más difícil de ver: con tu copia acierta. En la otra, la 320 pierde su última fila, queda solo con el `STOP` y parece sin terminar.

La mitad que dice Nidia sale de contar filas. También da la mitad si contás cocciones con algún corte. Las dos veces quedan adentro cocciones que después llegaron al final.

- **El objetivo 1 queda en «logrado»** si las cocciones coinciden en las dos copias y cada regla tiene su frase del manual.
- **El objetivo 2 queda en «logrado»** si completaste la segunda columna con palabras de tu informe, si ninguna permite dos resultados, y si nombraste el material con su fecha y pusiste por lo menos un control.

## 3. Un informe posible

> **Para quién.** Para alguien que usa planillas y no conoce este registro.
>
> **Qué se verifica.** ¿Cuántas cocciones de piezas quedaron sin terminar, sobre las que ya habían cerrado cuando se hizo la copia?
>
> **Material.** `cocciones.csv`, copia del registro del horno del domingo 22 de noviembre de 2026 a las 20:00, guardada con este informe.
>
> **Pasos.** Si en algún paso no ves lo que dice, no sigas. Anotá el número del paso y qué ves.
> 1. Abrí `cocciones.csv`. Tienen que verse 16 filas y seis columnas, de Fila a Estado. Si usás otra copia, cambiá ese 16 por su cantidad de filas.
> 2. Dejá afuera las filas que dicen `T0` en Programa. Son pruebas del horno sin piezas.
> 3. Agrupá las filas que tienen el mismo número en Cocción. Cada número es una sola cocción, aunque ocupe varias filas: se cortó y después siguió.
> 4. En cada cocción, mirá el Estado de su última fila. Si está vacío, seguía en marcha: no la cuentes. Si dice `END`, terminó. Si dice `STOP`, quedó sin terminar.
> 5. Contá las que quedaron sin terminar y el total de las que terminaron o quedaron sin terminar. Anotá los números de las primeras.
>
> **Resultado** (en otra hoja)**.** 3 de 10: 304, 308 y 310. La 312 seguía en marcha.
>
> **Qué no demuestra.** Por qué se cortaron esas tres. Tampoco cómo quedaron las piezas.

**De dónde sale cada regla**

- `T0`: «`T0` is a service test, run with no pieces inside».
- Una cocción en varias filas: «When it continues, the log adds a new row with the same firing number».
- `END` y `STOP`: «the firing reached the end of its program» y «the firing was interrupted before that».
- Vacío: «While a firing is running, the status is empty».

El tuyo puede tener otro orden y otras palabras. Por ejemplo, puede apartar las cocciones que tengan alguna celda vacía y contar las que no tengan ningún `END`.

**El objetivo 3 queda en «logrado»** si se cumple todo esto:

- Diste la cantidad, el total y los números de cocción, separados de los pasos, y coinciden con la parte 2.
- Ningún control dice cuántas quedaron sin terminar. «Tienen que verse 16 filas» no lo adelanta.
- Escribiste algo que el registro de verdad no muestra. «Puede haber errores» no dice nada de este caso.
- No diste una causa. El manual dice «for any reason». Sí podés decir que hubo cortes de luz en 302, 306 y 308: siguieron, y el manual cuenta que eso pasa cuando vuelve la luz. No muestra por qué la 308 no terminó.

## 4. Una nota posible para Oscar

> Oscar, necesito que decidas a más tardar el martes 24 a las 12 si pedimos la visita de un técnico. En la semana del 16 al 22, 3 de las 10 cocciones que ya habían cerrado quedaron sin terminar. No sabemos por qué: el registro no distingue si alguien frenó el horno, si se cortó la luz o si falló. Recomiendo preguntar hoy a quienes hicieron esas tres antes de pedirla.

**El objetivo 4 queda en «logrado»** si la nota dice qué decide y hasta cuándo, los mismos números que tu informe y que no se sabe por qué, en hasta cuatro frases que se entienden sin conocer el registro. Recomendar es optativo, y puede ser otra cosa: pedir la visita también se defiende. No tiene que hablar de `STOP`, de filas ni del manual. Si dice «la mitad» o «está roto», contradice el informe.

## 5. Cómo seguir

- **Los cuatro objetivos en «logrado»:** el desafío está cumplido. Guardá tu texto.
- **Alguno en «todavía no»:** corregí y volvé a seguir tus pasos con las dos copias. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** tomá la cocción que nombró y decidila con el manual. Si coincide con la tabla de la parte 2, se equivocó el asistente.
- **Comprobarlo a solas tiene un límite:** ya sabés qué quisiste decir. La tabla de la parte 1 ayuda a encontrar huecos y puede dejar alguno.

> **Fuente:** el caso, los registros y los textos son propios.
