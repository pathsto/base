# Una vuelta por elemento

Caso ficticio. Un club tiene anotadas cuatro edades y quiere saber cuántas son de menores de 18.

```python
edades = [15, 40, 12, 18]
menores = 0
for edad in edades:
    if edad < 18:
        menores = menores + 1
print("Menores:", menores)
```

## La lista

`[15, 40, 12, 18]` es una **lista** (*list*): varios valores en orden, entre corchetes y separados por comas. Cada valor es un **elemento**. Un mismo elemento puede aparecer dos veces. `[]` es la lista vacía.

## El bucle

`for edad in edades:` quiere decir «por cada elemento de `edades`, llamalo `edad` y cumplí lo que está corrido abajo». Eso es un **bucle** (*loop*) y cada repetición es una **vuelta**.

- Python toma los elementos en orden, uno por vuelta. En cada una, `edad` pasa a referirse al que sigue.
- Las líneas corridas cuatro espacios o más son **el cuerpo** del bucle. Python pasa por ellas en cada vuelta.
- La primera línea que vuelve al margen ya no se repite. Se cumple una vez, al terminar.

Ese corrimiento se llama **sangría** (*indentation*). En Python decide qué se repite.

## Un if adentro del bucle

El `if` es el de la clase 11: calcula la condición y cumple su rama si da `True`. Lo nuevo es que ahora está en el cuerpo del bucle, así que la pregunta se hace en cada vuelta, con la `edad` de esa vuelta. La línea 5 tiene ocho espacios porque depende del `for` y también del `if`. Acá no hace falta un `else`: si la condición da `False`, no hay nada que hacer.

## El contador

`menores` es un **contador** (*counter*): una variable que empieza en 0 y suma 1 cada vez que aparece lo que se busca. Una fila por vuelta:

| Vuelta | `edad` | `edad < 18` | `menores` al terminar la vuelta |
| --- | --- | --- | --- |
| antes del bucle | — | | 0 |
| 1 | 15 | `True` | 1 |
| 2 | 40 | `False` | 1 |
| 3 | 12 | `True` | 2 |
| 4 | 18 | `False` | 2 |

Después sale `Menores: 2`.

Si en lugar de sumar 1 se suma el elemento, la variable junta un total: `suma = suma + edad`. También empieza en 0.

## Dos líneas que no van en cualquier lugar

**La línea 2 va antes del bucle.** Si la ponés adentro, como primera línea de cada vuelta, el contador vuelve a 0 con cada edad y se pierde lo contado. Al final sale `Menores: 0`, porque 18 no es menor que 18. Python no avisa: el programa corre.

**La línea 6 va al margen.** Con cuatro espacios pasa a ser parte del cuerpo y sale una vez por vuelta: `Menores: 1`, `Menores: 1`, `Menores: 2` y `Menores: 2`. El último renglón es correcto. Los otros son cuentas a medio hacer.

## Qué queda afuera

Las listas permiten más cosas: pedir un elemento por su posición, borrar, ordenar. Para contar no hacen falta. Tampoco hace falta que todos los elementos sean del mismo tipo, aunque acá siempre lo son.

Las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, sección 3.1.3](https://docs.python.org/es/3.14/tutorial/introduction.html#lists) y [sección 4.2](https://docs.python.org/es/3.14/tutorial/controlflow.html#for-statements), de la Python Software Foundation. Solo enlace. El programa, la tabla y el ejemplo son propios.
