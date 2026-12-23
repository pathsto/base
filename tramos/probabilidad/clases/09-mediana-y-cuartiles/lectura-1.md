# Dibujar primero, resumir después (8 min)

Un resumen cambia muchos números por uno solo. Es útil, pero esconde cosas. Por eso conviene mirar los datos antes.

## Quince entregas

Caso **ficticio**. Una rotisería anotó cuántos minutos tardaron 15 entregas. Ya ordenadas, de menor a mayor:

22, 24, 25, 25, 27, 28, 28, 30, 31, 31, 33, 35, 36, 37, 38

Para dibujarlas a mano alcanza con una línea con números y una marca por dato. Si un valor se repite, la marca va encima de la otra.

```text
          x     x     x
    x   x x   x x   x x   x   x x x x
+---------+---------+---------+---------+
20        25        30        35        40
minutos
```

En el dibujo se ve entre qué valores están, si se juntan en algún lado y si hay alguno muy apartado. Acá van de 22 a 38, sin huecos grandes.

## Dos maneras de buscar el centro

**La media** (*mean*), o promedio, reparte el total en partes iguales. Las 15 suman 450, y 450 ÷ 15 = **30 minutos**.

**La mediana** (*median*) es el valor del medio de la lista **ordenada**. Con 15 datos es el octavo: hay siete antes y siete después. Acá también es **30**. Si la cantidad es par, no hay uno solo en el medio y se promedian los dos centrales.

## Cambiar un solo valor

La última entrega no tardó 38 minutos: la moto se rompió y tardó **188**. Los otros 14 datos quedan igual.

| | Con 38 | Con 188 |
|---|---|---|
| Total | 450 | 600 |
| Media | 30 | **40** |
| Mediana | 30 | **30** |

La media subió 10 minutos, porque los 150 minutos de más se reparten entre las 15 entregas. Ahora vale 40, y 14 de las 15 entregas tardaron menos que eso.

La mediana no se movió, porque el octavo lugar lo sigue ocupando el 30. El dato que cambió ya estaba en la mitad de arriba y ahí se quedó.

¿Y si hubiera cambiado la entrega más corta, de 22 a 188? Ese dato pasa de una punta a la otra, y el octavo lugar lo ocupa el 31. La mediana sube un lugar en la lista. Con una cantidad impar, cambiar un solo dato, por enorme que sea, la lleva **como mucho al valor de al lado**. Si ese valor está cerca, el salto es chico; si está lejos, puede ser grande.

## Por qué no alcanza con los dos números

En otro local, seis entregas tardaron 10, 10, 10, 50, 50 y 50 minutos. La media es 30 y la mediana, también 30: el promedio de los dos centrales, 10 y 50. Son los mismos números que en la rotisería, pero ninguna entrega tardó nada parecido a 30. Hay dos grupos, quizás una zona cercana y otra lejana. Los resúmenes no lo dicen y el dibujo lo muestra enseguida.

El dibujo tampoco dice **por qué** un valor quedó apartado. Puede ser un error al anotar o algo que pasó de verdad, como la moto rota. Eso se averigua; no se borra el dato porque moleste.

> **Fuente:** que un solo valor enorme puede llevar la media tan lejos como se quiera, mientras la mediana casi no cambia, está contado con palabras propias a partir de la [Introducción a la ciencia de datos, §11.2](https://rafalab.dfci.harvard.edu/dslibro/robust-summaries.html), de Rafael A. Irizarry, CC BY-NC-SA 4.0. Solo enlace. Los locales y sus números son propios.
