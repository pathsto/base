# Cuántos datos más para dudar la mitad (9 min)

En la bolsa de esperas de 4, 10 y 16 minutos, el promedio de los cuadrados pasó de 24 en los datos a 12 en las medias de dos. Con el doble de papelitos quedó la mitad.

Con muestras de cuatro hay 81 posibles. Un programa las listó todas y ese promedio dio 6, la cuarta parte de 24. Pero el desvío estándar es la **raíz** de ese número: √6 ≈ 2,45, y 2,45 es **la mitad** de 4,9.

## La regla

> desvío estándar de las medias = desvío estándar de los datos ÷ √(tamaño de la muestra)

Ese desvío de las medias se llama **error estándar** (*standard error*). El nombre engaña: no habla de una equivocación, sino de cuánto suele alejarse la media de una muestra de la media de todos los datos.

Caso **ficticio**. En un peaje, el tiempo que tarda cada auto tiene un desvío estándar de 40 segundos. Elegimos autos al azar y calculamos la media:

| Autos en la muestra | Cuenta | Error estándar |
|---|---|---|
| 4 | 40 ÷ 2 | 20 segundos |
| 16 | 40 ÷ 4 | 10 segundos |
| 64 | 40 ÷ 8 | 5 segundos |

Cada fila tiene cuatro veces más autos que la anterior y la mitad de error estándar. Pasar de 4 a 16 pide 12 autos más y quita 10 segundos. Pasar de 16 a 64 pide 48 más y quita solo 5. **Cada mejora cuesta más que la anterior.**

## Cómo se lee ese número

El error estándar es una distancia **típica**, no un tope. Con 16 autos, es común que la media quede a 10 segundos o menos de la real, y no tiene nada de raro que quede a 15. En la práctica vas a contar cuántas medias caen cerca.

Tampoco dice nada sobre un auto suelto. Con 64 autos, la media suele quedar a unos 5 segundos de la real, pero los autos siguen teniendo un desvío de 40.

Y no es la distancia entre dos muestras. Cada media se aleja de la real por su lado, así que entre dos medias la diferencia típica es algo mayor.

## Qué supone la cuenta

- **Los datos se eligen al azar**, del grupo que queremos conocer.
- **Cada dato es independiente**: saber cuánto tardó un auto no dice nada de otro. Cinco autos de la misma caravana no cuentan como cinco.
- **Sabemos el desvío de los datos.** En la bolsa lo calculamos. En un caso real casi nunca se conoce, y se usa el de la propia muestra. Con pocos datos, ese reemplazo puede quedar lejos.

En la regla no aparece el tamaño del grupo completo. Si por el peaje pasan 10.000 autos o un millón, con el mismo desvío, 64 autos al azar dan casi la misma precisión. Eso vale mientras la muestra sea una parte chica del total: si te llevás más de la mitad del grupo sin repetir, la media varía menos que lo que dice la regla.

## Te toca completar

Con 64 autos el error estándar es de 5 segundos. Alguien lo quiere de 2,5. Completá la razón: «Hacen falta ___ autos, porque…». Escribilo antes de pasar al chequeo.

> **Fuente:** que el error estándar del promedio de sorteos independientes es el desvío dividido por la raíz de la cantidad está en la [Introducción a la ciencia de datos, §14.8](https://rafalab.dfci.harvard.edu/dslibro/variables-aleatorias.html), de Rafael A. Irizarry, CC BY-NC-SA 4.0. Solo enlace; está contado con palabras propias. El peaje y sus números son propios.
