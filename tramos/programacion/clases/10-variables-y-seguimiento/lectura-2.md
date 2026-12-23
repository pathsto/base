# Un nombre no es una caja

Caso ficticio. Una sala tiene 40 reservas. Alguien anota la cantidad en otro nombre antes de sumar 5.

```python
reserva = 40
copia = reserva
reserva = reserva + 5
print(copia)
```

En Python, cada valor es un **objeto** (*object*): este 40, aquel string. Una asignación no mete el objeto adentro del nombre. Hace que el nombre **se refiera** a ese objeto, como una etiqueta de la apertura.

| Después de la línea | `reserva` se refiere a | `copia` se refiere a |
| --- | --- | --- |
| 1 | un 40 | — |
| 2 | ese 40 | ese mismo 40 |
| 3 | un 45 | el 40 de antes |

La línea 2 no hace otro 40 y tampoco ata los dos nombres. Busca a qué se refiere `reserva` **en ese momento** y hace que `copia` se refiera a lo mismo. La línea 3 calcula un 45 y mueve un solo nombre: el de la izquierda. Sale `40`.

## Dónde se rompe la comparación

- **Existir.** El casillero 20 está desde antes de empezar. Un nombre no existe hasta que se le asigna algo. Si lo usás antes, Python se detiene con un `NameError`. Las mayúsculas cuentan: `copia` y `Copia` son dos nombres distintos.
- **Copiar.** En la máquina, `LDA 20` y `STA 21` dejan el número escrito dos veces, una en cada casillero. Después de `copia = reserva` hay dos nombres y un solo objeto.
- **Qué puede haber.** Un casillero guarda un número. Un nombre puede referirse a un número y más tarde a un string. Ser número o string es algo del objeto, no del nombre.

Con números y strings, si todos los nombres ya tienen algo asignado, imaginar cajas lleva a la misma salida. Esos objetos no cambian por dentro: `+` da otro resultado y deja los originales como estaban. Más adelante vas a usar valores que sí pueden cambiar por dentro, como las listas. Ahí, imaginar cajas podría hacerte predecir mal.

## Completá la razón

```python
turno = "mañana"
aviso = turno
turno = "noche"
print(aviso)
turno = 3
print(turno)
```

Dibujá en papel los nombres y los objetos después de cada línea, con una flecha de cada nombre a su objeto. Después completá:

- Después de la línea 2, `turno` y `aviso` se refieren a ____.
- La línea 3 no cambia el string `"mañana"`. Hace que ____.
- La línea 5 se cumple sin problemas, aunque `turno` se refería a un string, porque ____.

Ahora tachá la línea 1. ¿Qué pasa? Guardá tu respuesta para el chequeo.

Las reglas de Python se explican con palabras propias a partir de [Modelo de datos, sección 3.1](https://docs.python.org/es/3.14/reference/datamodel.html), y [El tutorial de Python, capítulo 3](https://docs.python.org/es/3.14/tutorial/introduction.html), de la Python Software Foundation. Solo enlace. La máquina es una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: resumen, comparación, programas, tabla y ejemplos propios.
