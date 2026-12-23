# Qué muestran las flechas

Casos ficticios. Corregiría **L, M, N y Q**. Las salidas son de Python 3.14.3, y con 3.11.11 fueron las mismas.

## Pileta

| Línea | `cupo` | `libres` | Sale |
| --- | --- | --- | --- |
| 1 | 50 | — | |
| 2 | 50 | 50 | |
| 3 | 70 | 50 | |
| 4 | 70 | 35 | |
| 5 | 70 | 35 | `70 35` |

**J es correcta.** `libres = cupo` hace que los dos nombres se refieran al mismo objeto. En Python Tutor se ven dos flechas a un solo 50.

**M es falsa.** La fila 3 muestra que `libres` sigue en 50. Se referían al mismo 50, pero la línea 3 mueve solo el nombre de la izquierda. Firmaría: «Sale `70 35`, porque la línea 3 cambia solo `cupo`».

**P es correcta.** La línea 3 usa y cambia `cupo`. La 4 usa y cambia `libres`. Ninguna necesita lo que deja la otra, así que sale `70 35` en los dos órdenes.

**R es correcta.** Con ese cambio, `cupo` ya vale 70 cuando `libres` lo toma, y 70 − 15 es 55. M y R nombran la misma salida, pero una habla del programa original y la otra, del cambiado.

## Cartel

| Línea | `piso` | `puerta` | Sale |
| --- | --- | --- | --- |
| 1 | `"4"` | — | |
| 2 | `"4"` | 4 | |
| 3 | `"4"` | 4 | `4 4` |
| 4 | `"4B"` | 4 | |
| 5 | `"4B"` | 4 | `4B` |

**K es correcta.** `print` saca las comillas. Para saber cuál es el string hay que mirar la asignación o el dibujo.

**N es falsa.** `piso` es un string y `puerta`, un número. `+` no los pega ni los suma. Después de mostrar `4 4`, el programa se detiene en la línea 4 y la 5 no se cumple:

```text
TypeError: can only concatenate str (not "int") to str
```

Firmaría: «Con `piso + puerta` se detiene en la línea 4». Saldría `44` si `puerta` fuera `"4"`.

**Q es falsa.** `piso = 7` se cumple sin problemas. Ser string es algo del objeto `"4B"`, no del nombre `piso`. Firmaría: «Después de `piso = 7`, `piso` se refiere a un número». La nota mezcla dos cosas parecidas: asignar un número está permitido, y sumarle un número a un string no.

## Balanza

| Línea | `lectura` | `peso` | Entra o sale |
| --- | --- | --- | --- |
| 1 | `"30"` | — | entra `30` |
| 2 | `"30"` | 30 | |
| 3 | `"30"` | 30 | sale `Lectura: 30` |
| 4 | `"30"` | 32 | |
| 5 | `"30"` | 32 | sale `Con caja: 32` |

**L es falsa.** `int(lectura)` arma un número nuevo y deja el string como estaba. Firmaría: «`peso` se refiere a un número y `lectura`, a un string». La salida de la línea 3 no lo delata, por lo mismo que en K. Si agregás al final `print(lectura + 2)`, el programa se detiene ahí con un `TypeError`.

**O es correcta.** `int` no puede leer `30 kg` como un entero:

```text
ValueError: invalid literal for int() with base 10: '30 kg'
```

La línea 3 está más abajo y no llega a cumplirse. La pregunta de la línea 1 sí se vio.

## Qué mirar

Una nota sobre una salida se revisa con la salida. Una nota sobre qué es cada cosa necesita la tabla con comillas o el dibujo. En las dos notas sobre cambios de orden, la pregunta fue la misma: ¿alguna de las dos líneas usa lo que deja la otra?

Los programas, tablas y notas son propios.
