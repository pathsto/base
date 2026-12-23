# Para comparar tus cuentas

## 1. El dato que no puede ser

1. Promedio 6,1 pies y mediana 5,74. La mediana describe mejor a un varón del grupo. El promedio está corrido por un solo valor de 180 pies, que es imposible.
2. Se quitan 180 − 6 = 174 pies, repartidos entre 500: 174 ÷ 500 = 0,348. El promedio baja **unos 0,35 pies**, de 6,1 a cerca de 5,75, casi igual que la mediana.
3. No. El texto dice que, con 1.000 datos de cierta forma, se esperan unos 7 fuera del límite sin que haya ningún error. La regla dice cuáles mirar, no cuáles borrar.

## 2. A mano

```text
        x   x x x x   x x x x   x   x x   x       x   x
+---------+---------+---------+---------+---------+---------+
0         5         10        15        20        25        30
minutos
```

Vale cualquier descripción que se vea en el dibujo. Por ejemplo: nadie esperó menos de 4 minutos, no hay valores repetidos, están más juntos entre 6 y 14 y se separan hacia la derecha.

Ordenados: 4, 6, 7, **8, 9**, 11, 12, **13**, 14, 16, **18, 19**, 21, 25, 27.

| | Con 27 | Con 177 |
|---|---|---|
| Media | 210 ÷ 15 = **14** | 360 ÷ 15 = **24** |
| Mediana | **13** | **13** |
| Q1 | (8 + 9) ÷ 2 = **8,5** | **8,5** |
| Q3 | (18 + 19) ÷ 2 = **18,5** | **18,5** |
| Rango intercuartil | **10** | **10** |

Sube solo la media: los 150 minutos de más se reparten entre 15, y son 10 para cada uno. Los otros cuatro quedan igual porque el 27 ya era el mayor y lo sigue siendo. En el dibujo, la marca de 177 quedaría a casi seis veces el largo de tu línea.

Si te dio Q1 = 8 y Q3 = 19, dejaste la mediana fuera de las mitades. Es otra regla válida, pero no la que usa la hoja con `CUARTIL.INC`.

## 3. Elegir el resumen

**El cartel.**

| Número | Esperaron eso o menos |
|---|---|
| 13, la mediana | 8 de 15 |
| 19, el entero que sigue a Q3 | 12 de 15 |
| 24, la media | 13 de 15 |

Con 18, el entero de abajo, son 11 de 15.

Los tres hacen verdadera la frase «la mayoría», y los tres se pueden defender **con esa cuenta al lado**. Con 13, casi la mitad espera más y puede sentirse engañada. Con 19 o 24 se cumple mucho más seguido. El 24 cumple 13 de 15 en estos datos, pero no por ser la media: si el sistema se hubiera caído dos horas más, la media sería 32 y la espera de los demás no habría cambiado. Lo que no vale es elegir un número sin contar cuántas personas lo cumplen.

**El estacionamiento.** Va la **media**: 300 × 24 × 2 = **14.400 pesos**. Con la mediana son 300 × 13 × 2 = 7.800, y quedarían 6.600 sin cubrir, porque la mediana no se entera de cuánto esperaron las personas de arriba.

**Qué supone.** Que las próximas 300 esperas se parecen a estas 15, también en la caída del sistema: una cada 15 personas. Eso es lo primero que conviene averiguar. Si no se cae ninguna vez y esa espera hubiera sido de 27, la media sería 14 y harían falta 300 × 14 × 2 = 8.400. Con un solo caso no se sabe si es algo de todas las semanas o de una vez por año. También es una buena respuesta dar los dos números y explicar de qué depende.

## 4. La hoja

| | Original | A: 177 | B: vacía | C: cero |
|---|---|---|---|---|
| Cuántos | 15 | 15 | **14** | 15 |
| Total | 210 | 360 | 189 | 189 |
| Media | 14 | 24 | **13,5** | **12,6** |
| Mediana | 13 | 13 | **12,5** | **12** |
| Q1 | 8,5 | 8,5 | 8,25 | 7,5 |
| Q3 | 18,5 | 18,5 | 17,5 | 17 |
| Rango intercuartil | 10 | 10 | 9,25 | 9,5 |

Esta tabla sale de un programa propio que imita esas funciones. No son capturas de LibreOffice.

**Por qué B y C no dan lo mismo.** El total es igual, 189. En B se divide por los 14 números que hay y en C, por 15, porque el cero cuenta como una espera de 0 minutos. La fila «cuántos» es la que avisa.

En el gráfico, con A un punto queda muy arriba y los demás se aplastan abajo. Con B falta un punto y con C aparece uno sobre el cero.

**Cuartiles en B.** Con 14 datos, las mitades son 4, 6, 7, **8**, 9, 11, 12 y 13, 14, 16, **18**, 19, 25, 27: la regla de papel da 8 y 18, y la hoja, 8,25 y 17,5. Si sumaste el 12,5 a las dos mitades, te dio 8,5 y 17. La del papel y la de la hoja están bien hechas: con cantidad par, `CUARTIL.INC` busca una posición entre dos datos y la regla de las mitades no.

## 5. El club

Los comprobantes que hay son 11 y suman 880 pesos. La media es 880 ÷ 11 = 80. Para 12 partidos: 12 × 80 = **960 pesos**.

Una respuesta posible:

> Recomiendo separar unos 960 pesos. La mediana de 50 está bien calculada, pero no sirve para un total: con 600 no llegamos ni a los 880 que ya sabemos que gastamos. El viaje de 430 es raro, pero se paga, y todas las temporadas hay uno. Dejé vacío el partido sin comprobante, porque no fue gratis: no sabemos cuánto costó. Los dos ceros quedan, porque jugar en casa cuesta 0. La media de los 11 es 80, y por 12 da 960. Supongo que el que falta se parece a los otros y que la próxima temporada tiene los mismos partidos en casa y un solo viaje largo. Estos datos no dicen si subieron los precios.

**No puede faltar:** un total que incluya el 430, los ceros adentro, la vacía afuera o estimada, y algo que los datos no muestran.

También vale:

- Sumar los 880 conocidos y estimar aparte el que falta, por ejemplo con 50: 930. Hay que decir que es una estimación.
- Separar por tipo: dos en casa a 0, el lejano a 430 y los demás a su media. Los ocho cercanos suman 450, unos 56 cada uno. Con nueve cercanos da 430 + 9 × 56,25 = 936,25. Supone que el que falta fue un partido cercano, y eso hay que averiguarlo.
- Agregar un margen, si explicás de dónde sale.

Si te dio 880, contaste la celda vacía como un cero: 880 ÷ 12 × 12. Si elegiste la mediana «porque hay un valor enorme», aplicaste una receta. La mediana sirve cuando importa el caso del medio, y acá había que pagar todos.

> **Fuente:** los números de la parte 1 son de la [Introducción a la ciencia de datos, §§11.1 a 11.4](https://rafalab.dfci.harvard.edu/dslibro/robust-summaries.html), de Rafael A. Irizarry, CC BY-NC-SA 4.0, solo enlace. Las otras cuentas salen de un programa propio.
