# Sortear según las proporciones

La segunda regla hace lo mismo que la taza: las opciones con más proporción salen más seguido, pero las otras también pueden salir. Para poder repetir la cuenta, en vez de papelitos usamos números entre 0 y 1. El 0 puede salir; el 1, no.

## De un número a una opción

Poné las proporciones de la fila una detrás de la otra y andá sumando. La fila `la` queda así:

| Opción | Proporción | Suma hasta acá | Le tocan los números |
| --- | --- | --- | --- |
| `gata` | 0,5 | 0,5 | desde 0 hasta antes de 0,5 |
| `ventana` | 0,3 | 0,8 | desde 0,5 hasta antes de 0,8 |
| `lluvia` | 0,2 | 1 | desde 0,8 hasta antes de 1 |

**La regla: elegí la primera opción cuya suma sea mayor que el número.** Con 0,62, la suma de `gata` no alcanza, porque 0,5 no es mayor que 0,62. La de `ventana` sí. Sale `ventana`.

**¿Y en el borde?** Con 0,5 justo sale `ventana`: 0,5 no es mayor que 0,5. El número del borde es siempre de la opción que sigue. Así cada número le toca a una sola opción.

## Una frase entera

Cada elección gasta un número de la lista, aunque la fila tenga una sola opción. La frase termina con `<fin>` o al llegar a 8 palabras. La lista es 0,30 · 0,71 · 0,50 · 0,90 · 0,10 · 0,80 · 0,20. Los primeros pasos están resueltos:

| Actual | Número | Sumas de la fila | Sale |
| --- | --- | --- | --- |
| `la` | 0,30 | 0,5 · 0,8 · 1 | `gata` |
| `gata` | 0,71 | 0,6 · 1 | `duerme` |
| `duerme` | 0,50 | 0,5 · 1 | `y`, por la regla del borde |
| `y` | 0,90 | 1 | `mira` |
| `mira` | 0,10 | 0,75 · 1 | ____ |
| ____ | 0,80 | ____ | ____ |
| ____ | 0,20 | ____ | ____ |

Copiá las tres últimas filas y completalas. Buscá después si la frase que salió está entre las seis del texto. Guardá tu respuesta para el chequeo.

## De dónde salen los números

La **biblioteca estándar** (*standard library*) es lo que ya viene con Python. Una de sus partes se llama `random`, y hay que pedirla con `import`:

```python
import random
azar = random.Random(5)
print(round(azar.random(), 3))
print(round(azar.random(), 3))
otro = random.Random(5)
print(round(otro.random(), 3))
```

Sale esto:

```text
0.623
0.742
0.623
```

- `random.Random(5)` arma un **generador** (*generator*). El 5 es la **semilla** (*seed*): el número que fija desde dónde empieza.
- Cada `azar.random()` da el número siguiente, desde 0 y siempre menor que 1.
- `round(x, 3)` redondea a 3 decimales, solo para mostrarlo.
- `otro` se armó con la misma semilla, así que empieza otra vez por el mismo número.

Los números parecen al azar, pero salen de una cuenta. Python promete que `random()` seguirá dando la misma lista para la misma semilla en versiones futuras, si se usa la misma manera de sembrar.

**La semilla repite el sorteo. No lo mejora.** No hay semillas que sepan más. Si probás varias y te quedás con la frase que te gustó, elegiste vos: el modelo es el mismo. Y lo que se repite es la lista de números. Si cambia la tabla, esa misma lista puede dar otra frase.

El sorteo según las proporciones se cuenta con palabras propias a partir de Jurafsky y Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), §3.4 y §7.6.2, en inglés. Lo que promete Python está en [random, «Notas sobre la reproducibilidad»](https://docs.python.org/es/3.14/library/random.html#notes-on-reproducibility), de la Python Software Foundation. Solo enlaces. Los ejemplos y la lista de números son propios.
