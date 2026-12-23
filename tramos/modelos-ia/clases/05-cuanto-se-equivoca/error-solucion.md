# La cuenta decide

Casos ficticios. Corregiría **C, D, I y J**.

## Medición 1

**A es correcta.** «Silla» tenía 1/4: 1 → 1/2 → 1/4, dos mitades. Cómo se reparte el resto no entra en esa cuenta.

**B es correcta.** «Puerta» tenía 1/8, la mitad de 1/4. Una mitad más es 1 bit más: 3 contra 2.

**C es falsa.** El ejemplo es cierto y la regla no. De 1/4 a 1/2 baja de 2 a 1, que justo es la mitad. De 1/8 a 1/4 baja de 3 a 2, y 2 no es la mitad de 3. Firmaría: «Duplicar la probabilidad **resta 1 bit**». B usa la misma regla en el otro sentido y por eso está bien.

## Medición 2

| Token | R | T |
| --- | --- | --- |
| 1 | 1 | 2 |
| 2 | 1 | 2 |
| 3 | 3 | 1 |
| 4 | 1 | 1 |
| **Suma** | **6** | **6** |
| **Promedio** | **1,5** | **1,5** |

**D es falsa.** Empatan en 1,5. R ganó 1 bit en cada uno de los dos primeros tokens y perdió 2 en el tercero. Cuenta tokens ganados y se olvida de cuánto se ganó o se perdió en cada uno. Firmaría: «En este texto, los dos predijeron igual de bien».

**E es correcta.** R: 1/2 × 1/2 × 1/8 × 1/2 = 1/64. T: 1/4 × 1/4 × 1/2 × 1/2 = 1/64. Seis mitades cada uno, igual que las sumas. Esta nota ya contradice a D.

**F es correcta.** Un token con probabilidad 1 suma 0 bits y cuenta como medido: 6/5 = 1,2. Baja en los dos por igual, porque se agregó a los dos.

## Medición 3

**G es correcta.** El total pasa de 4 a 4 + 4 = 8, y la cuenta de «viento», de 0 a 1: 1/8, que son 3 bits.

**H es correcta.** «Sol» pasa de 3/4 a 4/8 = 1/2. La sorpresa sube de 0,42 a 1. Es lo que se paga por darles algo a los pares nunca vistos.

**I es falsa.** 0 bits es la sorpresa de una probabilidad de **1**. Partiendo 1 al medio nunca se llega a 0, así que no hay un número que anotar. Firmaría: «Sin tocar las cuentas, la sorpresa de “viento” no se puede calcular».

**J es falsa.** La fila quedaría 3, 1, 1, 0, con total 5, y sus proporciones suman 1. Pero se eligió qué cuenta cambiar **después de ver qué siguió**. Con ese permiso, un modelo puede mejorar su número en cualquier prueba en la que haya fallado. Además, `<fin>` sigue en 0. Firmaría: «Se suma 1 a todas las cuentas de la fila, decidido antes de medir y en los dos modelos». La prueba mínima: con la regla de J, «viento» tiene 1/5; con la de G, 1/8. La diferencia sale de haber mirado la respuesta.

## Qué mirar

C se cae con un segundo ejemplo. D, haciendo la suma. I, preguntándose qué modelo tiene 0 bits. En J la cuenta está bien: lo que falla es cuándo se tomó la decisión.

Los casos y las notas son propios.
