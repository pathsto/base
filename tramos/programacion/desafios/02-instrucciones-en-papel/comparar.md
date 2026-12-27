La parte 1 trae pruebas para tu hoja. Desde la parte 2 aparece la solución. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. Probá tu hoja

Seguí **tu** hoja, renglón por renglón, con estos pares. Las pilas van de arriba hacia abajo.

| Par | Azul | Roja | Fila al terminar |
| --- | --- | --- | --- |
| A | vacía | vacía | vacía |
| B | vacía | 4, 9 | 4, 9 |
| C | 4, 9 | vacía | 4, 9 |
| D | 5 | 5 | 5, 5 |
| E | 1, 2 | 6, 8 | 1, 2, 6, 8 |
| F | 6, 8 | 1, 2 | 1, 2, 6, 8 |
| G | 3, 3, 7 | 1, 3, 9, 9 | 1, 3, 3, 3, 7, 9, 9 |

**Tu hoja cumple** si en los siete pares llega a Fin, sin órdenes ni preguntas imposibles, con las dos pilas vacías y esa fila.

- Si falla **B o C,** compara o pasa una foto sin preguntar antes si queda.
- Si en **E o F** faltan fotos, la hoja termina cuando se vacía una pila y se olvida de la otra.
- Si falla **D o G,** mirá qué hace cuando las dos de arriba son iguales.

Siete pares no demuestran que sirva para todos. Eso lo hace la parte 3.

**El objetivo 1 queda en «logrado»** si además tus dos pruebas coinciden con lo que hace tu hoja, una tiene tres fotos o más en cada pila y la otra empieza con una pila vacía.

## 2. Dos hojas que cumplen

**Hoja 1.** Compara mientras quedan fotos en las dos. Después pasa el resto.

```
1  Mientras queden fotos en la azul y queden fotos en la roja:
2      Si la de arriba de la azul es menor o igual que la de arriba de la roja:
3          Pasá la de arriba de la azul
4      Si no:
5          Pasá la de arriba de la roja
6  Mientras queden fotos en la azul:
7      Pasá la de arriba de la azul
8  Mientras queden fotos en la roja:
9      Pasá la de arriba de la roja
10 Fin
```

**Hoja 2.** Un solo «Mientras», que pregunta por las vacías antes de comparar.

```
1  Mientras queden fotos en la azul o queden fotos en la roja:
2      Si no quedan fotos en la azul:
3          Pasá la de arriba de la roja
4      Si no:
5          Si no quedan fotos en la roja:
6              Pasá la de arriba de la azul
7          Si no:
8              Si la de arriba de la roja es menor que la de arriba de la azul:
9                  Pasá la de arriba de la roja
10             Si no:
11                 Pasá la de arriba de la azul
12 Fin
```

Una prueba de la hoja 1, con azul 2, 6, 7 y roja 3, 6, 9:

| Al leer | Azul | Roja | Fila | Comparaciones |
| --- | --- | --- | --- | --- |
| línea 1 | 2, 6, 7 | 3, 6, 9 | vacía | 0 |
| línea 1 | 6, 7 | 3, 6, 9 | 2 | 1 |
| línea 1 | 6, 7 | 6, 9 | 2, 3 | 2 |
| línea 1 | 7 | 6, 9 | 2, 3, 6 | 3 |
| línea 1 | 7 | 9 | 2, 3, 6, 6 | 4 |
| línea 1 | vacía | 9 | 2, 3, 6, 6, 7 | 5 |
| línea 6 | vacía | 9 | 2, 3, 6, 6, 7 | 5 |
| línea 8 | vacía | 9 | 2, 3, 6, 6, 7 | 5 |
| línea 8 | vacía | vacía | 2, 3, 6, 6, 7, 9 | 5 |

## 3. Las razones

**Por qué termina.** La cantidad de fotos que quedan entre las dos pilas. En cada vuelta, de cualquier «Mientras», sale una y no entra ninguna. No puede haber menos de cero.

**El objetivo 2 queda en «logrado»** si nombraste una cantidad que baja en **cada** vuelta de tu hoja y dijiste por qué no puede bajar para siempre. «Las fotos de la azul» no sirve para la hoja 1: hay vueltas en las que sale una roja. «Termina porque se acaban» no dice por qué se acaban.

**Qué se conserva.** «La fila está ordenada, tiene las fotos que ya salieron de las pilas, y ninguna de las que quedan es menor que la última de la fila».

- **Al empezar vale:** la fila está vacía y no salió nada.
- **Cada vuelta la conserva.** Las pilas vienen ordenadas, así que la de arriba es la más chica de su pila. Paso la menor de las dos de arriba: es la más chica de todas las que quedaban. No es menor que la última de la fila, por la frase de antes, y ninguna de las que siguen es menor que ella. Si son iguales, da lo mismo cuál paso.
- **Después del primer «Mientras».** En la hoja 1 queda con fotos una pila como mucho, y está ordenada. Sus fotos no son menores que la última de la fila, así que se agregan en orden. En la hoja 2, al salir ya no queda ninguna.
- **En Fin** las dos pilas están vacías: la fila tiene todas las fotos, y está ordenada.

**El objetivo 3 queda en «logrado»** si están las cuatro ideas, con tus palabras. La que más se olvida es la segunda: por qué la foto que agregás no desordena la fila. Tiene que aparecer que **las pilas ya venían ordenadas**. Sin eso, la misma hoja falla: con azul 5, 1 y roja 3, la fila queda 3, 5, 1.

## 4. Cuánto trabajo da

Para las dos hojas, con 3 azules y 5 rojas: **mínimo 3, máximo 7**.

| | Azul | Roja | Comparaciones |
| --- | --- | --- | --- |
| Mínimo | 1, 2, 3 | 4, 5, 6, 7, 8 | 3 |
| Máximo | 2, 4, 7 | 1, 3, 5, 6, 8 | 7 |

- **Por qué no hay menos de 3.** Cada comparación pasa una sola foto. Se deja de comparar cuando una pila se vacía, y la más corta tiene 3.
- **Por qué no hay más de 7.** Cada comparación pasa una foto y hay 8. La última que queda no se compara, porque la otra pila ya está vacía.

Si tu hoja pregunta dos veces por el mismo par, por ejemplo «menor» y después «igual», tus números pueden ser más altos, y otros los pares que llegan a ellos. Está bien, si son los de tu hoja. Anotá cuántas comparaciones hace para pasar una azul y cuántas para pasar una roja. Si cada vuelta pasa una sola foto, se comprueba así:

- **El mínimo** es la cuenta más baja entre pasar las 3 azules sin ninguna roja y pasar las 5 rojas sin ninguna azul.
- **El máximo** es la cuenta más alta entre pasar 2 azules y las 5 rojas, y pasar las 3 azules y 4 rojas. Siempre queda una foto sin comparar.

Si lo que cuesta pasar una foto cambia según los números, usá lo más barato para el mínimo y lo más caro para el máximo. Tus dos pares tienen que llegar a esas cuentas. Por ejemplo, si preguntás «menor» y después «igual», y con las dos pasás la azul, una azul cuesta 1 o 2 y una roja cuesta 2: mínimo 3 × 1 = 3, máximo 2 × 2 + 5 × 2 = 14.

Si en una vuelta pasás dos fotos iguales juntas, esa cuenta no alcanza: contá aparte cuánto cuesta esa vuelta y cuántas de esas puede haber.

**El objetivo 4 queda en «logrado»** si tus dos números salen al seguir tu hoja con tus dos pares y explicaste las dos razones. «Probé varias y nunca pasó de 7» no es una razón.

## Cómo seguir

- **Los cuatro objetivos en «logrado»:** el desafío está cumplido. Guardá tu hoja.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si cambiaste la hoja, volvé a hacer las siete pruebas y revisá tus razones. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** seguí tu hoja con las pilas que él use. Si el resultado es la fila ordenada y completa, se equivocó el asistente.

> **Fuente:** las hojas, las pruebas y las razones son propias. Juntar dos filas ordenadas adapta [Merge algorithm](https://en.wikipedia.org/w/index.php?title=Merge_algorithm&oldid=1378002457), «Merging two lists», de colaboradores de Wikipedia, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: fotos en lugar de listas, reglas para mirar solo la de arriba, segunda hoja, pruebas y cuentas propias.
