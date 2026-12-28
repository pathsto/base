# Un contador por categoría

Caso ficticio. En una bolsa hay fichas de colores y nadie sabe de antemano cuáles. Hace falta un contador por color. Un **diccionario** (*dictionary*, de tipo `dict`) guarda pares: una **clave** (*key*) y su **valor** (*value*). Acá la clave es el color y el valor, cuántas fichas van.

```python
fichas = ["rojo", "azul", "rojo"]
cuenta = {}
for color in fichas:
    if color in cuenta:
        cuenta[color] = cuenta[color] + 1
    else:
        cuenta[color] = 1
print(cuenta)
```

- `{}` es un diccionario vacío. Va antes del bucle, por la misma razón que el 0.
- `cuenta[color]` es el valor de esa clave. Si a la clave le asignás algo, se crea o se pisa.
- `color in cuenta`, después de un `if`, pregunta si la clave está. No es el `in` del `for`.

| Vuelta | `color` | ¿Está? | `cuenta` al terminar la vuelta |
| --- | --- | --- | --- |
| antes del bucle | — | | `{}` |
| 1 | `"rojo"` | no | `{'rojo': 1}` |
| 2 | `"azul"` | no | `{'rojo': 1, 'azul': 1}` |
| 3 | `"rojo"` | sí | `{'rojo': 2, 'azul': 1}` |

Python muestra los strings de un diccionario o de una lista con comillas simples. Las claves salen en el orden en que se crearon.

El invariante tiene dos partes: el valor de cada clave es la cantidad de esas fichas entre las ya recorridas, y un color que no es clave todavía no salió. Antes de empezar vale, porque no hay claves y no salió ninguno.

## La clave que no está

Una clave que no está no vale 0: no existe. `print(cuenta["verde"])` detiene el programa con `KeyError: 'verde'`. Lo mismo pasa con `cuenta[color] + 1` la primera vez que aparece un color. Por eso está el `if`.

Si conocés todas las categorías, podés empezar con `cuenta = {"rojo": 0, "azul": 0, "verde": 0}`. Entonces las que no aparecen se muestran con 0. Quedan afuera otras maneras de resolverlo, y también borrar claves o recorrer un diccionario.

## Decidí antes de probar

Caso ficticio. En una votación solo valen `"sí"`, `"no"` y `"blanco"`.

```python
votos = ["sí", "no", "sí"]
cuenta = {"sí": 0, "no": 0, "blanco": 0}
for voto in votos:
    cuenta[voto] = cuenta[voto] + 1
print(cuenta)
```

Escribí qué sale. Después decidí qué pasa si alguien anota `"nulo"` en la lista, y si preferís eso o que el programa cree la clave. Guardá tu decisión para el chequeo.

## Dos nombres, una lista

En la clase 10 quedó un aviso: hay valores que cambian por dentro, y ahí pensar en cajas hace predecir mal. Las listas y los diccionarios son así. `append` agrega un elemento al final de una lista. Va en un renglón propio, sin `=`: no da una lista nueva.

```python
invitados = ["Ana", "Luz"]
copia = invitados
copia.append("Teo")
print(invitados)
copia = ["Sol"]
print(invitados)
```

Sale dos veces `['Ana', 'Luz', 'Teo']`.

- La línea 2 no hace otra lista. Los dos nombres se refieren a la misma.
- La línea 3 no mueve ninguna flecha. Cambia la lista por dentro, y el cambio se ve por los dos nombres.
- La línea 5 sí mueve una flecha, la de `copia`. La lista de antes queda como estaba.

`cuenta[color] = 1` es como la línea 3: cambia el diccionario por dentro. `menores = menores + 1` es como la 5: el nombre pasa a otro número. Preguntate siempre cuál de las dos cosas hace la línea.

## Para llevarte

- El contador empieza en 0 antes de su bucle y dice cuántos hubo entre los elementos ya recorridos. Al salir, son todos.
- Un `for` sobre una lista que no cambia da una vuelta por elemento y sale. Con la lista vacía no da ninguna.
- Antes de sumar en un diccionario, la clave tiene que existir.
- Dos nombres pueden referirse a una misma lista. Si cambia por dentro, se ve por los dos.
- Un caso permitido que hace falsa una frase sobre todos los casos se llama **contraejemplo** (*counterexample*). Alcanza con uno.

Las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, sección 5.5](https://docs.python.org/es/3.14/tutorial/datastructures.html#dictionaries) y [sección 3.1.3](https://docs.python.org/es/3.14/tutorial/introduction.html#lists), de la Python Software Foundation. Solo enlace. Los programas, la tabla y los ejemplos son propios.
