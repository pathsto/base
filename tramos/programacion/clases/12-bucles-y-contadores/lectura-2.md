# Por qué termina y por qué le creés

Caso ficticio. Un sensor anota temperaturas. Este programa cuenta las que llegan a 30.

```python
temperaturas = [28, 31, 30]
altas = 0
for grados in temperaturas:
    if grados >= 30:
        altas = altas + 1
print("Altas:", altas)
```

Sale `Altas: 2`. Para confiar en ese 2 con cualquier lista, hacen falta las dos preguntas que hiciste con las cartas tapadas en la clase 7: qué sigue siendo cierto y qué disminuye.

## Qué sigue siendo cierto

Un **invariante** es una frase que vale cada vez que el bucle está por decidir si da otra vuelta. Con las cartas era «la buscada no está entre las destapadas». Acá es:

> `altas` es la cantidad de temperaturas de 30 o más **entre las ya recorridas**.

| Ya recorridas | Quedan | `altas` |
| --- | --- | --- |
| ninguna | 3 | 0 |
| 28 | 2 | 0 |
| 28, 31 | 1 | 1 |
| 28, 31, 30 | 0 | 2 |

Se defiende en tres pasos:

1. **Al empezar.** No se recorrió ninguna, y entre ninguna hay 0. Por eso el contador empieza en 0 y no en 1.
2. **En cada vuelta.** Si la nueva llega a 30, se suma 1. Si no, queda igual. La frase vale otra vez, con una temperatura más.
3. **Al salir.** Las ya recorridas son todas. La frase pasa a decir lo que se quería saber.

Con el contador adentro del bucle se rompe el paso 2: cada vuelta borra lo que se sabía de las anteriores.

## Qué disminuye

Las temperaturas que quedan bajan de a una y no pueden ser menos de cero. En un `for` sobre una lista que no cambia, de eso se ocupa Python: toma el elemento siguiente en cada vuelta y sale cuando no hay más. No hay ninguna línea tuya que lo haga, así que tampoco te la podés olvidar. El bucle termina solo, siempre que cada vuelta termine.

Hay otra forma de repetir donde eso queda a tu cargo. `while` quiere decir «mientras». Antes de cada vuelta mira la condición, y si es falsa, sale:

```python
tapadas = 3
while tapadas > 0:
    print("Quedan", tapadas)
    tapadas = tapadas - 1
print("Fin")
```

Salen `Quedan 3`, `Quedan 2`, `Quedan 1` y `Fin`. Lo que disminuye es `tapadas`, y baja por la línea 4. Sin esa línea, la condición sería siempre verdadera y el bucle no terminaría nunca. En esta clase, `while` se usa solo para mirar eso. Para recorrer una lista va `for`.

La condición «una lista que no cambia» importa. Si el cuerpo le agrega o le saca elementos a la lista que se está recorriendo, se pueden saltear elementos o no terminar. No lo hagas.

## La lista vacía: completá la razón

Cambiá la línea 1 del primer programa por `temperaturas = []`. Copiá en tu hoja y completá:

- El cuerpo del bucle se cumple ____ veces, porque ____.
- Sale ____. Es correcto, porque ____.
- Si además la línea 2 estuviera adentro del bucle, al llegar a la línea 6 `altas` ____.
- Si al final agregás `print("Última:", grados)`, con la lista original sale ____. Con la vacía pasa que ____, porque ____.

Guardá tus respuestas para el chequeo.

Las reglas de Python se explican con palabras propias a partir de [Sentencias compuestas, secciones 8.2 y 8.3](https://docs.python.org/es/3.14/reference/compound_stmts.html#the-while-statement), y [El tutorial de Python, sección 4.2](https://docs.python.org/es/3.14/tutorial/controlflow.html#for-statements), de la Python Software Foundation. Solo enlace. La definición de invariante adapta [Loop invariant](https://en.wikipedia.org/w/index.php?title=Loop_invariant&oldid=1374771716), introducción, y la cantidad que disminuye, [Loop variant](https://en.wikipedia.org/w/index.php?title=Loop_variant&oldid=1348317423), introducción, de colaboradores de Wikipedia, en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: traducción, resumen, programas, tabla y ejemplos propios.
