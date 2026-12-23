# Cuánto se aparta lo habitual (10 min)

Seguimos con Vera, el caso **ficticio**: tandas de cuatro tiros, 70 de cada 100 embocados. De 10.000 tandas, 81 terminan con 0 aciertos, 756 con 1, 2.646 con 2, 4.116 con 3 y 2.401 con 4.

## Primero, el promedio

Sumamos todos los aciertos y los repartimos entre las tandas:

0 × 81 + 1 × 756 + 2 × 2.646 + 3 × 4.116 + 4 × 2.401 = 28.000

28.000 ÷ 10.000 = **2,8 aciertos por tanda**. Ninguna tanda termina con 2,8. Es el promedio de muchas, también llamado **media** o valor esperado.

## Después, cuánto se apartan

Una tanda con 3 aciertos quedó a 0,2 del promedio. Una con 0, a 2,8. ¿Cuánto es lo habitual? El **desvío estándar** (*standard deviation*), o desviación estándar, lo resume en cuatro pasos:

1. Medir a qué distancia del promedio queda cada resultado.
2. Elevar esa distancia al cuadrado, es decir, multiplicarla por sí misma.
3. Promediar los cuadrados. Cada uno cuenta tantas veces como tandas tenga.
4. Sacar la raíz cuadrada.

| Aciertos | Distancia a 2,8 | Al cuadrado | Tandas | Cuadrado × tandas |
|---|---|---|---|---|
| 0 | 2,8 | 7,84 | 81 | 635,04 |
| 1 | 1,8 | 3,24 | 756 | 2.449,44 |
| 2 | 0,8 | 0,64 | 2.646 | 1.693,44 |
| 3 | 0,2 | 0,04 | 4.116 | 164,64 |
| 4 | 1,2 | 1,44 | 2.401 | 3.457,44 |

La última columna suma 8.400. Repartido entre 10.000 da 0,84: es el paso 3 y se llama **varianza** (*variance*). La raíz cuadrada de 0,84 es **0,92**, redondeado.

¿Para qué la raíz? Al elevar al cuadrado, la unidad pasó a ser «aciertos al cuadrado», que no significa nada en la cancha. La raíz vuelve a los aciertos.

## Cómo se lee

«Vera emboca 2,8 de cada cuatro en promedio, y una tanda suele apartarse de ahí alrededor de 0,9 aciertos».

Es un tamaño típico, no un límite: hay tandas con 0 y con 1, que se apartan bastante más. Como usa cuadrados, las tandas que quedan lejos pesan más que en un promedio común de distancias.

## Lo que no dice

Quizá leíste que el 68 % de los casos queda a un desvío o menos del promedio. Eso vale, aproximadamente, para datos con forma de campana. Con pocos resultados posibles, puede dar cualquier otra cosa. Tres jugadoras ficticias, tandas de cuatro:

| Emboca | Promedio | Desvío | Resultados a un desvío o menos | De cada 100 tandas |
|---|---|---|---|---|
| 50 de cada 100 | 2 | 1 | 1, 2 y 3 | 88 |
| 70 de cada 100 | 2,8 | 0,92 | 2 y 3 | 68 |
| 90 de cada 100 | 3,6 | 0,6 | 3 y 4 | 95 |

Con Vera da 68 por casualidad. Si necesitás saber cuántos casos quedan cerca, contalos en la tabla.

## Completá el que falta

Un taller **ficticio** dio diez clases. A seis vinieron 10 personas y a cuatro, 15. El promedio es 12.

- Distancias: 2 y 3. Al cuadrado: 4 y 9.
- Promedio de los cuadrados: (6 × 4 + 4 × 9) ÷ 10 = 6.

Falta el último paso. Escribí el desvío, con su unidad, y una frase que lo explique a quien compra los materiales. Guardala para comparar con tu lectura del chequeo.

> **Fuente:** los pasos del desvío y que la raíz devuelve la unidad de los datos están adaptados de [Desviación típica](https://es.wikipedia.org/w/index.php?title=Desviaci%C3%B3n_t%C3%ADpica&oldid=175713387), de colaboradores de Wikipedia, versión del 7 de octubre de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El mismo artículo limita la regla del 68 % a datos con forma de campana. Cambios: resumen, tablas y casos propios.
