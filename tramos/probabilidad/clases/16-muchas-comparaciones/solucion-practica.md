# Para comparar tus cuentas

## 1. Tu predicción

Cualquier número sirve para comparar. Se espera 1 hallazgo en promedio y unas 36 de cada 100 tandas quedan en cero. En una sola tanda, 4 o más salen en menos de 2 de cada 100. En 1000 tandas, la cantidad en cero queda entre 329 y 388 en al menos 95 de cada 100 intentos.

## 2. Las dos tandas

En las del programa, la tanda 1 tiene **0 hallazgos** y la tanda 2 tiene **1**: el último libro, 456. El trío 123 aparece una vez en cada tanda. Con la segunda regla, son 1 y 2 hallazgos.

Tus números pueden ser otros. Esto es lo que se espera de una tanda, si los papelitos están bien mezclados:

| Hallazgos | De cada 100 tandas |
|---|---|
| 0 | 36 |
| 1 | 38 |
| 2 | 19 |
| 3 | 6 |
| 4 o más | 2 |

Suman 101 por el redondeo. Con 0 a 3 estás en lo común. Con 4 o 5, es raro y puede pasar. Con 6 o más, revisá si marcaste solo 456 y si mezclaste bien; si está todo en orden, tu tanda vale.

## 3. La cuenta exacta

| | Un trío cuenta | Dos tríos cuentan |
|---|---|---|
| Un libro da hallazgo | 1/20 = 0,05 | 2/20 = 0,10 |
| No lo da | 0,95 | 0,90 |
| Se esperan en 20 | **1** | **2** |
| No hay ninguno | **0,358** | **0,122** |
| Hay al menos uno | 0,642 | 0,878 |

Los pasos de 0,95: 0,9025 (2 veces), 0,81451 (4), 0,66342 (8), 0,44013 (16) y 0,44013 × 0,81451 = 0,35849 (20). Una diferencia en el último decimal es por el redondeo.

**Exactamente uno:** 0,35849 ÷ 0,95 = 0,37736, y 20 × 0,05 × 0,37736 = **0,377**. Se multiplica por 20 porque el hallazgo puede estar en cualquiera de los 20 libros.

**Qué supone cada uno.** Todos suponen que la tarjeta no cambia nada y que el sorteo es parejo. El 1 y el 2 esperados no piden más, así que valen aunque las mismas 6 personas vean todos los libros. Los demás salen de multiplicar y piden que las comparaciones sean independientes: con las mismas personas ya no se pueden asegurar.

Nadie cambió a las personas ni los libros entre una columna y la otra. Cambió la regla.

## 4. Las mil tandas

| Hallazgos | Cuenta exacta, de 1000 | Tanda del programa | Dónde cae en al menos 95 de cada 100 intentos |
|---|---|---|---|
| 0 | 358 | 359 | 329 a 388 |
| 1 | 377 | 361 | 347 a 408 |
| 2 | 189 | 193 | 165 a 213 |
| 3 | 60 | 60 | 45 a 75 |
| 4 o más | 16 | 27 | 9 a 24 |

El promedio de la tanda fue 1,043, y lo común es que quede entre 0,94 y 1,06.

Fijate en la última fila: 27 queda fuera de su rango. No se cambió por otra. Es la primera que salió. Mirando solo esa fila, 27 o más sale en menos de 1 de cada 100 intentos. Pero miramos cinco filas, y que alguna se salga de su rango pasa en unos 19 de cada 100. Es el tema de esta clase.

Las cinco repeticiones, de 344 a 386, están dentro del rango de la primera fila. Con la segunda regla se esperan 122 tandas en cero. En la tanda del programa hubo 116, y lo común es entre 102 y 142.

**Si algo no te da:**

- Menos de 300 o más de 420 tandas en cero con la primera regla: contá las columnas. Tienen que ser 20, de la A a la T.
- La columna U da solo 0 o 20: las 20 columnas están usando el mismo sorteo. Volvé a pegar A4 en todo el bloque.
- Z10 da 20 o 0: fijaste la columna sin volver a poner 1 en B1. Poné 1 y repetí la copia a W4. Z9 no lo detecta, porque igual da 1000.
- Z9 no da 1000: revisá que Z4 a Z8 miren la columna W entera.

## 5. El libro

- **Poldrack.** La figura es de **un millón** de pruebas por tanda: el gráfico de la izquierda queda alrededor de 50.000, que es el 5 % de un millón. El texto habla de unos 500 hallazgos falsos y de un umbral de 0,000005. Esos dos números corresponden a **10.000** pruebas: 10.000 × 0,05 = 500 y 0,05 ÷ 10.000 = 0,000005. Con un millón serían 50.000 y 0,00000005. La figura y el texto no coinciden, pero la idea no cambia.
- **Statistics Done Wrong** da 64 % con 20 comparaciones y 90 % con 45. Dan bien: 1 − 0,358 = 0,642, y 0,95 multiplicado 45 veces es 0,099. Supone que las comparaciones son independientes y no lo dice ahí. También supone que ninguna tiene un efecto, y eso sí lo dice para las 20.

## 6. El informe de las bicicletas

1. Se esperan 16 × 0,05 = **0,8** hallazgos falsos. No aparece ninguno en 0,95 multiplicado 16 veces, 0,440: al menos uno aparece en **56 de cada 100** tandas. Las dos cifras son un techo, porque el 5 es algo mayor que la chance real.
2. 5 ÷ 16 = **0,31 de cada 100**. Puerto dio 3 y no la pasa. Por el otro camino, 3 × 16 = 48.
3. Una versión posible:

> Probamos una flecha proyectada en el piso en 16 estaciones, con un sorteo aparte en cada una. Antes de medir decidimos mirar las que dieran un valor p de 5 de cada 100 o menos. Una lo cumplió: Puerto, con 3. Allí devolvieron bien 61 de 100 personas con flecha y 45 de 100 sin ella. Las otras 15 dieron entre 9 y 95. Aunque la flecha no cambiara nada, podríamos ver hasta 0,8 estaciones así en promedio. Puerto es una pista, no una prueba. Proponemos repetir el sorteo ahí con otras personas, y no instalarla en las 16 todavía.

4. Se podría perder una mejora real. Con el umbral más bajo es más fácil que se escape una flecha que ayuda, y 100 personas por grupo pueden no alcanzar para notar una mejora chica.

También vale proponer instalarla solo en Puerto si es barato, o juntar las 16 estaciones en una comparación nueva, fijada antes de medir con otras personas. **No puede faltar** que fueron 16 y que las otras 15 no cumplieron la regla. No hace falta decir que alguien quiso engañar: el informe no lo muestra.

## 7. Los dos casos

**El supermercado.** La conclusión no se sostiene. Con 25 comparaciones, el umbral corregido es 5 ÷ 25 = 0,2 de cada 100, y 0,1 lo pasa. Por el otro camino, 0,1 × 25 = 2,5. Aun contando las 25, el azar solo rara vez da algo así. Haber hecho muchas pruebas pide más, no borra todo. Tampoco queda probado que el cambio convenga: falta ver cuánto cambia la venta y qué cuesta. Seguiría con ese.

**La radio.** Tampoco se sostiene. Hizo una cuenta, pero eligió entre **15** después de mirar la tabla. El umbral corregido es 5 ÷ 15 = 0,33, y 4 no llega. No se puede asegurar que un hallazgo falso saldría en 54 de cada 100 tandas, porque las 15 cosas son de los mismos oyentes. La corrección sirve igual. Haría otro sorteo, con oyentes nuevos, y miraría solo los mensajes de la noche.

El informe con más comparaciones es el que tiene el resultado más firme. Si le creíste más a la radio porque dice «una sola», ese es el error que buscaba esta parte.

> **Fuente:** los datos de la parte 5 salen de [Statistical Thinking for the 21st Century, §9.4](https://statsthinking21.github.io/statsthinking21-core-spanish-site/hypothesis-testing.html), de Russell A. Poldrack, CC BY-NC 2.0, solo enlace, y de [Statistics Done Wrong](https://www.statisticsdonewrong.com/p-value.html), de Alex Reinhart, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Las demás cuentas y tandas salen de programas propios.
