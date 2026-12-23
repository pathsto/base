# Unir condiciones y negarlas

Caso ficticio. Una sala de ensayo se presta a quien es socio **y** tiene la cuota al día. En el programa, `socio` y `cuota` son dos nombres que se refieren a `True` o a `False`.

- `socio and cuota` da `True` solo si las dos son verdaderas.
- `socio or cuota` da `True` si al menos una es verdadera. También vale con las dos.
- `not socio` da el valor contrario.

Cuando no hay paréntesis, Python agrupa primero las comparaciones, después `not`, después `and` y al final `or`. Por eso `not socio and cuota` se lee `(not socio) and cuota` y niega solo a `socio`. Si dudás, poné paréntesis.

## ¿Cuándo no se presta?

Mucha gente contesta: «cuando no es socio y no tiene la cuota al día». Con dos condiciones hay cuatro casos. Los ponemos todos en una **tabla de verdad**: una fila por caso y una columna por condición.

| `socio` | `cuota` | `not (socio and cuota)` | `not socio or not cuota` | `not socio and not cuota` |
| --- | --- | --- | --- | --- |
| `True` | `True` | `False` | `False` | `False` |
| `True` | `False` | `True` | `True` | `False` |
| `False` | `True` | `True` | `True` | `False` |
| `False` | `False` | `True` | `True` | `True` |

La tercera columna es la negación correcta: da vuelta el resultado de `socio and cuota`. No se presta en tres casos. La última columna, que es la respuesta de mucha gente, encuentra uno solo.

La cuarta coincide con la tercera en las cuatro filas. Es una de las dos **leyes de De Morgan**:

- `not (a and b)` da lo mismo que `not a or not b`.
- `not (a or b)` da lo mismo que `not a and not b`.

Al negar, cada parte se da vuelta y además `and` pasa a `or`, o `or` pasa a `and`. Este programa muestra la primera fila: `False False False`. Cambiando las líneas 1 y 2 salen las otras tres.

```python
socio = True
cuota = True
print(not (socio and cuota), not socio or not cuota, not socio and not cuota)
```

Con dos condiciones, las cuatro filas son todos los casos que hay. Por eso acá probar alcanza. Las tablas se arman paso a paso en la clase 1 de Lógica, con V y F en lugar de `True` y `False`.

## Negar una comparación

Lo contrario de «más de 300» no es «menos de 300». Es «300 o menos». El borde cambia de lado.

- `not (x > 300)` es `x <= 300`, y `not (x < 300)` es `x >= 300`.
- `not (x == 300)` es `x != 300`.

## Cada lado, entero

En castellano decimos «el mes es 1 o 2». Pero `mes == 1 or 2` no dice eso. A la izquierda del `or` está `mes == 1`. A la derecha está el 2, solo. Donde va una condición, Python toma el 0 como falso y cualquier otro número como verdadero. Así, el lado derecho siempre vale como verdadero y la condición se cumple con cualquier mes. Si la mostrás con `print` y el mes no es 1, sale `2` y no `True`: cuenta como verdadero, pero sigue siendo un 2. En las versiones que probamos no aparece ningún aviso. Lo correcto es repetir la comparación: `mes == 1 or mes == 2`.

## Decidí antes de probar

Caso ficticio. La ventana de un invernadero queda cerrada de 18 a 25 grados, los dos incluidos. En cualquier otro caso se abre. Escribí la condición para **abrirla**, sin usar `not`. Anotá qué da con 17, 18, 25 y 26. Guardala para el chequeo.

## Para llevarte

- Una condición es una proposición: da `True` o `False` con los valores de ese momento.
- El borde decide entre `>` y `>=`. Buscalo en el pedido y probá ese valor justo.
- Con `if` y `elif` gana la primera que se cumple. Con dos `if`, se miran las dos.
- Al negar «a y b» queda «no a, o no b». La tabla de cuatro filas lo comprueba.

Las reglas de Python se explican con palabras propias a partir de [Expresiones, secciones 6.11 y 6.17](https://docs.python.org/es/3.14/reference/expressions.html#boolean-operations), de la Python Software Foundation. Solo enlace. Las leyes son una adaptación de colaboradores de Wikipedia, [Leyes de De Morgan](https://es.wikipedia.org/w/index.php?title=Leyes_de_De_Morgan&oldid=171562783) y [De Morgan's laws](https://en.wikipedia.org/w/index.php?title=De_Morgan%27s_laws&oldid=1389812199), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: resumen, escritura con operadores de Python, tabla, programa y ejemplos propios.
