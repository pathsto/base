# Qué dice una prueba y qué no

Caso ficticio. Un museo pide: **«Cada persona paga 50. En los grupos de 20 personas o más, cada una paga 40»**. Alguien manda esta función y escribe: «La probé y anda».

```python
def total(personas):
    if personas > 20:
        return personas * 40
    return personas * 50
print(total(5), 250)
print(total(30), 1200)
```

Repaso breve de la clase 13: `def` define la función, `total(5)` la llama con `personas` en 5 y `return` devuelve el resultado. Cada `print` muestra dos números: lo que devuelve la función y lo que tiene que dar. Salen `250 250` y `1200 1200`.

## Una prueba tiene dos partes

Una **prueba** (*test*) es un dato de entrada y el resultado **esperado** (*expected result*). El esperado tiene dos reglas:

- **Se escribe antes de correr.**
- **Sale del pedido**, con una cuenta hecha a mano. No sale del programa.

Si corrés `total(20)`, ves `1000` y anotás «esperado: 1000», la prueba pasa. Pero solo comprobaste que el programa hace lo que hace. El pedido dice 20 o más: 20 × 40 = 800.

También podés leer el código y anotar qué va a devolver. Eso es una **predicción**. Son dos columnas distintas. Si ya no coinciden en el papel, encontraste algo antes de correr.

| Personas | Esperado, según el pedido | Predicción, según el código | Devuelve |
| --- | --- | --- | --- |
| 5 | 250 | 250 | 250 |
| 30 | 1200 | 1200 | 1200 |
| 20 | 800 | 1000 | 1000 |

## Uno alcanza para decir que no

«Esta función hace lo pedido con cualquier grupo» habla de todos los grupos. Un caso en el que no lo hace es un **contraejemplo** (*counterexample*), y con uno solo la frase es falsa. Acá es el grupo de 20. No importa cuántas pruebas hayan pasado antes.

## Muchos no alcanzan para decir que sí

Las pruebas con 5 y con 30 son verdaderas y no muestran la falla. Que pasen dice algo chico y cierto: con 5 y con 30 devuelve lo pedido. De los otros grupos no dice nada. Edsger Dijkstra lo explicó en 1972: probar sirve para mostrar que hay errores, no para mostrar que no los hay.

Hay una excepción: cuando probaste **todos** los casos que existen. En la clase 11, una condición con dos partes tenía cuatro filas, y las cuatro eran todo. Con cantidades de personas eso no se puede.

## Buscá lo que contradice

En Pensamiento crítico se trabaja una costumbre: tendemos a buscar lo que confirma lo que ya creemos. Se llama **sesgo de confirmación** (*confirmation bias*). No hace falta haber hecho ese tramo. Con un programa pasa igual: es fácil probar los casos en los que esperás que ande.

Cambiá la pregunta. En lugar de «¿con qué anda?», preguntate: **«Si estuviera mal, ¿dónde se notaría?»**.

> **Fuente:** la definición de contraejemplo es una adaptación de colaboradores de Wikipedia, [Contraejemplo](https://es.wikipedia.org/w/index.php?title=Contraejemplo&oldid=142996638), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), y la del sesgo, de [Sesgo de confirmación](https://es.wikipedia.org/w/index.php?title=Sesgo_de_confirmaci%C3%B3n&oldid=175511618), con la misma licencia. La definición de prueba, con el resultado que pide la especificación, y la idea de buscar que el programa falle adaptan [Reading 3: Testing](https://web.mit.edu/6.031/www/sp22/classes/03-testing/), del curso 6.031 del MIT, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, programa, tabla y ejemplos propios. La idea de Dijkstra está contada con palabras propias a partir de [The Humble Programmer](https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/EWD340.html), en inglés. Solo enlace.
