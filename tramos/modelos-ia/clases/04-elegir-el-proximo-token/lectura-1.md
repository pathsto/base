# Siempre la más probable

Un modelo de lenguaje no entrega una palabra. Entrega una **proporción** para cada continuación posible: qué parte del total le toca a cada una. También se la llama **probabilidad** (*probability*). Elegir cuál se escribe es otro paso, con una regla aparte. Cambiar la regla no cambia lo que el modelo aprendió.

En esta clase cada palabra es un **token**, el pedazo de texto con el que trabaja el modelo. Es una simplificación: los modelos grandes suelen usar pedazos más chicos.

## La tabla

El texto de partida es inventado y tiene seis frases:

```text
la gata mira la ventana
la gata mira la lluvia
la gata duerme
la gata duerme y mira la ventana
la lluvia moja la ventana
la gata mira
```

Esta tabla cuenta qué token viene después de cada uno. `<fin>` marca el final de una frase.

| Actual | Siguiente y cuántas veces |
| --- | --- |
| `la` | `gata` 5, `ventana` 3, `lluvia` 2 |
| `gata` | `mira` 3, `duerme` 2 |
| `mira` | `la` 3, `<fin>` 1 |
| `ventana` | `<fin>` 3 |
| `lluvia` | `<fin>` 1, `moja` 1 |
| `duerme` | `<fin>` 1, `y` 1 |
| `y` | `mira` 1 |
| `moja` | `la` 1 |

Para pasar una fila a proporciones se suma y se divide. La fila `la` suma 10, así que quedan 5/10, 3/10 y 2/10: **0,5, 0,3 y 0,2**. Siempre suman 1. En el texto los decimales van con coma; en Python, con punto.

## La primera regla

**Elegí la opción con la proporción más alta. Si hay empate, la que está primera en la fila.** Empezamos con `la`:

| Actual | Más alta | Frase hasta ahora |
| --- | --- | --- |
| `la` | `gata`, 0,5 | la gata |
| `gata` | `mira`, 0,6 | la gata mira |
| `mira` | `la`, 0,75 | la gata mira la |
| `la` | `gata`, 0,5 | la gata mira la gata |

Volvimos a `la`. Esta regla mira solo el token actual, así que de `la` va a salir siempre lo mismo: la gata mira la gata mira la gata… El `<fin>` está en la fila `mira`, pero nunca es el más alto. **Queda dando vueltas.**

No es mala suerte. Con esta regla, cada token lleva a uno solo. Como hay pocos tokens, o se llega a `<fin>` o tarde o temprano se repite uno, y desde ahí se repite todo.

Por eso hace falta un **límite de largo**. Acá son **8 palabras, contando la primera**. `<fin>` no se cuenta. Si se llega a 8, la frase se corta aunque no haya terminado: «la gata mira la gata mira la gata».

Los modelos grandes miran mucho más que la última palabra, así que no repiten por esta misma razón exacta. Aun así, elegir siempre lo más probable suele dar textos genéricos y repetitivos. En inglés esta regla se llama *greedy decoding*.

## En Python

La tabla se guarda como un diccionario de diccionarios. `cuentas["la"]` es la fila de `la`, y `cuentas["la"]["gata"]` es 5.

```python
cuentas = {
    "la": {"gata": 5, "ventana": 3, "lluvia": 2},
    "gata": {"mira": 3, "duerme": 2},
}
fila = cuentas["la"]
total = 0
for token in fila:
    total = total + fila[token]
print(total)
print(fila["gata"] / total)
```

Salen `10` y `0.5`. Hay dos cosas para mirar:

- `for token in fila` recorre las **claves** del diccionario, en el orden en que se escribieron: `gata`, `ventana`, `lluvia`. El valor se pide con `fila[token]`.
- `/` divide y da un número con decimales.

La repetición al elegir siempre lo más probable se cuenta con palabras propias a partir de Jurafsky y Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/), borrador del 19 de agosto de 2026, §7.6.1, en inglés. Solo enlace. El texto, la tabla y el programa son propios.
