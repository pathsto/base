# La división que defendés

## Volvé a las camisetas (7 min)

Copiá tu respuesta previa antes de tocarla. Escribí las funciones que usarías ahora: qué recibe y qué devuelve cada una. Predecí cuánto se cobra por 9, 10 y 12 camisetas. Después compará con el final de esta página.

- Al principio repartí la cuenta entre… Ahora la partiría en…
- Creía que para comprobar una parte hacía falta… Ahora diría que…
- La prueba que cambió mi decisión fue… Si sostuve mi respuesta, cambió esta parte de mi justificación… La revisaría si…

## Presentá tu división (10 min)

Usá tu programa de la rifa. Adjuntá el plan y las predicciones que hiciste **antes** de correrlo.

- Mostrá las flechas: qué función llama a cuál y qué necesita cada una.
- Elegí una función. Mostrá las pruebas que le hiciste sola y qué parte del pedido decide su borde.
- Mostrá una prueba de la unión y decí qué falla podría encontrar que las pruebas por separado no encuentran.
- Nombrá una función que decidiste **no** separar, o una que juntaste, y por qué.

Marcá cada decisión como **respaldada**, **contradicha** o **sin prueba suficiente**. Cerrá con un límite de lo que podés asegurar.

## Informe de verificación (8 min)

- Hice por mi cuenta… Consulté…
- Lo corrí en… con la versión de Python… Si no lo corrí, comparé con…
- Para cada resultado esperaba… Observé… Corregí… Sigue sin quedar probado…
- Si recibí ayuda, pedí… Descarté esta sugerencia porque… Comprobé lo que acepté de esta manera… No incluyas conversaciones ni datos personales.

## Para comparar después de escribir la tuya

```python
def camisetas(cantidad):
    total = cantidad * 3000
    if cantidad >= 10:
        return total - 5000
    return total
def envio(total):
    if total >= 30000:
        return 0
    return 2000
def a_cobrar(cantidad):
    total = camisetas(cantidad)
    return total + envio(total)
print(a_cobrar(9), a_cobrar(10), a_cobrar(12))
```

| Cantidad | `camisetas` | `envio` | Se cobra |
| --- | --- | --- | --- |
| 9 | 27000 | 2000 | 29000 |
| 10 | 25000 | 2000 | 27000 |
| 12 | 31000 | 0 | 31000 |

`envio` recibe el total ya descontado y no necesita saber cuántas camisetas son. Se prueba sola con 29999 y con 30000. Una división distinta también vale si da los mismos tres precios, cada parte recibe todo lo que usa y cada una se puede probar sin las demás o después de las que necesita. Si tu parte del envío recibe la cantidad, tiene que averiguar el total por su cuenta: funciona, pero depende de más cosas.

Plantilla, programa y criterios propios.
