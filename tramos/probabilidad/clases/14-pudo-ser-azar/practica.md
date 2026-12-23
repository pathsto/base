# Dos carteles, veinticuatro tarjetas (145 min)

**Ayuda permitida: sin ayuda para calcular y escribir las conclusiones.** Podés usar calculadora. Para manejar la hoja de cálculo podés consultar su ayuda, y para leer inglés, un diccionario o un traductor. Todos los casos son **ficticios**. Podés cortar entre una parte y otra.

**Qué necesitás:** papel, 24 papelitos iguales y, para la parte 3, una hoja de cálculo gratuita, como LibreOffice Calc. No hace falta haber usado una. Si no tenés papelitos o computadora, en cada parte hay una salida.

## 1. El caso y tu predicción (10 min)

Una biblioteca de barrio quiere que más gente se anote en un taller de lectura. Tiene dos carteles. Prepara una bolsa con 12 papeles que dicen A y 12 que dicen B. A cada una de 24 personas que entran le muestra el cartel del papel que sale, y no devuelve el papel.

| | Se anotó | No se anotó | Total |
|---|---|---|---|
| Cartel A | 9 | 3 | 12 |
| Cartel B | 4 | 8 | 12 |

1. Calculá la diferencia: cuántas se anotaron con A menos cuántas con B. Escribila también en porcentajes.
2. Suponé que el cartel no cambia nada. Si repetís el sorteo 20 veces, ¿en cuántas esperás una diferencia de ese tamaño o más grande, a favor de cualquiera? Anotá un número.
3. ¿Puede salir una diferencia de 0? Contestá sin mezclar.

**Para retomar:** guardá las tres respuestas.

## 2. Veinte mezclas a mano (35 min)

Escribí «sí» en 13 papelitos y «no» en 11. Son las respuestas que hubo.

1. Doblalos, ponelos en una bolsa y mezclá bien. Sacá 12 sin mirar: son el grupo A. Los que quedan son el B.
2. Contá los «sí» de A. Los de B son 13 menos ese número.
3. Anotá la diferencia, A menos B, con su signo.
4. Devolvé todos los papelitos, mezclá y repetí hasta tener 20.

| Mezcla | «Sí» en A | «Sí» en B | Diferencia |
|---|---|---|---|
| 1 | | | |
| … | | | |

5. Contá cuántas dieron 5 o más, o −5 o menos. Escribí ese número «de 20» y en porcentaje.
6. Comparalo con tu predicción.

Una tanda sin ninguna vale, y una con cinco o seis también. No la repitas porque te parezca rara. Si una diferencia te dio par, volvé a contar: los «sí» no suman 13.

**Si no podés sortear**, usá esta tanda. La sorteó un programa y es la primera que salió. Son los «sí» del grupo A en cada mezcla; las diferencias las calculás vos:

```
6  7  6  6  7  6  8  8  6  8
8  7  6  6  9  9  5  9  7  8
```

**Para retomar:** guardá la tabla y el conteo.

## 3. Mil mezclas en la hoja (45 min)

La hoja hace lo mismo que la bolsa. Le da un número al azar a cada tarjeta, y las 12 que sacan los números más chicos van al grupo A.

**Antes de empezar.** Una celda se nombra con su columna y su fila: C6 es la columna C, fila 6. `C6:O6` son todas las celdas de C6 a O6. Una fórmula empieza con `=`. Acá los datos de una función se separan con punto y coma, como en las hojas configuradas con coma decimal. Si la tuya usa punto decimal y te marca un error, probá con coma: `K.ESIMO.MENOR(C6:Z6,12)`.

Cada fila, de la 6 a la 1005, va a ser una mezcla. Las columnas C a O son las 13 tarjetas con «sí», y las P a Z, las 11 con «no».

1. En la fila 5 escribí los títulos: `Sí en A` en A5, `Diferencia` en B5, `sí` en C5 y `no` en P5.
2. Escribí estas tres fórmulas:

| Celda | En español | Con los nombres en inglés | Qué hace |
|---|---|---|---|
| C6 | `=ALEATORIO()` | `=RAND()` | Un número al azar entre 0 y 1 |
| A6 | `=SUMA.PRODUCTO((C6:O6<=K.ESIMO.MENOR(C6:Z6;12))*1)` | `=SUMPRODUCT((C6:O6<=SMALL(C6:Z6;12))*1)` | Busca el número que queda en el puesto 12, de menor a mayor, y cuenta cuántas tarjetas con «sí» no lo pasan |
| B6 | `=A6-(13-A6)` | igual | «Sí» en A menos «sí» en B |

Es normal que A6 y B6 marquen un error hasta el paso que sigue: todavía falta sortear 23 tarjetas.

3. Completá la fila 6. Copiá C6. En el **cuadro de nombre**, a la izquierda de la barra donde se escriben las fórmulas, poné `C6:Z6` y apretá Intro: quedan seleccionadas las 24 tarjetas. Pegá. Si la hoja avisa que ahí ya hay datos, aceptá reemplazarlos.
4. Controlá esa fila antes de copiarla mil veces. Escribí en B3 esta fórmula:

| Celda | En español | Con los nombres en inglés | Qué hace |
|---|---|---|---|
| B3 | `=SUMA.PRODUCTO((C6:Z6<=K.ESIMO.MENOR(C6:Z6;12))*1)` | `=SUMPRODUCT((C6:Z6<=SMALL(C6:Z6;12))*1)` | Control: cuántas tarjetas fueron a A en la primera mezcla |

B3 tiene que dar 12. Mirá también que A6 dé un número entero entre 1 y 12 y que B6 dé impar. Después apretá F9 varias veces. Cada vez se sortea de nuevo: A6 tiene que ir cambiando y B3, seguir en 12. Si F9 no hace nada, escribí cualquier cosa en una celda vacía. Si algo no cierra, corregilo ahora.

5. Copiá C6, seleccioná `C6:Z1005` de la misma forma y pegá.
6. Copiá A6 y B6 juntas, seleccioná `A6:B1005` y pegá.
7. Antes de contar, anotá dos predicciones. ¿Cuántas de las 1000 mezclas esperás que den 5 o más, o −5 o menos? Si repetís las 1000, ¿el porcentaje va a cambiar más o va a cambiar menos que al repetir tandas de 20?
8. Escribí arriba las cuentas:

| Celda | En español | Con los nombres en inglés | Qué hace |
|---|---|---|---|
| B1 | `=CONTAR.SI(B6:B1005;">=5")+CONTAR.SI(B6:B1005;"<=-5")` | `=COUNTIF(B6:B1005;">=5")+COUNTIF(B6:B1005;"<=-5")` | Cuántas mezclas cuentan, de los dos lados |
| B2 | `=B1/1000` | igual | El valor p aproximado |
| B4 | `=PROMEDIO(B6:B1005)` | `=AVERAGE(B6:B1005)` | Control: el promedio de las diferencias |

**Otro control.** B4 tiene que quedar cerca de 0. Si se aleja más de 0,3 para cualquier lado, revisá las columnas de las fórmulas de la fila 6, corregilas y repetí los pasos 5 y 6.

**Los números cambian solos.** La hoja vuelve a sortear cada vez que cambiás algo. Aprovechalo: apretá F9 cinco veces y anotá cada vez cuánto da B1. Compará los cinco con tus predicciones.

**Dejalos fijos.** Seleccioná `C6:Z1005`, copiá y, sin mover la selección, andá a **Editar ▸ Pegado especial ▸ Pegado especial**. Desmarcá «Pegar todo» y «Fórmulas», dejá marcado «Números» y aceptá. En otras hojas suele llamarse «pegar solo valores». Ahora B1 ya no cambia: ese es el resultado que vas a informar, sea cual sea.

**Si algo falla.** Si dice que no conoce el nombre de una función, usá el nombre en inglés; en Excel en español, `SUMA.PRODUCTO` se escribe `SUMAPRODUCTO`. Si tu hoja termina antes de la fila 1005, agregá filas al final. Si después de 20 minutos no sale, seguí con la tanda de abajo.

**Si no podés usar una hoja**, anotá las predicciones del paso 7 y contá con esta tanda de 1000 mezclas, sorteada por un programa:

| Diferencia | −7 | −5 | −3 | −1 | 1 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Mezclas | 8 | 34 | 157 | 296 | 291 | 167 | 41 | 5 | 1 |

En lugar de las cinco repeticiones con F9, usá otras cinco tandas del mismo programa: 102, 102, 95, 95 y 96.

**Para retomar:** guardá tus predicciones, B1, B2 y los cinco conteos.

## 4. El mismo método en un libro (15 min)

Elegí **uno** de estos textos. El código y las fórmulas se pueden saltear, salvo una: en Poldrack, mirá el signo de `p(t > 8.01…)` para saber qué lados cuenta. Los dos libros llaman *hipótesis nula* (*null hypothesis*) a lo que acá es «el cartel no cambia nada». La *t* de Poldrack es otra forma de medir la diferencia.

- En español, el [§9.3.5.4 del libro de Poldrack](https://statsthinking21.github.io/statsthinking21-core-spanish-site/hypothesis-testing.html), hasta antes de §9.3.5.4.1.
- En inglés, los [§§11.2.2 y 11.2.3 de Introduction to Modern Statistics](https://openintro-ims.netlify.app/foundations-randomization).

Contestá: ¿qué se mezcla? ¿Cuántas veces? ¿Cuenta las diferencias hacia un lado o hacia los dos? ¿En qué se parece y en qué se distingue de lo que hiciste?

Si la página no abre, pasá a la parte 5: no la necesitás para seguir.

## 5. Escribir qué significa (15 min)

Para la biblioteca, escribí:

1. Una frase con la diferencia, tu valor p de 1000 mezclas y cuántas personas hubo.
2. Una frase que diga **qué significa** ese valor p. Tiene que aparecer la condición, «si el cartel no cambia nada».
3. Dos frases que alguien podría sacar de ese número y que **no** se siguen.
4. Qué harías con los carteles. Decí qué costo tendría equivocarte.

## 6. Dos informes nuevos (20 min)

En los dos, un programa contó todos los repartos, a favor de cualquiera de los dos carteles.

- **La heladería.** Usó un cartel el sábado y otro el lunes. Anotó a las primeras 30 personas de cada día. El sábado, 21 pidieron el sabor nuevo; el lunes, 12. Valor p: 4 de cada 100. Su informe dice: «El cartel del sábado vende más. Mandamos a imprimir 50».
- **El club de ajedrez.** Sorteó dos invitaciones entre 28 personas, 14 y 14. Con la primera fueron 9; con la segunda, 6. Valor p: 45 de cada 100. Su informe dice: «Las dos invitaciones funcionan igual. No hace falta probar más».

Para cada informe, escribí qué se puede afirmar, qué no, y qué harías ahora.

## 7. Contrastar (5 min)

En el sitio, pegá tus dos conteos, las cinco repeticiones, lo que escribiste en la parte 5 y tus respuestas de la 6. Marcá de cuál estás menos seguro o segura. Después abrí la resolución y compará.

> **Fuente:** el método de mezclar tarjetas en dos pilas está adaptado de [Introduction to Modern Statistics, §11.2](https://openintro-ims.netlify.app/foundations-randomization), de Mine Çetinkaya-Rundel y Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: otro caso, 24 tarjetas, cuenta hacia los dos lados y hoja de cálculo propia. El libro de Poldrack (CC BY-NC 2.0) solo se enlaza. En la ayuda de LibreOffice están [`ALEATORIO`, F9 y el pegado especial](https://help.libreoffice.org/latest/es/text/scalc/01/04060106.html), [`SUMA.PRODUCTO`](https://help.libreoffice.org/latest/es/text/scalc/01/04060107.html), [`CONTAR.SI`](https://help.libreoffice.org/latest/es/text/scalc/01/04060181.html), [`K.ESIMO.MENOR`](https://help.libreoffice.org/latest/es/text/scalc/01/04060183.html) y [`PROMEDIO`](https://help.libreoffice.org/latest/es/text/scalc/01/04060184.html). Los casos son propios.
