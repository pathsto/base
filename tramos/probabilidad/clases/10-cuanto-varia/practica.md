# Cuatro llamadas, doscientas veces (145 min)

**Ayuda permitida: sin ayuda para calcular y decidir.** Para la hoja de cálculo podés consultar su documentación, y para el inglés de la parte 1, un diccionario o un traductor. Los casos son **ficticios**. Podés cortar entre una parte y otra.

**Qué necesitás:** papel, una calculadora con raíz cuadrada y una hoja de cálculo. La práctica usa [LibreOffice Calc](https://es.libreoffice.org/), que es gratuita y no pide cuenta. No hace falta haberla usado antes. Si no podés usar ninguna, la parte 3 tiene una vía en papel.

## 1. Qué forma tiene (15 min)

En la [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) de Grinstead y Snell, buscá la figura 3.5, en la página 100 del libro (la 108 del PDF). Son dos gráficos, uno con p = 0,5 y otro con p = 0,3. En cada uno hay tres formas, una para cada cantidad de intentos, n. Abajo están los aciertos; la altura es la probabilidad.

1. Antes de mirar, anotá dónde creés que está el punto más alto con 40 intentos y p = 0,5.
2. En el gráfico de p = 0,5, compará n = 40, 80 y 160. ¿Qué pasa con la altura? ¿Y con el ancho?
3. Con 160 intentos, el resultado más probable tiene cerca de 0,06. ¿Quiere decir que la cuenta anda peor con más intentos?

Si el PDF no abre, usá esto: con p = 0,5, el punto más alto está en 20, 40 y 80 aciertos, y mide cerca de 0,125, 0,089 y 0,063.

**Para retomar:** guardá tus tres respuestas.

## 2. De 0 a 4, a mano (35 min)

Una encuesta se hace por teléfono. Según el registro de la semana pasada, atienden 6 de cada 10 llamadas. Cada encuestador hace tandas de cuatro llamadas a números distintos.

1. **Antes de calcular**, anotá cuántas de cada 100 tandas creés que terminan con 0, 1, 2, 3 y 4 llamadas atendidas.
2. Escribí los dos supuestos con las palabras de este caso.
3. Dibujá el árbol o escribí los 16 caminos. Contá cuántos llegan a cada resultado.
4. Calculá cuánto vale **un** camino de cada tipo y completá la tabla. No redondees: con cuatro decimales las cuentas son exactas.

| Atendidas | Caminos | Un camino | Probabilidad | Tandas de 10.000 |
|---|---|---|---|---|
| 0 | | | | |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

5. Comprobá que la última columna suma 10.000.
6. Calculá el promedio de llamadas atendidas por tanda.
7. Calculá el desvío estándar con los cuatro pasos y escribí una frase que lo explique a quien organiza la encuesta. Controlalo con el atajo: √(4 × 0,6 × 0,4).
8. Contá una situación de este caso en la que falle un supuesto.

**Para retomar:** guardá la tabla. La necesitás en la parte 3.

## 3. Doscientas tandas (60 min)

Antes de sortear, multiplicá cada probabilidad por 200 y anotá cuántas tandas esperás en cada fila. Anotá también cuánto te parece que se puede apartar la fila de «2 atendidas» sin que haya un error.

Elegí una vía: la A usa la hoja de cálculo y la B, papel. Las dos terminan en el punto «Comparar».

### Vía A: hoja de cálculo

Las fórmulas están con los nombres en español y, al lado, en inglés. Llevan **coma decimal** y **punto y coma** entre los datos de una función. Si tu programa usa punto decimal, escribí `0.6`. Si no acepta el punto y coma, probá con coma. En LibreOffice se elige en las opciones de Calc, en Fórmula, Separadores. Si marca un error de nombre, probá con el nombre en inglés. Si el error es con `DESVEST.P`, probá `DESVESTP` o `STDEV.P`. La primera vez con una hoja de cálculo, esta vía puede llevar un poco más de una hora. Está bien cortar antes de «Comparar» y seguir otro día.

Si ya armaste la hoja de la clase 9, abrí una pestaña nueva en ese archivo. Si no, empezá con un archivo vacío: los pasos son los mismos.

**Armar una tanda.**

1. En `A1` escribí `Probabilidad` y en `B1`, `0,6`.
2. En la fila 3, de `A3` a `E3`, escribí los títulos: `Llamada 1`, `Llamada 2`, `Llamada 3`, `Llamada 4` y `Atendidas`.
3. En `A4` escribí esta fórmula y apretá Intro:

   | En español | En inglés |
   |---|---|
   | `=SI(ALEATORIO()<$B$1;1;0)` | `=IF(RAND()<$B$1;1;0)` |

   `ALEATORIO()` da un número al azar entre 0 y 1. Queda por debajo de 0,6 en 6 de cada 10 casos: ahí la fórmula pone 1, que es «atendida». Si no, pone 0. Los signos `$` hacen que siga mirando `B1` cuando la copies.

**Copiarla 200 veces.**

4. Copiá `A4` (Ctrl + C; en Mac, ⌘ + C). En el cuadro de nombre, que está arriba a la izquierda y muestra la celda actual, escribí `A4:D203` y apretá Intro. Se marcan 200 filas por 4 columnas. Pegá (Ctrl + V).
5. En `E4` sumá la tanda: `=SUMA(A4:D4)`, en inglés `=SUM(A4:D4)`. Copiala, marcá `E4:E203` del mismo modo y pegá.

**Probar que está bien.** Hacelo antes de confiar en la hoja.

6. Poné `1` en `B1`: toda la columna E tiene que dar 4. Poné `0`: toda tiene que dar 0. Volvé a poner `0,6`: tienen que aparecer distintos números entre 0 y 4. Si solo aparecen 0 y 4, las cuatro columnas usan el mismo número al azar: revisá que la fórmula del punto 3 esté en las cuatro.

**Fijar las 200 tandas.** Los números cambian cada vez que escribís algo. Para compararlos hay que dejarlos quietos.

7. En `G3` escribí `Fijadas`. Copiá `E4:E203`, parate en `G4` y elegí Editar ▸ Pegado especial ▸ Pegado especial. Desmarcá «Pegar todo» y «Fórmulas», dejá marcado «Números» y aceptá. En otra hoja de cálculo, buscá la opción de pegar solo los valores.
8. Parate en `G4`: arriba tiene que verse un número, no una fórmula. La columna E ya cambió y es normal. G guarda las 200 tandas que copiaste, y son las que valen.

**Contar.**

9. En `I4` a `I8` escribí 0, 1, 2, 3 y 4. En `J4` escribí `=CONTAR.SI($G$4:$G$203;I4)`, en inglés `=COUNTIF($G$4:$G$203;I4)`. Copiala en `J5` a `J8`.
10. En `J9` escribí `=SUMA(J4:J8)`, en inglés `=SUM(J4:J8)`. Tiene que dar 200.
11. En `J10`, el promedio: `=PROMEDIO(G4:G203)`, en inglés `=AVERAGE(G4:G203)`. En `J11`, el desvío: `=DESVEST.P(G4:G203)`, en inglés `=STDEV.P(G4:G203)`.

**Ver cuánto cambia.**

12. En `L4` escribí `=CONTAR.SI($E$4:$E$203;2)`, en inglés `=COUNTIF($E$4:$E$203;2)`. Cuenta las tandas con 2 atendidas en la columna que sigue viva. Apretá F9 diez veces y anotá los diez números. Si F9 no hace nada, escribí cualquier cosa en una celda vacía.

### Vía B: papel

1. Cortá 10 papelitos iguales y marcá 6. Doblalos y mezclalos. Para cada llamada sacá uno, anotá si estaba marcado, **devolvelo y mezclá**. Hacé 10 tandas de cuatro y anotá cuántas marcas tuvo cada una.
2. Diez tandas son pocas para comparar. Usá también estas 200, que sorteó un programa y son las primeras que salieron. Cada cifra es una tanda y dice cuántas llamadas se atendieron. Contá, de a un renglón, cuántas veces aparece cada una. La suma tiene que dar 200.

   ```
   22232 32312 31234 34232
   22231 23232 22334 33122
   33233 41313 24331 23443
   21223 21341 42212 30442
   13121 34221 23423 12314
   23332 12314 31212 13222
   13312 31322 21222 33322
   33334 34102 33142 23212
   22232 21323 12312 31323
   21323 43221 34223 12344
   ```

3. Calculá el promedio de las 200 con tus conteos.
4. El mismo programa sorteó otras diez hojas de 200. Las tandas con 2 atendidas fueron 63, 66, 76, 79, 68, 74, 70, 67, 82 y 70.

### Comparar

1. Completá, con lo que salió en `J4` a `J8` o en tu conteo de las 200:

| Atendidas | Esperado | Salió | Diferencia | Desvío del conteo | Diferencia ÷ desvío |
|---|---|---|---|---|---|
| 0 | | | | 2,2 | |
| 1 | | | | 5,1 | |
| 2 | | | | | |
| 3 | | | | 6,7 | |
| 4 | | | | 4,7 | |

2. El desvío que falta calculalo vos: √(200 × probabilidad × (1 − probabilidad)).
3. ¿Qué fila se apartó más, medida en desvíos? ¿Es común o pide revisar?
4. Mirá los diez conteos de tandas con 2 atendidas. ¿Entre qué valores se movieron? Compará con lo que anotaste antes de sortear.
5. Escribí qué muestra tu hoja y **qué no muestra** sobre las llamadas de verdad.

No cambies una tanda porque te parezca rara. Si una fila pasa de tres desvíos, repetí la prueba del punto 6 de la vía A o volvé a contar. Si está todo bien, dejala: puede pasar.

**Para retomar:** guardá la tabla, los diez conteos y tus respuestas.

## 4. Un caso nuevo (25 min)

Un restaurante toma reservas en mesas de cuatro. Anotó cuántas personas se presentaron en cada una de las últimas 100 mesas reservadas:

| Se presentaron | Mesas |
|---|---|
| 0 | 16 |
| 1 | 2 |
| 2 | 3 |
| 3 | 4 |
| 4 | 75 |

De las 400 personas anotadas vinieron 320: 8 de cada 10. El encargado arma una tabla como la de la parte 2 con 0,8. Le da un promedio de 3,2 personas por mesa, igual que el registro. «Entonces la tabla sirve. Me dice que una mesa vacía es rarísima, así que no hace falta tener lista de espera».

¿Tiene razón? Escribí tu recomendación para el sábado, con las cuentas que la sostienen y con lo que estos datos no permiten saber.

## 5. Contrastar (10 min)

En el sitio, pegá la tabla de la parte 2 con el promedio y el desvío, la comparación de la parte 3 con lo que muestra y lo que no, y tu recomendación para el restaurante. Antes de abrir la resolución, marcá la cuenta de la que estás menos seguro o segura y escribí por qué. Después compará.

> **Fuentes:** la figura 3.5 es de [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf), de Charles M. Grinstead y J. Laurie Snell, versión del 4 de julio de 2006, GFDL, solo enlace. Los nombres de las funciones y la forma de fijar los números al azar se consultaron en la [Ayuda de LibreOffice 26.8](https://help.libreoffice.org/latest/es/text/scalc/01/04060106.html), Mozilla Public License 2.0. Los casos y las tandas son propios.
