# Elegir los casos

No se puede probar todo. Conviene elegir pocos casos que puedan salir mal por razones distintas.

## El límite y a cada lado

Vuelve el museo, que cobra 40 por persona desde 20. Estas tres versiones cambian una sola condición, y las tres están mal. En negrita, lo que no coincide con el pedido.

| Personas | Esperado | `personas > 20` | `personas >= 19` | `personas == 20` |
| --- | --- | --- | --- | --- |
| 5 | 250 | 250 | 250 | 250 |
| 19 | 950 | 950 | **760** | 950 |
| 20 | 800 | **1000** | 800 | 800 |
| 21 | 840 | 840 | 840 | **1050** |

El **límite** (*boundary*) es el valor donde el pedido cambia de regla. Se prueba ese valor y el que está pegado de cada lado. Entre 19, 20 y 21 aparecen las tres fallas, y ninguno de los tres casos alcanza solo. El 5 está lejos del cambio y no muestra ninguna.

## Los casos raros de una lista

Caso ficticio. Una biblioteca anota el número de socio en cada visita y pide: **«Decime cuántas personas distintas vinieron»**. Un asistente sugiere:

```python
def distintas(visitas):
    cuantas = 0
    anterior = None
    for socio in visitas:
        if socio != anterior:
            cuantas = cuantas + 1
        anterior = socio
    return cuantas
```

La sugerencia puede venir de una persona o de un asistente. Se trata igual: con el pedido al lado y pruebas propias. Una explicación segura no es una prueba.

| Tipo de caso | Lista | Esperado | Devuelve |
| --- | --- | --- | --- |
| Típico | `[7, 9, 4]` | 3 | 3 |
| Vacío | `[]` | 0 | 0 |
| Uno solo | `[7]` | 1 | 1 |
| Repetidos juntos | `[7, 7, 9]` | 2 | 2 |
| Repetidos separados | `[7, 9, 7]` | 2 | **3** |

El último es un contraejemplo. El socio 7 vino dos veces, con otro en el medio, y se contó dos veces. Fijate que «probé con repetidos» no alcanzaba: había dos maneras de repetir.

## El caso que separa

Esa última lista no salió de la suerte. Salió de estas preguntas:

1. **¿Qué programa equivocado sería fácil de escribir?** Uno que solo compara con la visita anterior.
2. **¿Con qué entrada daría algo distinto del correcto?** Con un repetido que no esté al lado.

Si el programa correcto y el equivocado dan lo mismo con una entrada, esa prueba no ayuda a decidir entre los dos. Leer el código sirve para la primera pregunta. El esperado sigue saliendo del pedido.

## Completá la razón

Caso ficticio. Una escuela pide: **«Decime si todas las notas son 6 o más»**. Alguien sugiere:

```python
def todas_bien(notas):
    for nota in notas:
        if nota >= 6:
            return True
    return False
```

Copiá en tu hoja y completá:

- Con `[8, 7]` se espera ____ y devuelve ____. Con `[3, 4]` se espera ____ y devuelve ____.
- El programa equivocado que sospecho mira ____ en lugar de ____.
- Con la lista ____ se espera ____ y devuelve ____, así que es un contraejemplo.
- Con `[]` el pedido dice ____. Por eso anotaría ____.

Guardá tus respuestas para el chequeo.

> **Fuente:** elegir casos distintos entre sí, incluir los límites, el vacío y los repetidos, y mirar el código para sumar casos adaptan [Reading 3: Testing](https://web.mit.edu/6.031/www/sp22/classes/03-testing/), del curso 6.031 del MIT, en inglés. El valor límite y el de cada lado adaptan [Boundary-value analysis](https://en.wikipedia.org/w/index.php?title=Boundary-value_analysis&oldid=1359209013), de colaboradores de Wikipedia, en inglés. Los dos, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, programas, tablas, las dos preguntas y ejemplos propios.
