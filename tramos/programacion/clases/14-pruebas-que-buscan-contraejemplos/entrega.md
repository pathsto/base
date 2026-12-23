# El informe que firmás

## Volvé al parque (7 min)

Copiá tu respuesta previa antes de tocarla. Escribí las pruebas que elegirías ahora, con lo esperado y la frase del pedido que lo decide. Después compará con el final de esta página.

- Al principio elegí las edades… Ahora elegiría…
- Creía que para aprobar el programa hacía falta… Ahora diría que…
- La prueba que cambió mi decisión fue… Si sostuve mi respuesta, cambió esta parte de mi justificación… La revisaría si…

## Presentá tus pruebas (10 min)

Usá tus pruebas de la biblioteca, de la parte 4. Adjuntá las que escribiste **antes** del programa.

- Mostrá los dos límites del pedido y qué casos los rodean.
- Elegí una prueba. Decí qué programa equivocado descubre y qué devolvería ese programa.
- Mostrá una prueba que no descubrió nada. ¿La dejarías? ¿Por qué?
- Si alguna prueba no coincidió, contá qué decía el pedido y qué corregiste: el programa o la prueba.

Marcá cada afirmación como **contradicha por un contraejemplo**, **comprobada en estos casos** o **sin probar**. Cerrá con lo que no podés asegurar.

## Informe de verificación (8 min)

- Hice por mi cuenta… Consulté…
- Lo corrí en… con la versión de Python… Si no lo corrí, comparé con…
- Para cada prueba esperaba… porque el pedido dice… Observé… Corregí… Sigue sin quedar probado…
- Si recibí ayuda, pedí… Descarté esta sugerencia porque… Comprobé lo que acepté de esta manera… No incluyas conversaciones ni datos personales.

## Para comparar después de escribir la tuya

Este programa pasa las tres pruebas del mensaje: 8, 30 y 70 años.

```python
def entrada(edad):
    if edad < 12:
        return 500
    if edad <= 65:
        return 1000
    return 0
print(entrada(8), entrada(30), entrada(70))
print(entrada(11), entrada(12))
print(entrada(64), entrada(65), entrada(66))
```

| Edad | Frase del pedido | Esperado | Devuelve |
| --- | --- | --- | --- |
| 11 | menores de 12 | 500 | 500 |
| 12 | de 12 a 64 | 1000 | 1000 |
| 64 | de 12 a 64 | 1000 | 1000 |
| 65 | desde los 65 | 0 | 1000 |
| 66 | desde los 65 | 0 | 0 |

El contraejemplo es 65. Con cuatro edades alcanza para rodear los dos cambios: 11, 12, 64 y 65. Ningún resultado de cuatro edades permite decir «está bien para todas». Otra elección también vale si cada edad busca un error distinto y decís qué dejaste afuera.

Plantilla, programa y criterios propios.
