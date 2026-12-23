# Qué dicen los puntajes y qué no

Corregiría **B, D, F y H**. Las salidas son de Python 3.14.3.

**A es correcta.** `2 ** 4.1` dividido por `2 ** 3.1` es 2: importa la resta. 0.667 es el doble de 0.333.

**B es falsa.** El `0.0` es un redondeo. Sin redondear, la probabilidad es cerca de 0.000038: unas 4 veces cada 100 000 sorteos después de `con`. Es raro, pero posible. **Prueba mínima:** `print(probabilidades(puntajes["con"])["té"])`. Firmaría: «Esta tabla casi nunca elige `té` después de `con`, pero puede».

**C es correcta.** En la tabla contada ese par vale 0, y partiendo 1 al medio nunca se llega a 0. En la entrenada vale más que 0, así que la sorpresa es un número grande. B y C hablan del mismo par, y solo C distingue 0 de «casi 0».

**D es falsa.** Los siete puntajes de `con` tienen 5 puntos más que en la primera corrida. Entre `leche` y `limón` sigue habiendo 1 punto, y la fila vuelve a dar 0.667 y 0.333. **Prueba mínima:** calcular la fila con los puntajes de la nota, o correr con `inicio = 5`. Firmaría: «Las dos corridas le dan a `limón` la misma probabilidad. Los puntajes difieren en 5 porque empezaron distinto».

**E es correcta.** Ningún par empieza con `<fin>`, así que ningún empujón cambia la sorpresa y los siete puntajes quedan iguales. 1/7 es 0.143.

**F es falsa.** El puntaje baja, pero el de `leche` baja más: pasa de 4.1 a 2.05. La diferencia se achica de 1 a 0.5 y la fila queda más pareja. `limón` **sube** de 0.333 a 0.405, y `leche` baja de 0.667 a 0.573. **Prueba mínima:** dividir los siete puntajes por 2 y calcular la fila. Firmaría: «Con temperatura 2, `limón` sube y `leche` baja».

**G es correcta.** Cada pasada le resta otro 0.1. Con 200 pasadas, la probabilidad es cerca de 0.000000037. La salida redondeada sigue en `0.0`.

**H es falsa.** Después de `leche` siguió una vez `y` y una vez `<fin>`. Contado, da 0.5 y 0.5. Si uno de los puntajes le saca ventaja al otro, la sorpresa promedio de esa fila sube, y el programa no se queda con ese empujón. **Prueba mínima:** correr con 200 pasadas; los dos siguen en 3.6. Firmaría: «El empate es lo que muestra el texto».

**I es correcta.** Sumar lo mismo a toda la fila `con` deja iguales sus probabilidades. Las otras filas no se tocaron.

## Qué mirar

D y F leen un puntaje solo, sin los demás de su fila. B toma lo que se ve en pantalla por el valor guardado. H supone que más pasadas siempre cambian algo. A e I hablan también de puntajes, pero miran diferencias.

El texto y las notas son propios.
