# La decisión que defendés

## Volvé a las tres reglas (7 min)

Copiá tu respuesta previa antes de tocarla. Escribí las tres reglas como un programa con `if`, `elif` y `else`. Predecí qué sale con 9, con 4 y con 3, y correlo. Si no podés, comparalo con el final de esta página.

- Mi primera respuesta decía que con 9 salía… El programa muestra…
- Creía que las reglas se leían… Ahora diría que…
- La prueba que cambió mi decisión fue… Si sostuve mi respuesta, cambió esta parte de mi justificación… La revisaría si…

## Presentá un programa y una negación (10 min)

Elegí un programa de la práctica que hayas escrito o corregido. Adjuntá las predicciones que hiciste **antes** de correrlo.

- Marcá los bordes. Para cada uno, mostrá qué sale con el valor justo y con el de al lado, y qué palabra del pedido lo decide.
- Elegí una condición con `and` o con `or` y escribí su negación. Mostrá la tabla de cuatro filas y la fila que descarta una negación equivocada.
- Decí si dos ramas de tu programa pueden cumplirse en la misma corrida y qué lo impide o lo permite.

Marcá cada decisión como **respaldada**, **contradicha** o **sin prueba suficiente**. Cerrá con un límite de lo que podés asegurar.

## Informe de verificación (8 min)

- Hice por mi cuenta… Consulté…
- Lo corrí en… con la versión de Python… Si no lo corrí, comparé con…
- Para cada resultado esperaba… Observé… Corregí… Sigue sin quedar probado…
- Si recibí ayuda, pedí… Descarté esta sugerencia porque… Comprobé lo que acepté de esta manera… No incluyas conversaciones ni datos personales.

## Para comparar después de probar las tres reglas

```python
nota = 9
if nota >= 4:
    print("Aprobado")
elif nota >= 9:
    print("Sobresaliente")
else:
    print("A recuperar")
```

| `nota` | `nota >= 4` | `nota >= 9` | Sale |
| --- | --- | --- | --- |
| 9 | `True` | no se mira | `Aprobado` |
| 4 | `True` | no se mira | `Aprobado` |
| 3 | `False` | `False` | `A recuperar` |

`Sobresaliente` no sale con ninguna nota. A la segunda regla se llega solo con menos de 4. Quien esperaba `Sobresaliente` con 9 eligió la regla que mejor describe la nota, pero gana la primera que se cumple. Para que salga, la regla del 9 tiene que ir antes que la del 4. Con ese cambio, 9 da `Sobresaliente` y 4 sigue dando `Aprobado`.

Plantilla, programa y criterios propios.
