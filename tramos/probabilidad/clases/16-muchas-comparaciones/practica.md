# Mil tandas sin nada que encontrar (155 min)

**Ayuda permitida: sin ayuda para calcular y escribir los informes.** Podés usar calculadora. Para manejar la hoja de cálculo podés consultar su ayuda, y para leer inglés, un diccionario o un traductor. Todos los casos son **ficticios**. Podés cortar entre una parte y otra. Un buen lugar es después de la parte 3, y otro, después de la 4.

**Qué necesitás:** papel, 6 papelitos iguales y, para la parte 4, una hoja de cálculo gratuita, como LibreOffice Calc. No hace falta haber usado una. Si no tenés papelitos o computadora, en cada parte hay una salida.

## 1. El caso y tu predicción (10 min)

Una librería quiere saber si una tarjeta con una recomendación hace que la gente se quede más tiempo con un libro. Prueba con 20 libros. Para cada uno elige a 6 personas que no participan en ninguna otra prueba y sortea 3 que lo ven con la tarjeta y 3 sin ella.

Antes de medir decidió que solo le interesaba si la tarjeta hacía que se quedaran **más**. Por eso fijó una regla de un solo lado: es un **hallazgo** si las tres personas con tarjeta son las tres que más tiempo se quedaron. Suponé que la tarjeta **no cambia nada** en ningún libro.

Anotá, antes de sortear. Las dos primeras, de memoria, sin volver a la lectura:

1. En una tanda de 20 libros, ¿cuántos hallazgos esperás en promedio?
2. De cada 100 tandas, ¿en cuántas creés que no aparece ninguno?
3. ¿Cuál es la cantidad más alta de hallazgos que te parecería creíble en una sola tanda?
4. En la parte 4 vas a hacer 1000 tandas. ¿Entre qué dos números creés que va a quedar la cantidad de tandas sin ningún hallazgo?

**Para retomar:** guardá las cuatro respuestas.

## 2. Dos tandas a mano (30 min)

Numerá los papelitos del 1 al 6. Son las seis personas de un libro, ordenadas de la que menos se quedó, el 1, a la que más, el 6. Como la tarjeta no cambia nada, ese orden ya estaba y el sorteo solo decide quién la ve.

1. Doblalos, mezclalos y sacá 3 sin mirar: son las personas con tarjeta. Anotá el trío.
2. Si salió 4, 5 y 6, en cualquier orden, marcá «hallazgo».
3. Devolvé los tres, mezclá y seguí con el libro siguiente, hasta 20. Esa es una tanda.
4. Hacé otra tanda de 20 y anotá los hallazgos de cada una por separado.
5. En las mismas tandas, contá también cuántas veces salió el trío 123. Lo vas a usar en la parte 3.

Una tanda sin ninguno vale, y una con tres también. No la repitas porque te parezca rara.

**Si no podés sortear**, usá estas dos tandas. Las sorteó un programa y son las dos primeras que salieron:

```
Tanda 1
345 234 146 236 126 356 236 123 126 346
235 134 345 235 135 136 246 356 146 124

Tanda 2
146 146 145 126 246 135 346 145 123 156
124 156 146 236 125 256 126 345 145 456
```

**Para retomar:** guardá los tríos y los dos conteos.

## 3. La cuenta exacta (20 min)

1. Hay 20 tríos posibles, igual de probables. Escribí la probabilidad de un hallazgo en un libro y la de que no lo haya.
2. Calculá cuántos hallazgos se esperan en 20 libros.
3. Calculá la probabilidad de que no haya **ninguno**. Hay que multiplicar 0,95 por sí mismo 20 veces. Para no escribirlo 20 veces: 0,95 × 0,95 da el de 2; ese por sí mismo, el de 4; así seguís con el de 8 y el de 16. El de 16 por el de 4 es el de 20. Usá al menos cinco decimales.
4. Calculá la probabilidad de que haya **al menos uno**.
5. Calculá la de que haya **exactamente uno**: 20 × 0,05 × (0,95 multiplicado 19 veces). El de 19 es el de 20 dividido por 0,95. ¿Por qué se multiplica por 20?
6. Repetí los puntos 1 a 4 con otra regla: también es un hallazgo si las tres personas con tarjeta son las que *menos* se quedaron. Sumá los 456 y los 123 de cada tanda a mano y comparalos con lo que esperás.
7. Escribí qué supone cada resultado. ¿Cuál seguiría valiendo si las mismas 6 personas, con un solo sorteo, vieran los 20 libros?

**Para retomar:** guardá los resultados de las dos reglas.

## 4. Mil tandas en la hoja (40 min)

Sortear un trío es elegir uno de 20 casos iguales. La hoja elige un número del 1 al 20, y el 1 hace de trío 456.

**Antes de empezar.** Una celda se nombra con su columna y su fila: A4 es la columna A, fila 4. `A4:T4` son todas las celdas de A4 a T4. Una fórmula empieza con `=`. Acá los datos de una función se separan con punto y coma, como en las hojas configuradas con coma decimal. Si la tuya usa punto decimal y te marca un error, probá con coma: `ALEATORIO.ENTRE(1,20)`. Si dice que no conoce el nombre de una función, usá el nombre en inglés.

Cada fila, de la 4 a la 1003, va a ser una tanda. Cada columna, de la A a la T, es un libro.

1. En A1 escribí `Tríos que cuentan` y en B1, `1`. En U3 escribí `Hallazgos` y en W3, `Fijados`.
2. Escribí estas dos fórmulas:

| Celda | En español | Con los nombres en inglés | Qué hace |
|---|---|---|---|
| A4 | `=SI(ALEATORIO.ENTRE(1;20)<=$B$1;1;0)` | `=IF(RANDBETWEEN(1;20)<=$B$1;1;0)` | Sortea un número entero del 1 al 20 y pone 1 si es un hallazgo. Los signos `$` hacen que siga mirando B1 al copiarla |
| U4 | `=SUMA(A4:T4)` | `=SUM(A4:T4)` | Cuántos hallazgos hubo en la tanda |

3. Copiá A4. En el **cuadro de nombre**, a la izquierda de la barra donde se escriben las fórmulas, poné `A4:T1003` y apretá Intro: queda seleccionado todo el bloque. Pegá. Si la hoja avisa que ahí ya hay datos, aceptá reemplazarlos. Si tu hoja termina antes de la fila 1003, agregá filas al final.
4. Copiá U4, seleccioná `U4:U1003` de la misma forma y pegá.

**Controles.** Hacelos antes de confiar en la hoja. Con `20` en B1, toda la columna U tiene que dar 20. Con `0`, toda tiene que dar 0. **Volvé a poner `1`** antes de seguir.

**Dejalos fijos.** Los números vuelven a sortearse cada vez que cambiás algo. Copiá `U4:U1003`, parate en W4 y andá a **Editar ▸ Pegado especial ▸ Pegado especial**. Desmarcá «Pegar todo» y «Fórmulas», dejá marcado «Números» y aceptá. En otras hojas suele llamarse «pegar solo valores». La columna W ya no cambia: esas son tus 1000 tandas.

5. En Y4 a Y7 escribí 0, 1, 2 y 3, y en Y8, `4 o más`. Después, las cuentas:

| Celda | En español | Con los nombres en inglés | Qué hace |
|---|---|---|---|
| Z4 | `=CONTAR.SI($W$4:$W$1003;Y4)` | `=COUNTIF($W$4:$W$1003;Y4)` | Tandas sin ningún hallazgo. Copiala en Z5, Z6 y Z7 |
| Z8 | `=CONTAR.SI($W$4:$W$1003;">=4")` | `=COUNTIF($W$4:$W$1003;">=4")` | Tandas con 4 o más |
| Z9 | `=SUMA(Z4:Z8)` | `=SUM(Z4:Z8)` | Control: tiene que dar 1000 |
| Z10 | `=PROMEDIO(W4:W1003)` | `=AVERAGE(W4:W1003)` | Hallazgos por tanda, en promedio. Si da 20 o 0, fijaste la columna sin volver a poner 1 en B1: poné 1 y repetí la copia a W4 |
| Z12 | `=CONTAR.SI($U$4:$U$1003;0)` | `=COUNTIF($U$4:$U$1003;0)` | Tandas en cero de la columna que sigue viva |

6. Apretá F9 cinco veces y anotá cada vez Z12. Si F9 no hace nada, escribí cualquier cosa en una celda vacía.
7. **Antes de tocar nada**, anotá cuánto esperás que dé Z12 con la segunda regla. Después poné `2` en B1 y comparalo.
8. Compará Z4 a Z10 con tu cuenta exacta, con tus dos tandas a mano y con lo que predijiste en la parte 1.

**Si no podés usar una hoja**, o si después de 20 minutos no sale, usá estas 1000 tandas de cada regla. Las sorteó un programa y son las primeras que salieron:

| Hallazgos en la tanda | 0 | 1 | 2 | 3 | 4 o más | Promedio |
|---|---|---|---|---|---|---|
| Un trío cuenta | 359 | 361 | 193 | 60 | 27 | 1,043 |
| Dos tríos cuentan | 116 | 247 | 311 | 189 | 137 | 2,051 |

En lugar de las cinco repeticiones, usá otras cinco del mismo programa con la primera regla: 344, 378, 352, 386 y 344 tandas en cero.

**Para retomar:** guardá Z4 a Z10, las cinco repeticiones y lo que dio la segunda regla.

## 5. La misma cuenta en un libro (15 min)

Elegí **uno** de estos textos. El código y las fórmulas se pueden saltear.

- En español, el [§9.4 del libro de Poldrack](https://statsthinking21.github.io/statsthinking21-core-spanish-site/hypothesis-testing.html). Mirá la figura 9.8: debajo de cada gráfico dice cuántas pruebas hubo en cada tanda, y el de la izquierda muestra cuántas parecieron un hallazgo. Después leé los dos párrafos que siguen, que dan una cantidad de hallazgos falsos y un umbral corregido. **La figura y esos dos números no salen de la misma cantidad de pruebas.** ¿De cuántas sale cada uno? Mostralo con cuentas. En el libro, la coma separa miles y el punto, decimales.
- En inglés, la parte «If at first you don't succeed, try, try again» de [Statistics Done Wrong](https://www.statisticsdonewrong.com/p-value.html). Da el porcentaje de encontrar algo falso con 20 y con 45 comparaciones. Rehacé las dos cuentas y decí qué supone que el texto no aclara.

Si la página no abre, pasá a la parte 6: no la necesitás para seguir.

## 6. Reescribir un informe (25 min)

Un servicio de bicicletas públicas probó una flecha que se proyecta en el piso para que la gente devuelva la bici en el lugar correcto. En cada una de 16 estaciones sorteó, persona por persona, a quién se la mostraba: 100 la vieron y 100 no. La regla se fijó antes: un valor p de 5 de cada 100 o menos. Tomá 5 de cada 100 como la chance de un hallazgo falso en cada estación; con estos grupos la cifra real es algo menor.

El informe dice:

> **La flecha funciona en la estación Puerto.** Con flecha devolvieron bien 61 de 100 personas y sin flecha, 45. Si la flecha no cambiara nada, una diferencia así saldría en 3 de cada 100 sorteos. Proponemos instalarla en las 16 estaciones.

En el cuaderno de la prueba están los 16 valores p, de cada 100. Puerto es el sexto:

```
44  71   9  83  26   3  58  12
95  37  66  19  50  78  31  62
```

1. Calculá cuántos hallazgos falsos se esperan y en cuántas tandas de cada 100 aparece al menos uno, si la flecha no cambia nada.
2. Aplicá la corrección de Bonferroni. ¿Puerto la pasa?
3. Reescribí el informe en 120 palabras o menos. Tiene que decir cuántas comparaciones hubo, la regla y cuándo se fijó, qué dieron las demás, qué daría el azar y qué proponés.
4. Anotá qué se podría perder si el servicio usa la corrección y descarta la flecha.

**Para retomar:** guardá el informe y las dos cuentas.

## 7. Dos casos nuevos (10 min)

- **El supermercado.** «Probamos 25 cambios en las góndolas, cada uno con un sorteo aparte. Uno dio un valor p de 0,1 de cada 100 y los otros 24, entre 6 y 97. Con tantas pruebas, ese uno tiene que ser casualidad: lo descartamos».
- **El programa de radio.** «Sorteamos dos cortinas musicales entre 200 oyentes y anotamos 15 cosas de cada uno: si llamó, si siguió hasta el final y otras. La tabla mostró una diferencia grande en los mensajes de la noche. Hicimos una única cuenta, dio 4 de cada 100 y, como fue una sola comparación, no hay nada que corregir».

Para cada uno, escribí si la conclusión se sostiene, con qué número, y qué harías ahora.

**Para retomar:** guardá las dos respuestas.

## 8. Contrastar (5 min)

En el sitio, pegá tus conteos, tus cuentas de la parte 3, el informe reescrito y tus respuestas de la parte 7. Marcá de cuál estás menos seguro o segura. Después abrí la resolución y compará.

> **Fuente:** la idea de repetir muchas pruebas sin ningún efecto y contar los hallazgos está en [Statistical Thinking for the 21st Century, §9.4](https://statsthinking21.github.io/statsthinking21-core-spanish-site/hypothesis-testing.html), de Russell A. Poldrack, CC BY-NC 2.0, solo enlace. En la ayuda de LibreOffice están [`ALEATORIO.ENTRE`, F9, el pegado especial y `SUMA`](https://help.libreoffice.org/latest/es/text/scalc/01/04060106.html), [`SI`](https://help.libreoffice.org/latest/es/text/scalc/01/04060105.html), [`CONTAR.SI`](https://help.libreoffice.org/latest/es/text/scalc/01/04060181.html) y [`PROMEDIO`](https://help.libreoffice.org/latest/es/text/scalc/01/04060184.html). Los casos, los tríos y las tandas son propios.
