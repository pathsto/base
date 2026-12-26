# Qué deja cada línea

Caso ficticio. Una tarjeta de transporte tiene 900 de saldo y un viaje cuesta 250. Este programa muestra cuánto queda. Está escrito en **Python**, un lenguaje de programación.

```python
saldo = 900
viaje = 250
saldo = saldo - viaje
print(saldo)
viaje = 300
print("Quedan", saldo)
```

En los programas de esta clase, cada línea se cumple una vez, de arriba hacia abajo, sin saltear ninguna ni volver atrás. La primera es la línea 1.

## Leer una asignación

Una línea con `=` es una **asignación** (*assignment*). Python la cumple en este orden:

1. Calcula lo que está **a la derecha**, con lo que valen los nombres en ese momento.
2. Le da ese resultado al nombre que está **a la izquierda**.

El `=` no dice que dos cosas sean iguales. Es una orden. Leé la línea 3 así: «`saldo` pasa a ser lo que valía menos `viaje`». Un nombre que recibe valores de esta manera se llama **variable**.

`+`, `-` y `*` suman, restan y multiplican.

## Leer un print

`print` muestra algo en la pantalla. No cambia ninguna variable.

- Entre comillas va un **string**, un pedazo de texto. Sale igual, sin las comillas.
- Sin comillas va un nombre o una cuenta. Sale su valor.
- Con una coma salen los dos, separados por un espacio.

## La tabla

Una fila por línea. Anoto cómo queda todo **después** de cumplirla. La raya quiere decir que ese nombre todavía no existe.

| Línea | Instrucción | `saldo` | `viaje` | Sale |
| --- | --- | --- | --- | --- |
| 1 | `saldo = 900` | 900 | — | |
| 2 | `viaje = 250` | 900 | 250 | |
| 3 | `saldo = saldo - viaje` | 650 | 250 | |
| 4 | `print(saldo)` | 650 | 250 | `650` |
| 5 | `viaje = 300` | 650 | 300 | |
| 6 | `print("Quedan", saldo)` | 650 | 300 | `Quedan 650` |

En la línea 3, la cuenta usa el 900 y recién después `saldo` pasa a 650. Por eso el mismo nombre puede estar de los dos lados.

La línea 5 cambia `viaje` y nada más. La línea 3 ya se cumplió y Python no vuelve a hacerla. `saldo` guarda un resultado, no la cuenta que lo produjo.

## En qué se parece a la máquina

**Little Man Computer** es un modelo de computadora hecho para enseñar. Su memoria son **casilleros** numerados, y cada uno guarda un número. El número de un casillero es su **dirección**. Las cuentas se hacen en un lugar aparte, el **acumulador**, que tiene un solo número por vez. Para esta clase alcanza con estas instrucciones, que se cumplen en orden, de a una:

- `LDA 20` copia en el acumulador lo que hay en el casillero 20.
- `STA 20` copia el acumulador en el casillero 20. Lo que había ahí se pierde.
- `ADD 20` le suma al acumulador lo que hay en el casillero 20, y `SUB 20` se lo resta.
- `HLT` para la máquina.

`20  DAT 6` no es una orden: deja un 6 en el casillero 20 antes de empezar.

| En Little Man Computer | En Python |
| --- | --- |
| `LDA 20` busca por la dirección 20 | `print(saldo)` busca por el nombre `saldo` |
| `STA 20` pisa lo que había en el casillero | asignar otra vez pisa: `saldo` ya no da 900 |
| Leer un casillero no lo vacía | Usar un nombre no lo cambia |

También hay una diferencia de tamaño. La línea 3 trae dos valores, resta y asigna. En la máquina eso lleva tres instrucciones: `LDA`, `SUB` y `STA`.

La comparación sirve para empezar, pero no llega hasta el final. En la próxima lectura vas a ver dónde se rompe.

Las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, capítulo 3](https://docs.python.org/es/3.14/tutorial/introduction.html), de la Python Software Foundation. Solo enlace. La máquina es una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: resumen, comparación, programa, tabla y ejemplo propios.
