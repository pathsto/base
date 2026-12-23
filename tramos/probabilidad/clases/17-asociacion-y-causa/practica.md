# ¿Qué más podría explicarlo? (165 min)

**Ayuda permitida: sin ayuda para calcular, decidir y escribir.** Podés usar calculadora. Para manejar la hoja de cálculo podés consultar su ayuda. Todos los casos son **ficticios**, salvo los de los textos de la parte 2. Podés cortar entre una parte y otra. Buenos lugares: antes de la parte 1, después de la 3 y después de la 7.

**Qué necesitás:** papel, un dado y, para la parte 4, una hoja de cálculo gratuita, como LibreOffice Calc. No hace falta haber usado una. Si no tenés dado o computadora, en cada parte hay una salida.

## 1. Bicicleta o moto (30 min)

Una empresa de mensajería anotó cuántos paquetes llegaron a horario. El depósito decide en qué viaja cada paquete cuando ya sabe a dónde va.

| | Bicicleta | Moto |
|---|---|---|
| Cerca | 720 de 800 | 190 de 200 |
| Lejos | 120 de 200 | 560 de 800 |

1. Antes de calcular, anotá cuál creés que gana en el total.
2. Calculá los cuatro porcentajes de la tabla y los dos totales.
3. ¿Qué parte de los paquetes de cada columna fue lejos?
4. Compará con la misma mezcla: imaginá que cada una lleva 500 paquetes cerca y 500 lejos. Escribí qué supone esa cuenta.
5. ¿Conviene separar por distancia? Contestá con dos datos del caso: cuándo se conoce la distancia y en qué influye.
6. Nombrá otra cosa que la tabla no muestra y que también podría explicar la diferencia que queda.

**Para retomar:** guardá la tabla con tus porcentajes.

## 2. Dos textos (20 min)

1. Abrí [«Paradoja de Simpson»](https://es.wikipedia.org/wiki/Paradoja_de_Simpson), en Wikipedia, y buscá «Tratamiento de cálculos del riñón». Dividí vos los seis pares de números y comprobá los porcentajes.
2. Abrí el [capítulo 19 de Introducción a la ciencia de datos](https://rafalab.dfci.harvard.edu/dslibro/la-correlaci%C3%B3n-no-implica-causalidad.html), de Irizarry. Leé el §19.3 hasta donde empiezan las fórmulas y el comienzo del §19.4, hasta que presenta su primer ejemplo.

Contestá: en el ejemplo de la tutoría, ¿cuál es la causa y cuál el efecto? ¿Qué tiene que cumplir Z para ser un factor de confusión? En la mensajería, ¿qué serían X, Y y Z?

Si una página no abre, usá la tabla de la primera lectura y pasá a la parte 3.

## 3. Dieciocho ascensores y un dado (35 min)

Un edificio de oficinas tiene 18 ascensores. Los llamados al servicio técnico de cada mes salen de **sumar dos dados**. Ningún ascensor es peor que otro.

1. Numeralos del 1 al 18. Tirá dos veces el dado para cada uno y anotá la suma: es el mes 1.
2. Marcá los **6 con más llamados** y los **6 con menos**. Si hay empate en el borde, sorteá quién entra.
3. Entre los 6 con más llamados, sorteá 3. A esos les pegás un cartel: «Apretá el botón una sola vez». Los otros 3 quedan sin cartel.
4. Antes de seguir, anotá qué promedio esperás en el mes 2 para los 6 con más llamados y para los 6 con menos.
5. Tirá de nuevo para los 18: es el mes 2. El dado no lee carteles.
6. Completá:

| Grupo | Promedio del mes 1 | Promedio del mes 2 |
|---|---|---|
| Los 6 con más llamados | | |
| … de esos, los 3 con cartel | | |
| … de esos, los 3 sin cartel | | |
| Los 6 con menos llamados | | |
| Los 18 | | |

7. Escribí la frase que publicaría alguien que solo mira los 3 con cartel. Después, qué fila de la tabla la pone en duda.

Cualquier tanda vale, también una donde los peores no mejoren. No la repitas.

**Si no tenés dado**, numerá seis papelitos del 1 al 6, sacá uno, devolvelo y repetí. **Si no podés sortear**, usá esta tanda. La sorteó un programa y es la primera que salió:

```
Ascensor   1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18
Mes 1      8  6  3  6  6  3  9  8  5  8  7  3  7  6  7  8  4  9
Mes 2      7  7  8 10  4  7  4  4  4 10  6  6  5 10  6 11  6  6
```

Los 6 con más llamados son 1, 7, 8, 10, 16 y 18. Los 6 con menos son 3, 6, 9, 12, 17 y, por sorteo entre los empatados en 6, el 4. El otro sorteo les dio cartel al 8, al 10 y al 18.

**Para retomar:** guardá la tabla completa.

## 4. Doscientos ascensores en la hoja (35 min)

Ahora hay dos edificios de 200 ascensores. En el **parejo**, los llamados son dos dados nuevos cada mes. En el **desparejo**, cada ascensor tiene un dado que queda fijo, porque algunos son peores de verdad, y otro nuevo cada mes.

**Antes de empezar.** Una celda se nombra con su columna y su fila: B6 es la columna B, fila 6. `B6:B205` son todas las celdas de B6 a B205. Una fórmula empieza con `=`. Acá los datos de una función se separan con punto y coma, como en las hojas configuradas con coma decimal. Si la tuya usa punto decimal y te marca un error, probá con coma: `ALEATORIO.ENTRE(1,6)`.

1. En la fila 5 escribí los títulos: `Fijo` en A5, `Desparejo 1` en B5, `Desparejo 2` en C5, `Parejo 1` en D5 y `Parejo 2` en E5.
2. Escribí estas fórmulas en la fila 6:

| Celda | En español | Con los nombres en inglés | Qué hace |
|---|---|---|---|
| A6 | `=ALEATORIO.ENTRE(1;6)` | `=RANDBETWEEN(1;6)` | El dado que queda fijo |
| B6 y C6 | `=$A6+ALEATORIO.ENTRE(1;6)` | `=$A6+RANDBETWEEN(1;6)` | El fijo más uno nuevo |
| D6 y E6 | `=ALEATORIO.ENTRE(1;6)+ALEATORIO.ENTRE(1;6)` | `=RANDBETWEEN(1;6)+RANDBETWEEN(1;6)` | Dos dados nuevos |

El signo `$` hace que B6 y C6 miren siempre la columna A.

Controlá la fila 6 antes de copiarla. A6 tiene que dar un entero de 1 a 6; B6 y C6, entre 1 y 6 más que A6; D6 y E6, entre 2 y 12. Si algo no cierra, corregilo ahora.

3. Seleccioná `A6:E6` y copiá. En el **cuadro de nombre**, a la izquierda de la barra donde se escriben las fórmulas, poné `A6:E205` y apretá Intro. Pegá. Si la hoja avisa que ahí ya hay datos, aceptá reemplazarlos.
4. Arriba, escribí las cuentas de los ascensores que tuvieron **10 llamados o más** en el mes 1:

| Celda | En español | Con los nombres en inglés | Qué hace |
|---|---|---|---|
| B1 | `=CONTAR.SI(B6:B205;">=10")` | `=COUNTIF(B6:B205;">=10")` | Cuántos son |
| B2 | `=PROMEDIO.SI(B6:B205;">=10";B6:B205)` | `=AVERAGEIF(B6:B205;">=10";B6:B205)` | Su promedio del mes 1 |
| B3 | `=PROMEDIO.SI(B6:B205;">=10";C6:C205)` | `=AVERAGEIF(B6:B205;">=10";C6:C205)` | El promedio de **esos mismos** en el mes 2 |

En D1, D2 y D3 poné lo mismo para el edificio parejo: cambiá B por D y C por E.

5. Antes de mirar B3 y D3, anotá en cuál de los dos edificios esperás que bajen más.
6. Apretá F9 cinco veces y anotá cada vez B3 y D3. Si F9 no hace nada, escribí cualquier cosa en una celda vacía.

**Control.** B1 y D1 suelen quedar entre 23 y 44. Si dan 0 o 1, las fórmulas no se pegaron en las 200 filas: repetí el paso 3. B2 y D2 tienen que quedar entre 10 y 12, porque solo cuentan ascensores con 10, 11 o 12.

**Dejalos fijos.** Los números cambian cada vez que tocás la hoja. Seleccioná `A6:E205`, copiá y, sin mover la selección, andá a **Editar ▸ Pegado especial ▸ Pegado especial**. Desmarcá «Pegar todo» y «Fórmulas», dejá marcado «Números» y aceptá. En otras hojas suele llamarse «pegar solo valores».

**Si algo falla.** Si dice que no conoce el nombre de una función, usá el nombre en inglés. Si después de 15 minutos no sale, seguí con la tanda de abajo.

**Si no podés usar una hoja**, trabajá con estas seis tandas, sorteadas por un programa:

| Tanda | Desparejo: B1, B2 y B3 | Parejo: D1, D2 y D3 |
|---|---|---|
| 1 | 28 · 10,79 · 8,75 | 33 · 10,48 · 6,82 |
| 2 | 34 · 10,50 · 8,88 | 31 · 10,48 · 7,23 |
| 3 | 34 · 10,94 · 9,18 | 37 · 10,78 · 7,76 |
| 4 | 31 · 11,13 · 8,84 | 34 · 10,71 · 7,24 |
| 5 | 35 · 10,74 · 8,14 | 34 · 10,53 · 6,44 |
| 6 | 35 · 10,71 · 9,09 | 29 · 10,59 · 7,03 |

Contestá: ¿en cuál bajan más y por qué? Si un edificio real se porta como el desparejo, ¿sirve de algo saber cuáles fueron los peores del mes 1?

**Para retomar:** guardá los seis números de B1 a B3 y de D1 a D3, tus cinco pares de F9 y tus respuestas. Si usaste las tandas del programa, guardá la primera como los seis números y las otras cinco como los pares.

## 5. Tres titulares (30 min)

**Titular A. «Llamar para reclamar demora la encomienda».** Un correo promete entregar en 5 días. De 300 encomiendas, las 60 con reclamo telefónico tardaron 9 días en promedio; las otras 240, 4 días. De los 60 reclamos, 54 se hicieron después del quinto día.

**Titular B. «El cartel nuevo volvió puntuales a los recorridos».** En marzo se midió qué parte de los colectivos de cada recorrido salió a horario. A los 12 recorridos menos puntuales, de 60, les pusieron un cartel luminoso en la terminal.

| | Marzo | Abril |
|---|---|---|
| Los 12 menos puntuales de marzo, con cartel | 61 % | 72 % |
| Los 12 más puntuales de marzo, sin cartel | 94 % | 85 % |
| Los 60 | 78 % | 78 % |

**Titular C. «Poné una cafetería y se prestan más libros».** Se compararon 20 bibliotecas. Los edificios no cambiaron de tamaño en los últimos años y todas las cafeterías abrieron después. La tabla muestra préstamos por mes, en promedio, y cuántas bibliotecas hay de cada tipo.

| | Con cafetería | Sin cafetería |
|---|---|---|
| Grandes | 900 (8 bibliotecas) | 910 (2 bibliotecas) |
| Chicas | 310 (2 bibliotecas) | 300 (8 bibliotecas) |
| Todas | 782 | 422 |

Para cada titular escribí:

1. La explicación **más apoyada por estos datos** y qué número la apoya.
2. Otra explicación que siga en pie.
3. Qué dato o qué sorteo ayudaría a distinguirlas. Si es un sorteo, decí entre quiénes.
4. El titular corregido, en una frase que los datos sostengan.

## 6. El envío de los frascos (10 min)

Una fábrica de dulces sorteó 2000 envíos de un frasco entre dos cajas y anotó cuántos frascos llegaron rotos.

| | Caja 1 | Caja 2 |
|---|---|---|
| Caja abollada al llegar | 140 rotos de 200 | 360 rotos de 600 |
| Caja sana al llegar | 40 rotos de 800 | 10 rotos de 400 |

¿Qué caja recomendás? Mostrá las cuentas que usaste y explicá por qué esas y no otras.

## 7. Contrastar (5 min)

En el sitio, pegá tus tablas de las partes 1, 3 y 4 y lo que escribiste en las partes 5 y 6. Marcá de cuál estás menos seguro o segura. Después abrí la resolución y compará.

> **Fuente:** los textos de Wikipedia tienen licencia [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es) y el de Irizarry, CC BY-NC-SA 4.0; los dos se enlazan sin copiar. En la ayuda de LibreOffice están [`ALEATORIO.ENTRE`, F9 y el pegado especial](https://help.libreoffice.org/latest/es/text/scalc/01/04060106.html), [`CONTAR.SI`](https://help.libreoffice.org/latest/es/text/scalc/01/04060181.html) y [`PROMEDIO.SI`](https://help.libreoffice.org/latest/es/text/scalc/01/func_averageif.html). Los casos, los datos y las tandas son propios.
