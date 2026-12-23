# Medir el parecido, paso a paso

Ya tenés una lista de números por palabra. Falta un número que diga cuánto se parecen dos listas. Se arma en tres pasos: multiplicar y sumar, sacar los largos y dividir.

Caso ficticio, con cuentas inventadas y solo tres columnas:

| | taza | cuchara | llave |
| --- | --- | --- | --- |
| `té` | 2 | 1 | 0 |
| `café` | 4 | 2 | 0 |
| `candado` | 0 | 1 | 3 |

## Paso 1: multiplicar posición por posición y sumar

`té` y `candado`: 2 × 0 + 1 × 1 + 0 × 3 = 1.

`té` y `café`: 2 × 4 + 1 × 2 + 0 × 0 = 10.

El resultado se llama **producto** (*dot product*). Suma mucho cuando las dos palabras tienen cuentas altas en las mismas columnas. Una columna con 0 en cualquiera de las dos no aporta nada.

Solo con esto no alcanza. `café` y `candado` da 4 × 0 + 2 × 1 + 0 × 3 = 2, el doble que `té` y `candado`. Pero `café` tiene las mismas proporciones que `té`: dos tazas por cada cuchara. La diferencia es que apareció más.

## Paso 2: el largo de cada vector

Para sacar del medio cuánto apareció cada palabra, se divide por el **largo** del vector (*length*): cada número por sí mismo, se suma, y al total se le saca la raíz cuadrada.

La **raíz cuadrada** de un número es el número positivo que, multiplicado por sí mismo, da ese número. La de 9 es 3, porque 3 × 3 = 9. La de 5 está entre 2 y 3: cerca de 2,2361. En Python:

```python
import math
print(math.sqrt(9))
print(round(math.sqrt(5), 4))
```

Sale `3.0` y `2.2361`. `import math` trae las funciones de matemática y `round(..., 4)` deja cuatro decimales.

| | Cada número por sí mismo | Suma | Largo |
| --- | --- | --- | --- |
| `té` | 4 + 1 + 0 | 5 | 2,2361 |
| `café` | 16 + 4 + 0 | 20 | 4,4721 |
| `candado` | 0 + 1 + 9 | 10 | 3,1623 |

No es el `len` de Python: `len` cuenta posiciones y daría 3 para las tres.

## Paso 3: dividir

El **parecido** es el producto dividido por los dos largos multiplicados. En otros textos se llama **similitud coseno** (*cosine similarity*).

- `té` y `café`: 10 / (2,2361 × 4,4721) = 1,00.
- `té` y `candado`: 1 / (2,2361 × 3,1623) = 0,14.
- `café` y `candado`: 2 / (4,4721 × 3,1623) = 0,14.

Ahora `té` y `café` tienen el mismo parecido con `candado`. Los largos van con cuatro decimales y el resultado con dos. Una diferencia en el último vale.

Con cuentas, que nunca son negativas, el parecido va de 0 a 1:

- **1**: las mismas proporciones en todas las columnas, aunque una palabra tenga más cuentas.
- **0**: ninguna columna en común.

## El vector que es todo cero

La nota `silencio` tiene una sola palabra. No hay vecinas, su vector es todo 0 y su largo también. Dividir por 0 no se puede: Python se detiene con `ZeroDivisionError`.

No conviene anotar 0 en su lugar. Un 0 dice «las comparé y no comparten vecinas». Acá no hubo nada que comparar. Nuestro programa devuelve `None`, el valor que Python usa para «no hay dato».

## Completá la cuenta

Volvé a `gata` y `perra`, con las ocho columnas de la lectura anterior:

```text
gata   [3, 0, 1, 0, 0, 1, 0, 0]
perra  [3, 0, 1, 0, 0, 0, 1, 1]
```

- Producto: 3 × 3 + 1 × 1 = ____. Las otras columnas dan 0 porque ____.
- Largo de `gata`: raíz de 11, cerca de 3,3166. Largo de `perra`: raíz de ____, cerca de 3,4641.
- Parecido: ____ / (3,3166 × 3,4641) = 0,87.

La fórmula, y por qué el producto solo favorece a las palabras frecuentes, se explican con palabras propias a partir de Jurafsky y Martin, [Speech and Language Processing, capítulo 5, sección 5.4](https://web.stanford.edu/~jurafsky/slp3/5.pdf), en inglés. Solo enlace. Las cuentas son propias.
