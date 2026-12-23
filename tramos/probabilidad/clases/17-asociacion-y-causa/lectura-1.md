# Dos respuestas en la misma tabla (10 min)

En 1986 se publicó una comparación de tratamientos para sacar cálculos de riñón. Acá miramos dos: **A**, cirugía abierta, y **B**, una operación por un orificio pequeño (nefrolitotomía percutánea). Son datos reales y viejos. Sirven para aprender a leer una tabla, **no para elegir un tratamiento**.

| | A | B |
|---|---|---|
| Salió bien | 273 de 350: **78 %** | 289 de 350: **83 %** |

«Salió bien» quiere decir que a los tres meses no quedaban cálculos.

Parece mejor B. Ahora los mismos 700 casos, separados por tamaño. «Chicos» son los de menos de 2 cm. En «grandes», el estudio juntó los de 2 cm o más y los casos con varios cálculos.

| | A | B |
|---|---|---|
| Cálculos chicos | 81 de 87: **93 %** | 234 de 270: **87 %** |
| Cálculos grandes | 192 de 263: **73 %** | 55 de 80: **69 %** |
| Todos | 273 de 350: 78 % | 289 de 350: 83 % |

Con los chicos le va mejor a A. Con los grandes, también. Y en el total gana B. No hay ningún error de cuentas: 81 + 192 = 273 y 234 + 55 = 289.

## Por qué se da vuelta

**Primero, mirá las filas.** A los dos tratamientos les va mejor con los cálculos chicos. El tamaño importa para el resultado.

**Después, mirá cuántos casos difíciles tuvo cada uno.** De los 350 de A, 263 eran grandes: 75 de cada 100. De los 350 de B, 80: 23 de cada 100.

**Por último, juntá las dos cosas.** El 78 % de A está hecho sobre todo con casos grandes. El 83 % de B, sobre todo con casos chicos. Al comparar los totales, comparamos tratamientos y dificultades a la vez.

El tamaño ya estaba antes de operar, importa para el resultado y quedó repartido de otra forma en cada tratamiento. Eso pudo pasar porque se eligió según el tamaño, o porque en cada época llegaban casos distintos: la tabla no lo dice. Algo así, anterior y ligado tanto al tratamiento como al resultado, se llama **factor de confusión** (*confounder*). Cuando el orden que se ve en cada grupo se invierte al juntarlos, se habla de **paradoja de Simpson** (*Simpson's paradox*).

## Comparar con la misma mezcla

Para sacar el tamaño del medio, les damos a los dos los **mismos** casos: los 700 del estudio, 357 chicos y 343 grandes.

- Con A: 93,1 % de 357 más 73,0 % de 343 son unos 583 casos. De 700, el **83 %**.
- Con B: 86,7 % de 357 más 68,75 % de 343 son unos 545 casos. De 700, el **78 %**.

La cuenta supone que cada tratamiento mantendría su porcentaje en cada tamaño. Con la misma mezcla, el orden del total coincide con el de las filas.

Las cifras 83 y 78 son casi las mismas de antes, cambiadas de lugar. Es una casualidad de estos números, no una regla.

## Lo que la tabla no prueba

Separar por tamaño corrige **un** problema, no todos.

- **No hubo sorteo.** Las cirugías abiertas se hicieron entre 1972 y 1980; las otras, entre 1980 y 1985. Además del tamaño, cambió la época. Puede haber cambiado algo más que la tabla no muestra.
- **Las diferencias son chicas.** Supongamos que los dos tratamientos dieran lo mismo y que los resultados se repartieran al azar entre ellos. Saldría una diferencia así o más grande unas 13 de cada 100 veces en los cálculos chicos y unas 48 de cada 100 en los grandes.

Entonces, ¿qué aprendimos? Que el 83 contra 78 no alcanza para decir que B es mejor. Tampoco quedó probado que A lo sea.

> **Fuente:** la tabla está adaptada de [«Paradoja de Simpson»](https://es.wikipedia.org/w/index.php?title=Paradoja_de_Simpson&oldid=171113062), de colaboradores de Wikipedia, versión del 22 de diciembre de 2025, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: explicación propia y cuenta con la misma mezcla. Los años y la falta de sorteo están en [«Confounding and Simpson's paradox»](https://pmc.ncbi.nlm.nih.gov/articles/PMC2541623/), de Steven Julious y Mark Mullee (1994), en inglés, sin licencia abierta: solo enlace. Los datos, los años y la definición de cada grupo son del estudio de [Charig y colegas (1986)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1339981/), en inglés, también solo enlace. Los repartos al azar los contó un programa propio.
