# De mil diferencias a una decisión (89 min)

Sin las partes optativas, la práctica suma 89 minutos, en las partes 1, 2, 3, 6 y 7. Las partes 4 y 5 y una sección al final de la parte 3 son **optativas** y agregan 71. Lo demás de la clase se hace entero sin ellas.

**Ayuda permitida: sin ayuda para calcular, decidir y escribir.** Podés usar calculadora y consultar la documentación de tu hoja de cálculo. Si leés una fuente en inglés, vale un diccionario o un traductor. Todos los casos son **ficticios**. Podés cortar entre una parte y otra. Si la hacés en dos sesiones, un buen corte es el final de la parte 3.

**Qué necesitás:** papel y dos bolsas. La hoja de cálculo se usa solo en la sección optativa de la parte 3 y en la parte 4, que tiene además una salida en papel.

## 1. Antes de los datos (14 min)

Una empresa de alarmas atiende miles de casas. Muchas falsas alarmas son de personas que no saben apagarla a tiempo. Tiene dos maneras de enseñarlo: la explicación de siempre y una nueva, más larga. Quiere sortear cuál recibe cada casa y contar en cuántas hubo **alguna** falsa alarma durante el primer mes.

- La explicación nueva cuesta 1500 pesos más por casa.
- Cada casa con falsas alarmas le cuesta a la empresa 10.000 pesos ese mes.

**No mires la parte 2 todavía.**

1. ¿Cuántas casas con falsas alarmas tiene que evitar, de cada 100, para pagar el costo de la nueva? Escribí la cuenta: esa es la diferencia que importa.
2. Anotá una razón que no sea la plata y que podría subir o bajar ese número.
3. Escribí qué harías si el intervalo quedara entero por debajo de ese número y qué harías si lo tuviera adentro.

**Para retomar:** guardá el número, su criterio y las dos decisiones.

## 2. Dos bolsas (25 min)

La empresa tiró una moneda por cada una de 45 casas. Salieron 25 para la explicación de siempre y 20 para la nueva:

| | Con alguna falsa alarma | Total |
|---|---|---|
| Explicación de siempre | 16 | 25 |
| Explicación nueva | 6 | 20 |

1. Calculá la diferencia en puntos, **siempre menos nueva**. Un número positivo favorece a la nueva. ¿Por qué no sirve restar 16 − 6?
2. **Antes de sacar papelitos**, anotá entre qué diferencias creés que va a quedar el intervalo del 95 %.
3. Numerá papelitos del 1 al 25 para la primera bolsa. Del 1 al 16 son casas con falsa alarma. Para la segunda, del 1 al 20; las casas con falsa alarma son del 1 al 6.
4. Sacá uno de la primera bolsa, anotá el número, **devolvelo** y mezclá. Hacelo 25 veces y contá cuántos van del 1 al 16. Después hacelo 20 veces con la segunda y contá cuántos van del 1 al 6.
5. Pasá los dos conteos a porcentaje y restá. Esa es **una** diferencia remuestreada. Completá tres con las dos primeras de abajo.

No repitas una remuestra porque te parezca rara. Si no podés sortear, usá estas tres, sorteadas por un programa:

```
A siempre:  5  2 10 22  2 25 15 22  6  1  8 15 21 17  8 22  6  7  1 21  7 18  5 25 22
A nueva:    1  3 16 15 15 10 20  5  2 16 16 20  3 20  4 14  6 16  5 13

B siempre: 13  9  2 16 15  8  9 13 14 13 23  4  1 18 23 22 25 23 18  4 25 23 14  2 22
B nueva:   19 11 11  1  4 20  1 19 20 19 11 16 10  8 19  6 19 20  7 13

C siempre: 18  3 13 15 17  2  5 11 25 17 18  9 11 21 21  4  7  1  9 20 23 12 13 14 22
C nueva:   16  3  1  7  1 18  8 14 17 10  4 12  1  3  2 10 11 20 15 17
```

**Para retomar:** guardá las tres diferencias y tu predicción.

## 3. Mil diferencias (20 min)

Un programa hizo 1000 diferencias como las tuyas y las ordenó. Sacá las 25 más bajas y las 25 más altas: lo que queda va de un extremo al otro del intervalo del 95 %.

| Diferencia en puntos | 2 o menos | 3 | 4 | de 5 a 60 | 61 | 62 o más |
|---|---|---|---|---|---|---|
| Remuestras | 20 | 4 | 3 | 946 | 6 | 21 |

Con tu intervalo, contestá para la empresa:

1. ¿Contiene el 0? ¿Contiene la diferencia que habías fijado en la parte 1?
2. ¿Qué le recomendás? Decí cuánto podría perder si te equivocás.
3. Alguien propone este aviso: «La explicación nueva evita 34 casas con falsas alarmas de cada 100». Corregilo.

**Para retomar:** guardá el intervalo y las tres respuestas.

### Optativa: armar la hoja (25 min)

**Esta parte es optativa.** Si la salteás, no sorteás tus propias mil diferencias. La tabla de arriba da el mismo intervalo: pasá a la parte 6, o a la 4 si querés hacerla.

Usamos LibreOffice Calc, que es gratuita. Las celdas se nombran con la letra de la columna y el número de la fila: B1 está en la columna B, fila 1. Toda fórmula empieza con `=`. Las fórmulas en español llevan punto y coma entre los datos y coma decimal: `0,025`. Las que tienen los nombres en inglés llevan coma entre los datos y punto decimal: `0.025`. Según tu configuración, puede hacer falta la otra combinación.

| Celda | Qué escribir | En inglés |
|---|---|---|
| A1 y B1 | `alarmas, siempre` y `16` | |
| A2 y B2 | `casas, siempre` y `25` | |
| A3 y B3 | `alarmas, nueva` y `6` | |
| A4 y B4 | `casas, nueva` y `20` | |
| D5 | `=SI(ALEATORIO.ENTRE(1;$B$2)<=$B$1;1;0)` | `=IF(RANDBETWEEN(1,$B$2)<=$B$1,1,0)` |
| AC5 | `=SI(ALEATORIO.ENTRE(1;$B$4)<=$B$3;1;0)` | `=IF(RANDBETWEEN(1,$B$4)<=$B$3,1,0)` |
| A5 | `=100*SUMA(D5:AB5)/$B$2-100*SUMA(AC5:AV5)/$B$4` | `=100*SUM(D5:AB5)/$B$2-100*SUM(AC5:AV5)/$B$4` |

D5 saca un papelito de la primera bolsa y escribe 1 si esa casa tuvo una falsa alarma. AC5 hace lo mismo con la segunda. A5 pasa los dos conteos a porcentaje y los resta. Los signos `$` hacen que cada fórmula siga mirando las mismas celdas cuando la copies.

1. Copiá D5. En el **cuadro de nombre**, a la izquierda de la barra de fórmulas, escribí `D5:AB1004`, apretá Enter y pegá. Si avisa que ahí ya hay datos, aceptá: es la celda que copiaste. Son 25 columnas, una por casa de la primera bolsa.
2. Copiá AC5 y pegala en `AC5:AV1004`. Son 20 columnas, las de la segunda.
3. Copiá A5 y pegala en `A5:A1004`. La columna A tiene las 1000 diferencias.
4. **Dejalas fijas.** Los números al azar se sortean de nuevo cada vez que la hoja recalcula. Copiá `A5:A1004`, parate en B5 y elegí Editar ▸ Pegado especial ▸ Pegado especial. Dejá marcado «Números» y desmarcá «Pegar todo» y «Fórmulas». Ahora B no cambia. Es normal que A siga cambiando y ya no coincida con B.
5. Escribí las tres cuentas:

| Celda | Qué escribir | En inglés |
|---|---|---|
| D1 | `=PERCENTIL(B5:B1004;0,025)` | `=PERCENTILE(B5:B1004,0.025)` |
| D2 | `=PERCENTIL(B5:B1004;0,975)` | `=PERCENTILE(B5:B1004,0.975)` |
| D3 | `=PROMEDIO(B5:B1004)` | `=AVERAGE(B5:B1004)` |

6. D3 sirve de control: tiene que dar cerca de 34, entre 32 y 36. Si da cerca de 0 o de −34, revisá qué columnas suma A5 y en qué orden resta.
7. D1 y D2 son los extremos del intervalo. Redondealos al punto.

**Si algo falla.** Si la hoja no reconoce una función, probá con el nombre de la otra columna. Si marca error en la fórmula, cambiá los separadores. En Excel en español los nombres son los mismos, y para dejar fijos los números se usa Pegado especial ▸ Valores. Si después de 25 minutos no sale, dejala: ya tenés el intervalo de la tabla.

**Para retomar:** guardá la hoja y su intervalo. Comparalo con el de la tabla: puede cambiar unos puntos.

## 4. Optativa: dos promedios (31 min)

**Esta parte es optativa.** Si la salteás, no ves el mismo método con promedios en lugar de porcentajes. La decisión se toma igual, y la vas a practicar en la parte 6: pasá a esa parte.

**Antes de ver los datos.** Vas a comparar dos recorridos de una cadetería, el de siempre y uno nuevo. Escribí cuántos minutos de ahorro por envío te harían cambiar de recorrido y por qué. No hay un número correcto.

La cadetería sorteó 30 envíos entre los dos recorridos. Midió los minutos hasta la entrega:

```
siempre: 22 23 24 25 26 27 28 29 30 32 33 35 37 38 41     promedio 30
nuevo:   25 25 26 26 27 28 28 29 29 29 30 31 32 34 36     promedio 29
```

1. Volvé a los minutos que escribiste recién. Si ahora los cambiarías, anotá el número nuevo aparte y decí que lo elegiste después de ver los datos.
2. Abrí una hoja nueva. Escribí `siempre` en A1 y `nuevo` en B1. Poné los 15 tiempos de siempre en A2 a A16 y los 15 del nuevo en B2 a B16.
3. Escribí estas fórmulas:

| Celda | Qué escribir | En inglés |
|---|---|---|
| D2 | `=K.ESIMO.MENOR($A$2:$A$16;ALEATORIO.ENTRE(1;15))` | `=SMALL($A$2:$A$16,RANDBETWEEN(1,15))` |
| S2 | `=K.ESIMO.MENOR($B$2:$B$16;ALEATORIO.ENTRE(1;15))` | `=SMALL($B$2:$B$16,RANDBETWEEN(1,15))` |
| C2 | `=PROMEDIO(D2:R2)-PROMEDIO(S2:AG2)` | `=AVERAGE(D2:R2)-AVERAGE(S2:AG2)` |

D2 elige un puesto al azar, del 1 al 15, y trae el tiempo que está en ese puesto de menor a mayor: es sacar un papelito y devolverlo. Acá cada papelito tiene un número en lugar de una marca. En la lista de siempre, si sale el 3, trae 24. En la del nuevo, los puestos 8, 9 y 10 traen 29: son tres papelitos distintos con el mismo número.

4. Pegá D2 en `D2:R1001`, S2 en `S2:AG1001` y C2 en `C2:C1001`.
5. Dejá fija la columna C: copiá `C2:C1001` y hacé el pegado especial de números ahí mismo.
6. En A19 poné `=PERCENTIL(C2:C1001;0,025)`; en A20, `=PERCENTIL(C2:C1001;0,975)`; en A21, `=PROMEDIO(C2:C1001)`, que tiene que dar cerca de 1.
7. Escribí el intervalo con un decimal. ¿Qué dice un número negativo? ¿Dónde quedan el 0 y los minutos que escribiste? ¿Qué hacés?

**Si algo falla.** Si al pegar avisa que ahí ya hay datos, aceptá. A21 tiene que dar entre 0,8 y 1,2. Si da cerca de −1, restaste al revés; si da cerca de 0, D2 y S2 miran la misma lista. Si después de 15 minutos no sale, seguí con las listas de abajo.

**Sin hoja de cálculo.** De otras 1000 diferencias, estas son las 30 más bajas y las 30 más altas, ordenadas desde cada punta:

```
más bajas: -4,73 -4,13 -4,07 -3,87 -3,87 -3,33 -3,27 -3,20 -3,20 -3,13
           -3,13 -3,13 -3,00 -3,00 -2,87 -2,87 -2,80 -2,73 -2,67 -2,67
           -2,60 -2,60 -2,60 -2,53 -2,53 -2,47 -2,47 -2,47 -2,40 -2,33
más altas:  6,73  6,20  6,07  6,07  6,00  5,93  5,87  5,73  5,53  5,33
            5,27  5,13  4,87  4,87  4,80  4,80  4,80  4,67  4,67  4,60
            4,53  4,53  4,53  4,47  4,47  4,40  4,33  4,33  4,27  4,27
```

**Para retomar:** guardá tu número, el intervalo y la decisión.

## 5. Optativa: qué hace falta para encontrar una diferencia (15 min)

**Esta parte es optativa.** Si la salteás, no leés en otra fuente sobre el poder estadístico. La tercera lectura ya da la idea: pasá a la parte 6.

Elegí **uno** de estos textos. El código y las fórmulas se pueden saltear.

- En español, el [capítulo 10 del libro de Poldrack](https://statsthinking21.github.io/statsthinking21-core-spanish-site/ci-effect-size-power.html): el comienzo de §10.2, antes de §10.2.1, y §10.3 hasta la lista de tres factores.
- En inglés, [«Statistical power» de Statistics Done Wrong](https://www.statisticsdonewrong.com/power.html), hasta antes de «The wrong turn on red». Dice que con 10 tiradas habría un 20 % de posibilidades de descubrir la moneda trucada. Ese número se acerca al que sale si la acusás con 8 caras o más, o con 2 o menos, algo que una moneda pareja hace en 11 de cada 100 tandas. Con el límite del 5 % que anuncia el texto hacen falta 9 o 10 caras, o 0 o 1, y la posibilidad baja a cerca de 5 %. La idea no cambia.

Contestá: ¿qué hace más fácil encontrar una diferencia? Un intervalo va de −2,5 a 4,4 minutos, como el de la parte 4. ¿Qué dirías de alguien que lo lee y concluye «los dos recorridos tardan lo mismo»? Si la página no abre, usá la tercera lectura.

**Para retomar:** guardá las dos respuestas.

## 6. Tres informes (25 min)

En los tres hubo sorteo y la diferencia que importa se escribió antes. Los intervalos son del 95 %, y las cuentas están bien hechas. Para cada uno, escribí si aceptás la conclusión, qué se puede afirmar y qué harías.

- **A. Un lavadero de ropa.** Probó un mensaje nuevo con 80 clientes, 40 y 40. Volvieron 18 con el nuevo y 12 con el viejo: 15 puntos. El intervalo va de −7,5 a 35. Le importaban 10 puntos. El informe dice: «El intervalo contiene el 0: los dos mensajes dan lo mismo. Damos por cerrado el tema».
- **B. Una tarjeta de transporte.** Probó una pantalla nueva con 8000 personas, 4000 y 4000. Terminaron la carga 2760 con la nueva y 2640 con la vieja: 3 puntos. El intervalo va de 1 a 5. Le importaban 6 puntos, porque cambiar todas las máquinas es caro. El informe dice: «El intervalo deja afuera el 0, así que la mejora es real. Cambiamos todas».
- **C. Un club de atletismo.** Probó un plan nuevo con 200 personas, 100 y 100. Lo terminaron 66 con el nuevo y 50 con el viejo: 16 puntos. El intervalo va de 3 a 30. Le importaban 10 puntos. El informe dice: «La mejora fue de 16 puntos y pedíamos 10. Queda comprobado que conviene».

**Para retomar:** guardá lo que decidiste en cada informe y por qué.

## 7. Contrastar (5 min)

En el sitio, pegá las tres diferencias a mano, el intervalo y tu decisión de la parte 3 y lo que escribiste en los tres informes. Si hiciste la parte 4, sumá ese intervalo y esa decisión. Marcá el informe del que estás menos seguro o segura y escribí por qué. Después abrí la resolución y compará.

> **Fuente:** el método de volver a muestrear cada grupo está adaptado de [Introduction to Modern Statistics, §§17.2 y 20.2](https://openintro-ims.netlify.app/inference-two-props), de Mine Çetinkaya-Rundel y Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: casos propios y hoja de cálculo propia. En la ayuda de LibreOffice están [`ALEATORIO.ENTRE`, `SUMA` y el pegado especial](https://help.libreoffice.org/latest/es/text/scalc/01/04060106.html), [`SI`](https://help.libreoffice.org/latest/es/text/scalc/01/04060105.html), [`K.ESIMO.MENOR`](https://help.libreoffice.org/latest/es/text/scalc/01/04060183.html) y [`PERCENTIL` y `PROMEDIO`](https://help.libreoffice.org/latest/es/text/scalc/01/04060184.html). Los casos y sus números son propios.
