# Una fila por token

Para contar palabras alcanzaba con un número por clave. Ahora cada token necesita **su propia fila de cuentas**. Es lo segundo nuevo: un diccionario cuyos valores son otros diccionarios.

```python
cuentas = {"hoy": {"llueve": 2, "sopla": 1}, "y": {"hoy": 2}}
print(cuentas["hoy"])
print(cuentas["hoy"]["sopla"])
```

Salen `{'llueve': 2, 'sopla': 1}` y `1`. Se lee de izquierda a derecha: `cuentas["hoy"]` es la fila de `hoy`, y `["sopla"]` busca adentro de esa fila. El orden es siempre **`cuentas[actual][siguiente]`**: primero el que ya salió, después el que vino detrás.

## Contar los pares

Caso ficticio. La lista ya tiene el final puesto.

```python
tokens = ["hoy", "llueve", "y", "hoy", "sopla", "<fin>"]
cuentas = {}
for token in tokens:
    cuentas[token] = {}
actual = ""
for siguiente in tokens:
    if actual != "":
        fila = cuentas[actual]
        if siguiente in fila:
            fila[siguiente] = fila[siguiente] + 1
        else:
            fila[siguiente] = 1
    actual = siguiente
for token in cuentas:
    print(token, cuentas[token])
```

**Primer bucle: una fila vacía para cada token.** `hoy` aparece dos veces, así que su fila se crea y después se pisa con otra vacía. No se pierde nada, porque todavía no se contó ningún par.

**Segundo bucle: los pares.** Para formar un par hace falta recordar el token de la vuelta anterior. Eso guarda `actual`.

- Empieza en `""`, el string vacío, que quiere decir «todavía no hubo ninguno». `split` no devuelve nunca un token vacío, así que no se confunde con uno.
- `fila = cuentas[actual]` no copia la fila. `fila` y `cuentas[actual]` son dos nombres para el mismo diccionario, así que sumar en `fila` cambia la tabla.
- El `if siguiente in fila` es el de siempre: sumar 1 si la clave está, crearla con 1 si no.
- `actual = siguiente` va **al final** de la vuelta y fuera del `if`. Lo que recién fue el siguiente pasa a ser el actual de la próxima.

| Vuelta | `actual` | `siguiente` | Qué cambia |
| --- | --- | --- | --- |
| 1 | `""` | `hoy` | nada: no hay par |
| 2 | `hoy` | `llueve` | `cuentas["hoy"]["llueve"]` pasa a 1 |
| 3 | `llueve` | `y` | `cuentas["llueve"]["y"]` pasa a 1 |
| 4 | `y` | `hoy` | `cuentas["y"]["hoy"]` pasa a 1 |
| 5 | `hoy` | `sopla` | `cuentas["hoy"]["sopla"]` pasa a 1 |
| 6 | `sopla` | `<fin>` | `cuentas["sopla"]["<fin>"]` pasa a 1 |

Son 6 tokens y 5 pares.

**Tercer bucle: mostrar.** Un `for` sobre un diccionario da sus **claves**, una por vuelta, en el orden en que se crearon. Con la clave se pide el valor:

```text
hoy {'llueve': 1, 'sopla': 1}
llueve {'y': 1}
```

Faltan tres renglones. Escribilos en tu hoja antes de seguir. Mirá la tabla para decidir qué hay en la fila de `<fin>`.

## Lo que no está

`cuentas["hoy"]["hoy"]` detiene el programa con `KeyError: 'hoy'`: la fila existe, pero ese par no apareció. Solo se guardan los pares que aparecieron. En una tabla dibujada en papel habría una casilla con 0.

Guardá tus tres renglones para el chequeo.

> **Fuentes.** Las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, sección 5.5](https://docs.python.org/es/3.14/tutorial/datastructures.html#dictionaries), y [Tipos integrados, `dict`](https://docs.python.org/es/3.14/library/stdtypes.html#mapping-types-dict), de la Python Software Foundation. Solo enlace. El programa, la tabla y los ejemplos son propios.
