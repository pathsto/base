# Las reservas sin seña (20 min)

**Sin ayuda.** Todo el caso es **ficticio**. Delia escribió un informe sobre las reservas de un salón. Lo siguió Saúl, que usa planillas todas las semanas y nunca había visto estas reservas.

> **Qué se verifica.** ¿Cuántas reservas de la semana del 1 al 7 de junio de 2026 quedaron sin seña?
>
> **Pasos.**
> 1. Abrí `reservas.csv`, la copia guardada junto con este informe. Tienen que verse 12 filas.
> 2. Dejá solo las filas con fecha del 1 al 7 de junio.
> 3. Sacá las que no van.
> 4. Marcá las que tienen un 0 en Seña. Si la celda está vacía, también se marca.
> 5. Contá las marcadas y el total que dejaste. Anotá los códigos.

| Código | Fecha | Estado | Seña | Código | Fecha | Estado | Seña |
|---|---|---|---|---|---|---|---|
| R01 | 1/6 | Confirmada | 5000 | R07 | 5/6 | Pendiente | 5000 |
| R02 | 2/6 | Confirmada | 0 | R08 | 6/6 | Confirmada | 5000 |
| R03 | 2/6 | Cancelada | 0 | R09 | 6/6 | Cancelada | 5000 |
| R04 | 3/6 | Pendiente | 0 | R10 | 7/6 | Pendiente | |
| R05 | 4/6 | Confirmada | | R11 | 8/6 | Confirmada | 0 |
| R06 | 5/6 | Confirmada | 5000 | R12 | 9/6 | Confirmada | 5000 |

Estos son los dos registros:

| Paso | Delia | Saúl |
|---|---|---|
| 1 | 12 filas | «Veo 12 filas» |
| 2 | R01 a R10 | «Quedaron R01 a R10» |
| 3 | Sacó R03 y R09 | «Saqué R03, R04, R07, R09 y R10» |
| 4 | Marcó R02, R04, R05 y R10 | «Marqué R02 y R05» |
| 5 | 4 de 8 | «2 de 5» |

Alguien comparó los registros y escribió ocho notas. **Dos tienen un error.** Una nota tiene un error si el informe, la planilla o los registros la desmienten.

1. Hasta el paso 2, Delia y Saúl tenían las mismas filas.
2. La primera diferencia aparece en el paso 3: a Delia le quedaron 8 filas y a Saúl, 5.
3. El texto del paso 3 decía qué filas sacar, y Saúl no le prestó atención.
4. Saúl aplicó bien el paso 4 a la reserva R05: la celda de Seña está vacía y la marcó.
5. El paso 4 es ambiguo: por eso Saúl no marcó R04 ni R10.
6. El control del paso 1 sirve para saber si se abrió la planilla completa, y no adelanta cuántas reservas quedaron sin seña.
7. Los pasos 1 y 2 coincidieron, así que la nueva prueba puede empezar en el paso 3.
8. Si Delia le explica el informe en voz alta y Saúl llega a 4 de 8, ese resultado no prueba que el texto alcance.

Marcá primero las dos notas que revisarías antes y por qué. Para cada error, copiá **el dato o hacé la prueba que lo refuta** y escribí la corrección. Para las demás, anotá qué las respalda. Al final, si algún paso necesita cambios, escribí cómo quedaría.
