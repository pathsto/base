# La misma cuenta en un programa

Caso ficticio. Un gimnasio completa «Hoy entrenamos ___». Tiene seis mensajes anteriores y una regla: **lo que se entrenó ayer hoy vale 0**.

```python
ejemplos = ["piernas", "brazos", "piernas", "espalda", "piernas", "brazos"]
opciones = ["piernas", "brazos", "espalda", "abdominales"]

def contar(ejemplos, opcion):
    veces = 0
    for e in ejemplos:
        if e == opcion:
            veces = veces + 1
    return veces

def puntaje(ejemplos, ayer, opcion):
    if opcion == ayer:
        return 0
    return contar(ejemplos, opcion)

for opcion in opciones:
    print(opcion, contar(ejemplos, opcion), puntaje(ejemplos, "piernas", opcion))
```

Cada línea muestra la opción, cuántos ejemplos tiene y su puntaje. Ayer fueron piernas:

```text
piernas 3 0
brazos 2 2
espalda 1 1
abdominales 0 0
```

## Qué escribió una persona

- La lista de opciones. Una palabra que no está ahí no recibe ningún puntaje.
- La regla: el `if` de `puntaje`, con su 0.
- La manera de contar: un punto por ejemplo.

El 2 de «brazos» y el 1 de «espalda» no están escritos en ninguna parte. Salen de recorrer `ejemplos`.

## Otros ejemplos, otra tabla

Cambio solo la primera línea:

```python
ejemplos = ["abdominales", "espalda", "abdominales"]
```

Sale otra tabla:

```text
piernas 0 0
brazos 0 0
espalda 1 1
abdominales 2 2
```

No toqué ninguna función. Con otros ejemplos, el mismo programa da otros puntajes. A eso se refiere la gente cuando dice que un modelo «aprende de ejemplos»: hay una cuenta, y su resultado depende de los datos. Los modelos grandes hacen una cuenta mucho más larga que esta, y la vas a armar de a poco en este tramo.

Para corregir un número tenés que saber de cuál de los dos lugares viene. Si «espalda» sale baja porque hay pocos ejemplos, tocar la regla no arregla los datos. Si «piernas» da 0 por la regla, juntar más ejemplos no la mueve.

## Decidí antes de seguir

Volvé a los seis ejemplos del principio. Ayer fue «espalda». En tu hoja, sin correr nada:

- Escribí las cuatro líneas que salen.
- Vas a encontrar dos puntajes en 0. ¿Tienen la misma causa?
- Alguien quiere borrar la regla: «Con más ejemplos el programa se va a dar cuenta solo de no repetir». ¿Va a pasar con esta cuenta? ¿Qué dato no está en la lista?

Guardá las respuestas para el chequeo.

## Para llevarte

- Un modelo de lenguaje le da un puntaje a cada continuación posible. Elegir una es otro paso.
- La forma de la tabla dice cuánta duda hay: varias cerca, o una sola arriba.
- Un puntaje puede venir de una regla escrita por alguien, de una cuenta sobre ejemplos o de las dos cosas.
- Para saber si depende de los ejemplos, agregá ejemplos de esa opción, repetí la cuenta y mirá qué se mueve. Si queda fijo, falta averiguar si es una regla o un número copiado.

Programa, casos y tablas propios. Las salidas son de Python 3.14.3.
