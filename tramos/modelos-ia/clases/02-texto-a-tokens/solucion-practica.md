# Qué unió cada paso

Los textos son inventados. Las salidas son de ejecutar cada programa con Python 3.14.3. Con 3.11.11 salió lo mismo.

## 1. Cuatro uniones a mano

Son 19 caracteres, contando los dos espacios. Las cuentas del comienzo:

| Par | Veces | Par | Veces | Par | Veces |
| --- | --- | --- | --- | --- | --- |
| `o`+`r` | 4 | `e`+`r` | 2 | `t`+`e` | 1 |
| `r`+`r` | 3 | `r`+`_` | 2 | `_`+`h` | 1 |
| `r`+`o` | 3 | `_`+`t` | 1 | `h`+`o` | 1 |

La suma es 18, los 19 pedazos menos uno.

| Unión | Par elegido | Su cuenta | ¿Hubo empate? | Cómo queda | Pedazos |
| --- | --- | --- | --- | --- | --- |
| 1 | `o`+`r` | 4 | no | `e r r or _ t e r r or _ h or r or` | 15 |
| 2 | `r`+`or` | 3 | no | `e r ror _ t e r ror _ h or ror` | 12 |
| 3 | `e`+`r` | 2 | sí, con `r`+`ror` y `ror`+`_` | `er ror _ t er ror _ h or ror` | 10 |
| 4 | `er`+`ror` | 2 | sí, con `ror`+`_` | `error _ t error _ h or ror` | 8 |

Al pegar los pedazos vuelve `error terror horror`.

En la unión 1 hay cuatro `o`+`r`, porque `horror` tiene dos. La cuenta que suele fallar es esa.

**`territorial`** queda en 9 tokens: `t er r i t or i a l`. Se usaron `o`+`r` y `e`+`r`. No se usaron `r`+`or`, porque la `or` viene después de una `t`, ni `er`+`ror`, porque no hay ningún `ror`.

**Admite una unión más.** El único par repetido es `error`+`_`, con 2. Quedan 6 pedazos: `error_ t error_ h or ror`. Ahí ningún par aparece dos veces.

No demuestra: que `error` sea un token por ser una palabra. Es un token porque sus letras se repetían juntas. `ror` también lo es.

## 2. Tres huecos

```python
        cuentas[actual][siguiente] = cuentas[actual][siguiente] + 1   # hueco 1
```

```python
        if cuenta > mayor:   # hueco 2
```

```python
            i = i + 2   # hueco 3
```

Vale cualquier forma que haga lo mismo, como `mayor < cuenta`.

- **Hueco 1.** Si ponés solo `1`, sale `{'a': {'a': 1, 'b': 1}}`: cada vuelta borra lo contado.
- **Hueco 2.** Con `cuenta >= mayor` gana el **último** de los empatados. `banana bandana` da bien igual, porque ahí no hay empate. `cacao cocoa` da `['c', 'o']` en lugar de `['c', 'a']`, y `mar` da `['a', 'r']`, un par que aparece una sola vez.
- **Hueco 3.** Con `i + 1`, el pedazo de la derecha se usa dos veces: la primera comprobación da `['aa', 'aa', 'a', 'b']`, que pegado tiene una `a` de más.

**Todo junto.**

1. Sale `[['o', 'r'], ['r', 'or'], ['e', 'r'], ['er', 'ror']]`, la lista hecha a mano.
2. Son 5 uniones, no 50. La quinta es `['error', ' ']`. Después `elegir_par` devuelve `[]` y `aprender` termina.
3. Sale `['t', 'er', 'r', 'i', 't', 'or', 'i', 'a', 'l']`.
4. Una versión posible:

```python
def mostrar_repetidos(cuentas):
    for actual in cuentas:
        for siguiente in cuentas[actual]:
            if cuentas[actual][siguiente] >= 2:
                print(actual, siguiente, cuentas[actual][siguiente])

```

Salen cinco renglones: `e r 2`, `r r 3`, `r o 3`, `r` con el espacio 2 y `o r 4`. En el del espacio se ven tres espacios seguidos, porque `print` agrega uno a cada lado. Los renglones van agrupados por la primera clave: por eso `o r`, que tiene la cuenta más alta, sale último.

No demuestra: que el programa ande con cualquier texto. Son pocas pruebas, elegidas para que cada hueco mal puesto se note.

## 3. Ida y vuelta

```python
def vuelve(texto, uniones):
    return juntar(tokenizar(texto, uniones)) == texto

```

También vale un `if` que devuelva `True` o `False`.

| Texto | Programa sano | Con `i + 1` |
| --- | --- | --- |
| `error terror horror` | `True` | `False` |
| `¿Qué? ¡Ñandú!  20 °C` | `True` | `True` |
| `Terror, error...` | `True` | `False` |
| el vacío | `True` | `True` |

**Por qué vuelve siempre.** Al terminar cada vuelta de `unir`, si pego los pedazos de `nuevas` obtengo el pedazo de texto ya recorrido, o sea, lo que hay antes de la posición `i`. Al empezar no se recorrió nada y `nuevas` está vacía. En cada vuelta se agregan uno o dos pedazos en orden, e `i` avanza esa misma cantidad. Al salir se recorrió todo. Como cada unión conserva el texto, veinte uniones también.

**Los textos que no sirven.** El segundo tiene tildes, signos y espacios dobles, y aun así no encuentra la falla. No contiene ninguno de los pares aprendidos: `unir` nunca entra en la rama rota. Tampoco sirve el vacío, donde el `while` no da ninguna vuelta. Que un texto sea raro no alcanza. Tiene que pasar por la línea que querés probar.

No demuestra: que los tokens sean los correctos. Un `tokenizar` que no une nada también devuelve `True` con los cuatro.

## 4. La misma frase en dos idiomas

| Uniones aprendidas con | `el perro y la puerta` | `the dog and the door` |
| --- | --- | --- |
| ninguna | 20 | 20 |
| `muestra_es` | 8 | 20 |
| `muestra_en` | 19 | 8 |
| las dos juntas | 16 | 15 |

Con `muestra_es`, la primera queda `['e', 'l perro', ' ', 'y la ', 'pu', 'er', 't', 'a']`. Con `muestra_en`, la segunda queda `['the ', 'do', 'g', ' and', ' the ', 'd', 'oo', 'r']`. En el 19 hay un solo ahorro, ` l`, que venía de `looks`.

**Las dos primeras uniones, para quien trabajó en papel.** En `muestra_es`: `a`+`_`, con 15, y `l`+`a_`, con 6. En `muestra_en`: `t`+`h`, con 8, y `th`+`e`, también con 8.

**El barco.** `un barco sale temprano` ocupa 22 tokens, uno por carácter. Está en castellano y las uniones también salieron de un texto en castellano, pero no comparte con él ninguno de los pares unidos. Lo que ahorra es parecerse a la muestra. El idioma ayuda solo en la medida en que trae pares repetidos.

Con la receta y el partido pasa lo mismo: se espera que la receta ocupe menos, porque comparte más pares con la muestra. Es una predicción, no una garantía: si el partido ocupara lo mismo o menos, habría que mirar qué pares comparte.

**Las dos muestras juntas.** Las 20 uniones se reparten entre los dos idiomas, así que cada frase aprovecha menos. Si juntás las muestras al revés, `muestra_en + " " + muestra_es`, dan 16 y 11: cambia el par que aparece primero en cada empate.

**Una conclusión posible.** «Con la misma cantidad de caracteres, cada frase ocupó 8 tokens cuando las uniones venían de su propia muestra y 19 o 20 cuando venían de la otra. Con dos muestras de dos oraciones y dos frases elegidas para parecerse a ellas, esto no dice cuánto ocupa cada idioma en un tokenizer real ni que uno sea más difícil».

No cumple «el castellano necesita más tokens que el inglés», ni al revés: la tabla tiene una fila que refuta cada una.

## 5. Un token menos

No firmaría el informe como está. El texto **no** siempre vuelve. `té  verde` entra con 9 caracteres y vuelve `té verde`, con 8. El ejemplo que muestra el ahorro ya es el contraejemplo.

El ahorro no sale de unir mejor. Sale de borrar. El texto se pierde en `partir_b`, antes de que `unir` y `juntar` hagan nada, así que no haberlas tocado no protege. Ninguno de los tres mensajes tiene dos espacios juntos: no pasan por el caso que cambió.

Con programas de Python es peor. `    return 2` vuelve como ` return 2`. Los espacios del comienzo deciden qué líneas dependen de cuáles: si una línea con ocho y otra con cuatro quedan las dos con uno, el programa cambia o deja de correr.

Se puede firmar cualquiera de estas dos, u otra que diga lo mismo:

- «Rechazada. Con `té  verde` el texto no vuelve, y se prometió que volvía».
- «Autorizada solo para mensajes donde el negocio acepte, por escrito, que no se recupera el texto exacto. No para programas».

No cumple autorizarla porque «un espacio no cambia nada»: con los programas, cambia. Tampoco rechazarla porque ahorra poco: esa objeción es válida, pero no encuentra la falla.

No demuestra: cuánto ahorraría en los mensajes reales. Nadie contó cuántos traen espacios repetidos.

Los programas, los textos y los dictámenes son propios.
