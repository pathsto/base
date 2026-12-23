# Dónde, qué hacer y qué se tiene que ver (9 min)

Ya sabés qué explicar. Ahora hay que ponerlo en pasos. Un paso que otra persona puede seguir tiene hasta tres piezas:

1. **Dónde.** El archivo, la pantalla, la columna.
2. **Qué hacer.** Una sola acción, que empieza con un verbo: abrí, copiá, contá.
3. **Qué se tiene que ver** si salió bien. Eso es un **control**.

Con el control, la persona se da cuenta sola de que se desvió. Para que sepa qué hacer entonces, escribí esto una vez, antes del paso 1:

> Si en algún paso no ves lo que dice, no sigas. Anotá el número del paso y qué ves.

## Dónde hace falta un control

No todos los pasos lo necesitan. Preguntate: **si este paso sale mal, ¿se puede hacer el siguiente igual?**

- Si no se puede, el error se nota solo. Quien no logró abrir el archivo no va a poder contar sus filas.
- Si se puede, poné un control. Quien abrió el archivo de otro mes va a contar filas sin enterarse.

## Un control no es el resultado

«Tienen que verse 30 filas» ayuda a saber si se abrió el archivo correcto. «Tienen que quedarte 4 filas sin firma» cuenta el final. Quien lo lee sabe qué número buscar y puede dejar de mirar cuando llega a 4.

Podés decir cuántas filas hay que revisar. No digas cuántas cumplen lo que se busca: ese es el número que la persona tiene que encontrar. Si el único control posible cuenta el resultado, dejá el paso sin control. Suele pasar en el último.

Por eso el informe del medidor empezaba con una pregunta y dejaba el número en otra hoja. La persona anota su resultado y recién después lo compara.

## Un caso para completar

Caso ficticio. Selva usa planillas todos los días y nunca vio la de socios del club. Va a verificar a cuántos les falta cargar el teléfono. Esta es la copia del 5 de junio de 2026, `socios.csv`:

| Socio | Teléfono | Socio | Teléfono |
|---|---|---|---|
| S1 | 555-0101 | S5 | 555-0105 |
| S2 | | S6 | |
| S3 | 555-0103 | S7 | 555-0107 |
| S4 | - | S8 | 555-0108 |

En este club, un guion quiere decir que la persona avisó que no tiene teléfono. Quien escribió el borrador lo sabe. Selva, no.

1. Abrí `socios.csv`, la copia guardada junto con este informe. Tienen que verse 8 socios, de S1 a S8.
2. Filtrá los que no tienen teléfono.
3. Contá los socios que quedaron y anotá sus códigos.

El paso 1 tiene las tres piezas. En el paso 2, a Selva le pueden quedar dos socios o tres, y el paso 3 se puede hacer igual en los dos casos. Copiá y completá en papel:

> 2. En la columna ______, dejá solo las celdas ______. Una celda con un guion ______, porque quiere decir que ______. En los socios que queden, esa columna tiene que verse ______.

Fijate que el último espacio sea un control y no el resultado. Guardá tu respuesta para el chequeo.

> **Fuente:** la recomendación de empezar cada paso con un verbo que pida una acción está adaptada de Google, [«Lists and tables»](https://developers.google.com/tech-writing/one/lists-and-tables), de *Technical Writing One*, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. Las tres piezas, la prueba del control y el caso son propios.
