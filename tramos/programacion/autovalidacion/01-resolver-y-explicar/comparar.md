# Para comparar · Resolver y explicar con los cuatro pasos

**Abrilo con tu trabajo terminado.** Contiene la solución. Cada parte dice primero qué da y después cómo decidir si la tuya alcanza.

Sirve para validarte sin un agente. También para revisar lo que te contestó uno.

## 1. Entender y planear

- **Qué se busca:** todas las pilas distintas que usan 30 latas. Una sola no cumple el pedido.
- **Qué dato sobra:** el peso. Con latas de 400 gramos o de un kilo, las pilas son las mismas. Tampoco cambia nada que la vidriera sea grande: solo avisa que no hay un tope de filas. Con nombrar uno de los dos alcanza.
- **Un plan:** probar con 2 filas, después con 3, con 4 y así, hasta que ni la pila más chica entre en 30.

También sirve separar por la fila de arriba: que empiece en 1, en 2, en 3 y así, hasta que dos filas ya se pasen.

**El objetivo 1 queda en «logrado»** si escribiste las tres cosas y tu plan dice en qué orden recorrés las posibilidades. «Pruebo con varias» no lo dice.

## 2. Treinta latas

Son **tres**:

- `9, 10, 11`
- `6, 7, 8, 9`
- `4, 5, 6, 7, 8`

**Por qué no falta ninguna.** La pila más chica de cada cantidad de filas empieza en 1. Las demás salen de agregar la misma cantidad de latas a cada fila. Entonces, lo que falta para llegar a 30 se tiene que poder repartir en partes iguales entre las filas.

| Filas | La más chica usa | Faltan para 30 | ¿Se reparte justo? | Pila |
| --- | --- | --- | --- | --- |
| 2 | 1 + 2 = 3 | 27 | 27 entre 2, no | |
| 3 | 6 | 24 | 8 a cada una | `9, 10, 11` |
| 4 | 10 | 20 | 5 a cada una | `6, 7, 8, 9` |
| 5 | 15 | 15 | 3 a cada una | `4, 5, 6, 7, 8` |
| 6 | 21 | 9 | 9 entre 6, no | |
| 7 | 28 | 2 | 2 entre 7, no | |
| 8 | 36 | ya se pasa | | |

Con más de 8 filas, la más chica usa todavía más latas. Ahí se puede frenar.

**Una trampa:** descartar cuatro filas «porque 30 no se divide por 4». Las filas no son iguales entre sí, así que esa cuenta no decide.

**El objetivo 2 queda en «logrado»** si se cumplen las tres:

- Tenés esas tres pilas y ninguna más.
- Tu razón dice por qué no sale ninguna con 2, con 6 y con 7 filas. Si separaste por la fila de arriba, dice qué pasa con cada comienzo, de 1 a 14.
- Tu razón dice por qué se puede dejar de buscar.

## 3. Cuatro filas

**El encargado no tiene razón.** 12 es par y no sale: la pila más chica, `1, 2, 3, 4`, usa 10, y la siguiente, `2, 3, 4, 5`, usa 14.

**Sirven 10, 14, 18, 22 y así, de cuatro en cuatro. Ninguna otra.**

- **Por qué esas sí.** Empiezo con `1, 2, 3, 4`, que usa 10. Si agrego una lata a cada fila, la diferencia entre filas se mantiene y uso 4 más. Lo puedo repetir todas las veces que quiera.
- **Por qué las otras no.** Tomo cualquier pila de cuatro filas. Si la de arriba tiene más de una lata, saco una de cada fila: sigue siendo una pila y usa 4 menos. Repito hasta que arriba quede una. Eso siempre es `1, 2, 3, 4`. Entonces toda pila de cuatro filas usa 10 más algunos grupos de 4.

Con letras sale en una cuenta. Si la fila de arriba tiene *a* latas, el total es *a* + (*a* + 1) + (*a* + 2) + (*a* + 3) = 4 × *a* + 6. Con *a* desde 1 da 10, 14, 18… y nada más. Esa cuenta sola cubre las dos partes.

**El objetivo 3 queda en «logrado»** si se cumplen las tres:

- Tu regla dice que sí a 10, 14, 26, 30 y 50, y que no a 6, 12, 16, 20 y 28.
- Explicás por qué se llega a todas las que decís, sin hacer una lista de pruebas.
- Explicás por qué no hay otras. «12 no me salió» habla solo del 12.

## 4. Los cuadernos

**El A no alcanza.** `9, 10, 11` y `6, 7, 8, 9` dejan escrito lo mismo: 30. Sirve cualquier par de pilas distintas con el mismo total, como `4, 5` y `2, 3, 4`.

**El B alcanza.** Empiezo por la fila de abajo y subo sacando una lata por fila, mientras sumo. Freno cuando llego al total. Cada fila agrega latas, así que la suma llega al total una sola vez. No hay dos lugares donde frenar, y por eso no hay dos pilas posibles.

Por ejemplo, con total 30 y 9 abajo: 9, 17, 24, 30. La pila es `6, 7, 8, 9`.

**El objetivo 4 queda en «logrado»** si se cumplen las dos:

- Para el A, escribiste dos pilas que cumplen las reglas y suman lo mismo.
- Para el B, tu razón vale para cualquier pila. «Probé con las tres de 30 y anduvo» no alcanza.

## Cómo seguir

- **Los cuatro objetivos en «logrado»:** el desafío está cumplido.
- **Alguno en «todavía no»:** corregí esa parte y compará de nuevo. Si necesitaste leer la solución, cerrala y escribí tu razón otro día, sin mirar. Para probarte, usá 45 latas en la parte 2: son cinco pilas, `22, 23`, `14, 15, 16`, `7, 8, 9, 10, 11`, `5, 6, 7, 8, 9, 10` y `1, 2, 3, 4, 5, 6, 7, 8, 9`.
- **Si un agente te dijo otra cosa,** sumá las filas y revisá la tabla de la parte 2. Si tu cuenta coincide con esta página, se equivocó el agente.

> **Fuente:** el caso, las tablas y las razones son propios.
