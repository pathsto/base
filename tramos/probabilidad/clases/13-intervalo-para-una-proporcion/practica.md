# Doce de cuarenta, y cero de cuarenta (145 min)

Sin las lecturas optativas, la práctica suma 145 minutos. Hay dos lecturas cortas **optativas**, al final de las partes 1 y 3, que agregan 10. Lo demás de la clase se hace entero sin ellas.

**Ayuda permitida: sin ayuda para calcular, decidir y escribir.** Podés usar calculadora y consultar la documentación de tu hoja de cálculo. Si leés una fuente en inglés, vale un diccionario o un traductor. Todos los casos son **ficticios**. Podés cortar entre una parte y otra. Si la hacés en dos sesiones, un buen corte es el final de la parte 2.

**El caso.** Una línea de colectivos hizo miles de viajes el mes pasado. Alguien sorteó 40 y miró el registro: **12 llegaron tarde**, el 30 %. Querés decir algo sobre todos los viajes del mes.

**Qué necesitás:** papel, tijera, una bolsa y una hoja de cálculo. Usamos LibreOffice Calc, que es gratuita. Si no podés usar ninguna, la parte 2 tiene una salida en papel.

## 1. Remuestras a mano (25 min)

Repasá «Qué supone», de la primera lectura, y anotá qué supone el método sobre la muestra.

1. Numerá 40 papelitos del 1 al 40, uno por viaje. Los viajes 1 a 12 son los que llegaron tarde.
2. **Antes de sacar**, anotá entre qué cantidades creés que van a caer tus conteos.
3. Sacá un papelito, anotá el número, **devolvelo** y mezclá. Hacelo 40 veces. Eso es una remuestra. Contá cuántos números van del 1 al 12.
4. Hacé otra remuestra, así tenés dos. Completá cuatro conteos con las dos primeras de abajo. Si querés, hacé vos las cuatro.
5. En una de tus remuestras, buscá un número repetido y uno que no salió. ¿Qué pasaría con el conteo si no devolvieras los papelitos?

No descartes una remuestra porque te parezca rara. Si no podés sortear, usá estas cuatro, sorteadas por un programa:

```
A: 21 10 26  4  5 35  7 24 38  4 33 14  3  6 28 27  5 16  6 36
   28  4 37  8 15 38  4 37 38 26  4 15  3 36  9 19 27 10 35  8
B: 37 20 36 12  7 38 37 13 24  7 36  5 37  4 40 14 32 35 28 21
   30 38 30 24 20 16 12 16  6 37 20 34 32 22 29 19 39  5  8 33
C: 27 11 22 10 32 27  3  5 36 37 21 22 23 39 32 38 30  5  6 18
   31  5  4 20 37 29 19 25 23  2 30 23 11 40  8 32  4 14 19  9
D: 16 26 26 32  6 11 29 26 36 18  9 28 36 18 27 23 25 15 10  6
   12 10 15 15  1 32 38 12 17 19  1 10 27 35 24 40 37 21  9 33
```

**Para retomar:** guardá los cuatro conteos y tu predicción.

### Optativa: leer a Poldrack (5 min)

**Esta parte es optativa.** Si la salteás, no ves contado por otra persona lo que supone el método. La primera lectura ya lo dice: pasá a la parte 2.

Leé el segundo párrafo de la §8.5.1 de [Statistical Thinking for the 21st Century](https://statsthinking21.github.io/statsthinking21-core-spanish-site/resampling-and-simulation.html), de Poldrack. Compará lo que supone el método sobre la muestra con lo que anotaste al empezar esta parte.

## 2. Mil remuestras en la hoja (45 min)

Las celdas se nombran con la letra de la columna y el número de la fila: B1 está en la columna B, fila 1. Toda fórmula empieza con `=`.

Escribimos las fórmulas con punto y coma entre los datos y coma decimal. Según tu configuración, puede hacer falta coma entre los datos y punto decimal: `0.025`.

| Celda | Qué escribir | En inglés |
|---|---|---|
| A1 y B1 | `tarde` y `12` | |
| A2 y B2 | `viajes` y `40` | |
| D5 | `=SI(ALEATORIO.ENTRE(1;$B$2)<=$B$1;1;0)` | `=IF(RANDBETWEEN(1;$B$2)<=$B$1;1;0)` |
| A5 | `=SUMA(D5:AQ5)` | `=SUM(D5:AQ5)` |

La fórmula de D5 saca un papelito de tu propia muestra, la bolsa de la parte 1: elige un entero del 1 al 40, que son tus 40 viajes, y escribe 1 si es 12 o menos, o sea, si ese viaje llegó tarde. Si no, escribe 0. Cada celda elige otra vez entre los 40, y eso equivale a devolver el papelito cada vez. Los signos `$` hacen que siempre mire B1 y B2 cuando la copies.

1. Copiá D5. En el **cuadro de nombre**, a la izquierda de la barra de fórmulas, escribí `D5:AQ1004`, apretá Enter y pegá. Quedan 40 columnas por 1000 filas: cada fila es una remuestra.
2. Copiá A5 y pegala en `A5:A1004`. La columna A tiene los 1000 conteos.
3. **Dejalos fijos.** Los números al azar se sortean de nuevo cada vez que la hoja recalcula. Copiá `A5:A1004`, parate en B5 y elegí Editar ▸ Pegado especial ▸ Pegado especial. Dejá marcado «Números» y desmarcá «Pegar todo» y «Fórmulas». Ahora B no cambia. Es normal que A siga cambiando y ya no coincida con B.
4. **Antes de calcular los percentiles**, anotá entre qué porcentajes creés que va a quedar el intervalo.
5. Escribí las tres cuentas:

| Celda | Qué escribir | En inglés |
|---|---|---|
| D1 | `=PERCENTIL(B5:B1004;0,025)` | `=PERCENTILE(B5:B1004;0,025)` |
| D2 | `=PERCENTIL(B5:B1004;0,975)` | `=PERCENTILE(B5:B1004;0,975)` |
| D3 | `=PROMEDIO(B5:B1004)` | `=AVERAGE(B5:B1004)` |

6. D3 sirve de control: tiene que dar cerca de 12. Si no, revisá B1, B2 y que las sumas lleguen hasta AQ.
7. Si D1 o D2 dan un número con decimales, redondealo al entero más cercano. Dividí los dos por 40: ese es tu intervalo del 95 %.

Esta hoja sirve para muestras de 40. Con otra cantidad, además de B2, cambiá cuántas columnas suma y copia: tiene que haber una por dato.

**Si algo falla.** Si la hoja no reconoce una función, probá con el nombre de la otra columna. Si marca error en la fórmula, cambiá los separadores. Si al pegar avisa que ahí ya hay datos, aceptá: en esta parte no se pierde nada que necesites. En Excel en español los nombres son los mismos, y para dejar fijos los conteos se usa Pegado especial ▸ Valores.

**Sin hoja de cálculo.** Usá estos 1000 conteos, que hizo un programa. Sacá los 25 más bajos y los 25 más altos, como en la primera lectura:

| Viajes tarde | 4 | 5 | 6 | 7 | 8 | 9 a 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| Remuestras | 1 | 5 | 19 | 37 | 50 | 822 | 35 | 16 | 9 | 6 |

**Para retomar:** guardá la hoja, los dos percentiles y el intervalo.

## 3. Qué afirma y qué no (20 min)

1. Escribí en dos oraciones, para quien dirige la línea, qué se sabe del porcentaje de viajes que llegaron tarde en el mes. Una tiene que decir qué quiere decir el 95 %.
2. La empresa publicó que en ese mes llegó tarde el 25 % de los viajes. ¿Tu muestra lo contradice?
3. Un pasajero dice que llegó tarde más de la mitad. ¿Qué le contestás?
4. Te enterás de que los 40 viajes se sortearon solo entre los de la mañana. ¿Qué cambia en tu primera respuesta? ¿Se arregla con 10.000 remuestras?
5. Compará tus dos oraciones con «Cómo decirlo», de la segunda lectura. ¿Alguna dice algo que ahí está mal? Corregila y guardá las dos versiones.

**Para retomar:** guardá las dos oraciones y tus respuestas.

### Optativa: leer a Irizarry (5 min)

**Esta parte es optativa.** Si la salteás, no ves la misma corrección en otro libro. La segunda lectura ya la explica: pasá a la parte 4.

Leé el párrafo de la §15.6.2 de la [Introducción a la ciencia de datos](https://rafalab.dfci.harvard.edu/dslibro/inference.html), de Irizarry. Allí *p* es el valor real. ¿Alguna de tus dos oraciones, antes de corregirla, decía lo que el autor llama incorrecto?

## 4. Cero de cuarenta (20 min)

La misma ciudad tiene miles de lectoras de tarjeta. Alguien sorteó 40 y probó cada una una vez. **No falló ninguna.**

1. **Antes de tocar la hoja**, anotá qué intervalo va a dar el bootstrap.
2. Cambiá B1 por 0 y mirá la columna A, que se recalcula. No mires la B, que quedó fija. Sin hoja, imaginá la bolsa de papelitos. Si algún conteo no da 0, revisá que la fórmula de D5 diga `$B$1` y volvé a copiarla en todo el rango.
3. Explicá por qué pasa eso, mirando la fórmula o la bolsa.
4. Una persona escribe: «El intervalo va del 0 % al 0 %, así que no falla ninguna lectora de la ciudad». Suponé que falla el 2 %. ¿En cuántas de cada 100 muestras de 40 no se vería ninguna falla? En la calculadora, multiplicá 0,98 por sí mismo 40 veces.
5. Aplicá la regla del tres. Después comprobala: si fallara justo ese porcentaje, ¿en cuántas de cada 100 muestras no se vería ninguna falla?
6. Escribí qué se puede afirmar de las lectoras y qué supone la cuenta.

**Para retomar:** guardá la conclusión del punto 6 y poné otra vez 12 en B1.

## 5. Tres informes nuevos (25 min)

Cada informe quiere hablar de todo lo que nombra. Para cada uno, escribí qué intervalo pondrías, o por qué no pondrías ninguno, y qué dato pedirías.

- **A. Una app de bicicletas compartidas.** Mandó una encuesta a todas las personas que la usan y contestaron 2000. De ellas, 1300 están conformes. El bootstrap da de 63 % a 67 %. El informe dice: «Entre el 63 % y el 67 % de quienes usan la app está conforme».
- **B. Una fábrica de calefactores.** Hizo 500 y tomó uno. Lo encendió 90 veces en una tarde y arrancó siempre. El informe dice: «Falla como mucho un 3,3 % de los calefactores».
- **C. Un depósito de frascos.** Sorteó 50 cajas entre miles, y una tenía un frasco roto. El bootstrap da de 0 % a 6 %. El informe dice: «Con un 95 % de confianza, entre el 0 % y el 6 % de las cajas tiene algo roto».

**Para retomar:** guardá lo que decidiste en cada informe y por qué.

## 6. Contrastar (10 min)

En el sitio, pegá los cuatro conteos de la parte 1, tu intervalo, las dos oraciones corregidas, la conclusión sobre las lectoras y lo que decidiste en los tres informes. Antes de abrir la resolución, marcá el informe del que estás menos seguro o segura y escribí por qué. Después compará.

> **Fuente:** el sorteo, la suma y el pegado de números fijos se revisaron en la ayuda de LibreOffice, en [funciones matemáticas](https://help.libreoffice.org/latest/es/text/scalc/01/04060106.html), y PERCENTIL, en [funciones estadísticas](https://help.libreoffice.org/latest/es/text/scalc/01/04060184.html). Los colectivos, las lectoras, los tres informes y sus números son propios.
