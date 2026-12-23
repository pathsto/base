# El conteo que defendés

## Volvé a la hoja de las cartas (7 min)

Copiá tu respuesta previa antes de tocarla. Hacé la tabla del programa que está al final de esta página, con la pila de la pregunta: roja, negra, roja, roja, negra. Después correlo. Si no podés, comparalo con la tabla de abajo.

- Mi primera respuesta decía que el número final era… La tabla muestra…
- El cambio que proponía era… Ahora movería…
- La fila que cambió mi decisión fue… Si sostuve mi respuesta, cambió esta parte de mi justificación… La revisaría si…

## Presentá un bucle y su razón (10 min)

Elegí un programa de la práctica con un contador o un diccionario. Adjuntá la tabla que hiciste **antes** de correrlo, con una fila por vuelta.

- Escribí su invariante y defendelo al empezar, en cada vuelta y al salir. Si es un diccionario que empieza vacío, tiene dos partes: el valor de cada clave es la cantidad de esos elementos entre los ya recorridos, y una categoría que no es clave todavía no salió.
- Decí qué cantidad disminuye y quién la hace bajar: el `for` o una línea del cuerpo.
- Mostrá qué sale con la lista vacía y por qué es correcto o no.
- Señalá una línea que cambia un objeto por dentro o una que mueve un nombre. Si tu programa tiene las dos, marcá una de cada una.

Marcá cada decisión como **respaldada**, **contradicha** o **sin prueba suficiente**. Cerrá con un límite de lo que podés asegurar.

## Informe de verificación (8 min)

- Hice por mi cuenta… Consulté…
- Lo corrí en… con la versión de Python… Si no lo corrí, comparé con…
- Para cada resultado esperaba… Observé… Corregí… Sigue sin quedar probado…
- Si recibí ayuda, pedí… Descarté esta sugerencia porque… Comprobé lo que acepté de esta manera… No incluyas conversaciones ni datos personales.

## Para comparar después de hacer la tabla

La hoja de la pregunta previa, escrita en Python:

```python
cartas = ["roja", "negra", "roja", "roja", "negra"]
for carta in cartas:
    contador = 0
    if carta == "roja":
        contador = contador + 1
print(contador)
```

| Vuelta | `carta` | `contador` al terminar la vuelta |
| --- | --- | --- |
| 1 | `"roja"` | 1 |
| 2 | `"negra"` | 0 |
| 3 | `"roja"` | 1 |
| 4 | `"roja"` | 1 |
| 5 | `"negra"` | 0 |

Sale `0`, y hay tres rojas. Si la última carta fuera roja, saldría `1`: la hoja solo dice cómo era la última. Se arregla poniendo el contador en 0 una sola vez, antes de la primera carta. Con la pila vacía, esa versión dice 0. La original no tiene ningún contador para decir, y en Python se detiene con un `NameError`.

Plantilla, programa y criterios propios.
