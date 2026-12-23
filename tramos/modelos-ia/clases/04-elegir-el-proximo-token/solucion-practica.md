# Frases, filas y un informe que repite

Las salidas salen de ejecutar el programa con Python 3.14.3. Con 3.9.6, 3.11.11, 3.12.8 y 3.13 salió lo mismo.

## 1. Siempre la más probable

| Fila | Proporciones |
| --- | --- |
| `la` | `gata` 0,5 · `ventana` 0,3 · `lluvia` 0,2 |
| `gata` | `mira` 0,6 · `duerme` 0,4 |
| `mira` | `la` 0,75 · `<fin>` 0,25 |
| `lluvia` | `<fin>` 0,5 · `moja` 0,5 |
| `duerme` | `<fin>` 0,5 · `y` 0,5 |
| `ventana`, `y`, `moja` | una sola opción, con 1 |

- Desde `la`: la gata mira la gata mira la gata. La cortó el límite.
- Desde `lluvia`: lluvia. Hay empate y `<fin>` está primero.
- Desde `y`: y mira la gata mira la gata mira. La cortó el límite.

**Una sola cuenta.** Hay varias respuestas. La tuya vale si, al rehacer la frase con la tabla cambiada, se llega a `<fin>` antes de las 8 palabras. Por ejemplo:

- `mira` → `<fin>` pasa de 1 a 4: sale «la gata mira». Con 3 no alcanza: empata con `la`, que está primera.
- `gata` → `duerme` pasa de 2 a 4: sale «la gata duerme», por el empate de `duerme`.
- `la` → `ventana` pasa de 3 a 6: sale «la ventana».

No demuestra: que el límite de 8 sea el mejor. Solo asegura que la frase se corta.

## 2. Sorteá con una lista

**Lista A.** Termina con `<fin>`: «la gata duerme y mira la ventana».

| Actual | Número | Sumas | Sale |
| --- | --- | --- | --- |
| `la` | 0,12 | 0,5 · 0,8 · 1 | `gata` |
| `gata` | 0,65 | 0,6 · 1 | `duerme` |
| `duerme` | 0,55 | 0,5 · 1 | `y` |
| `y` | 0,30 | 1 | `mira` |
| `mira` | 0,20 | 0,75 · 1 | `la` |
| `la` | 0,50 | 0,5 · 0,8 · 1 | `ventana`, por el borde |
| `ventana` | 0,05 | 1 | `<fin>` |

**Lista B.** La corta el límite: «la lluvia moja la gata duerme y mira».

| Actual | Número | Sumas | Sale |
| --- | --- | --- | --- |
| `la` | 0,85 | 0,5 · 0,8 · 1 | `lluvia` |
| `lluvia` | 0,50 | 0,5 · 1 | `moja`, por el borde |
| `moja` | 0,90 | 1 | `la` |
| `la` | 0,45 | 0,5 · 0,8 · 1 | `gata` |
| `gata` | 0,60 | 0,6 · 1 | `duerme`, por el borde |
| `duerme` | 0,75 | 0,5 · 1 | `y` |
| `y` | 0,30 | 1 | `mira` |

La frase de la lista A está en el texto. La de la B no: todos sus pares están, pero nadie escribió esa frase. El programa no copia frases enteras; encadena pares.

No demuestra: con qué frecuencia sale cada frase. Son dos listas.

## 3. Cambiá la temperatura

| Fila | T | Cuadrados o raíces | Suma | Quedan |
| --- | --- | --- | --- | --- |
| `gata` | 1/2 | 0,36 · 0,16 | 0,52 | 0,692 · 0,308 |
| `gata` | 2 | 0,775 · 0,632 | 1,407 | 0,551 · 0,449 |
| `mira` | 1/2 | 0,5625 · 0,0625 | 0,625 | 0,9 · 0,1 |
| `mira` | 2 | 0,866 · 0,5 | 1,366 | 0,634 · 0,366 |

**No cambian** las filas con una sola opción, que siguen en 1, ni `lluvia` y `duerme`: dos números iguales dan cuadrados iguales y raíces iguales.

| Fila | Sumas con T 1/2 | Sumas con T 1 | Sumas con T 2 |
| --- | --- | --- | --- |
| `la` | 0,658 · 0,895 · 1 | 0,5 · 0,8 · 1 | 0,415 · 0,737 · 1 |
| `gata` | 0,692 · 1 | 0,6 · 1 | 0,551 · 1 |
| `mira` | 0,9 · 1 | 0,75 · 1 | 0,634 · 1 |

| Lista | T | Frase | ¿Cambió? |
| --- | --- | --- | --- |
| A | 1/2 | la gata mira la gata mira la gata | sí: 0,65 queda por debajo de 0,692 |
| A | 2 | la gata duerme y mira la ventana `<fin>` | no |
| B | 1/2 | la ventana `<fin>` | sí: 0,85 queda por debajo de 0,895 |
| B | 2 | la lluvia moja la ventana `<fin>` | sí: 0,45 ya no queda por debajo de 0,415 |

La frase cambia solo si algún número cae del otro lado de un borde que se movió. Desde ahí todo puede ser distinto, porque la fila siguiente es otra.

No demuestra: que la temperatura 1/2 dé frases más cortas o más largas. En A quedó cortada por el límite y en B terminó enseguida.

## 4. Repetilo con un programa

Los huecos: `return proporciones(nuevas)` y `if numero < acumulado:`.

**Contra tus cuentas.** Con temperatura 1 sale:

```text
['la', 'gata', 'duerme', 'y', 'mira', 'la', 'ventana', '<fin>']
['la', 'lluvia', 'moja', 'la', 'gata', 'duerme', 'y', 'mira']
```

Las otras cuatro son las de la tabla de la parte 3. Estas listas descubren dos errores comunes:

- Con `<=` en lugar de `<`, la lista B con temperatura 1 da `['la', 'lluvia', '<fin>']`: el 0,50 se quedó con `<fin>`.
- Si `cambiar` devuelve `nuevas` sin volver a dividir, la lista A con temperatura 2 da `['la', 'gata', 'mira', 'la', 'gata', 'mira', 'la', 'gata']`.

**Con semilla 5.** Sale lo mismo las dos veces que lo corrés:

```text
['la', 'ventana', '<fin>']
['la', 'gata', 'duerme', 'y', 'mira', 'la', 'lluvia', '<fin>']
```

La lista de números es la misma. Con temperatura 1, 0,623 cae en `ventana`; con 1/2, en `gata`.

**Muchos sorteos.** Lo esperado para `gata` es cerca de 500, 658 y 415.

| Temperatura | Semilla | `gata` | `ventana` | `lluvia` |
| --- | --- | --- | --- | --- |
| 1 | 1 | 473 | 309 | 218 |
| 1 | 2 | 496 | 304 | 200 |
| 0.5 | 1 | 640 | 248 | 112 |
| 0.5 | 2 | 660 | 225 | 115 |
| 2 | 1 | 397 | 320 | 283 |
| 2 | 2 | 400 | 343 | 257 |

**Ninguna semilla es mejor.** La 2 quedó más cerca de lo esperado con las tres temperaturas. No son tres pruebas: cada semilla usa los mismos 1000 números las tres veces. El resultado describe esos números. La tabla es la misma, y la semilla no sabe qué fila se va a sortear.

No demuestra: que con otra semilla no salga un resultado más alejado.

## 5. El aviso de la biblioteca

**Lo rechazaría.** Dos razones alcanzan, cada una por su lado:

1. **Veinte corridas con la misma semilla son una sola.** La lista de números es idéntica, así que la frase también. No dice cuántas veces acierta.
2. **Bajar la temperatura empeoró las chances.** En la fila `dura`, `quince` tiene 3/9 = 0,333. Con temperatura 1/2 los cuadrados son 0,444 y 0,111, suman 0,555 y `quince` queda en 0,2. Lo más repetido es «siete», que hoy es falso.

La prueba: 20 semillas distintas, de la 1 a la 20, mirando si la frase dice `quince`. Con temperatura 1/2 acertó 5 de 20; con temperatura 1, 10 de 20. Veinte es poco para una cifra firme. Con `contar(avisos["dura"], 0.5, 1)`, `quince` sale 218 de 1000; con temperatura 1, 354.

```python
semilla = 1
aciertos = 0
while semilla <= 20:
    if "quince" in generar(avisos, "préstamo", lista_al_azar(semilla, 7), 0.5):
        aciertos = aciertos + 1
    semilla = semilla + 1
print(aciertos)
```

`"quince" in` una lista pregunta si está ese elemento. Sale `5`.

**Qué sí ayudaría:** sacar los avisos vencidos y volver a contar. El problema está en los datos, no en el sorteo.

Lo que firmaría: «Rechazado. Con temperatura 1/2 dice *quince* cerca de 1 de cada 5 veces. Repetir la semilla 8 no agrega evidencia. Se vuelve a evaluar con una tabla hecha solo con avisos vigentes».

También vale una condición: usarlo recién cuando se saquen los avisos vencidos y se vuelva a contar. Si los vencidos son los que dicen «siete», en `dura` queda una sola opción, `quince`, y sale siempre, con cualquier semilla y cualquier temperatura. Probar con semillas distintas hace falta si en la tabla nueva queda alguna fila con varias opciones. No vale una condición que solo pida otra semilla u otra temperatura: ninguna de las tres temperaturas pone a `quince` por encima de `siete`.

Límite: esto vale para esta tabla. No dice qué pasa con otras preguntas del mostrador.

Los textos, las tablas y los programas son propios.
