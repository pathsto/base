# Las notas del taller

**Ayuda permitida: sin ayuda.** Caso ficticio.

Un taller de cerámica tiene un lector de tarjetas en la puerta. Pide: **«Cada persona pasa su tarjeta al entrar y al salir. Recibís los pases en orden, con el taller vacío al empezar. Devolvé cuántas personas quedan adentro según esos pases»**.

```python
def adentro(pases):
    esta = {}
    cuantas = 0
    for p in pases:
        if p in esta and esta[p]:
            esta[p] = False
            cuantas = cuantas - 1
        else:
            esta[p] = True
            cuantas = cuantas + 1
    return cuantas
```

En la línea 5, si `p` no está en el diccionario, Python no calcula la segunda parte del `and`. Por eso no hay `KeyError`.

El lunes, los pases fueron `["Ana", "Leo", "Tina", "Leo", "Ana"]`. A la noche, quien cierra contó 2 personas en el taller.

Sol revisó la función y dejó nueve notas. **Tres están equivocadas.**

- **J.** Al terminar cada vuelta, `cuantas` es la cantidad de personas que tienen `True` en `esta`.
- **K.** Si la lista tiene una cantidad impar de pases, queda por lo menos una persona adentro.
- **L.** La función devuelve 1 con los pases del lunes y quien cierra contó 2, así que no cumple el pedido.
- **M.** Si la línea 5 dijera solo `if p in esta:`, con los pases del lunes saldría lo mismo que ahora.
- **N.** No se puede asegurar que el bucle termine, porque `cuantas` a veces sube y a veces baja.
- **O.** Si la lista tiene una cantidad par de pases, la cantidad de personas que quedan adentro es par.
- **P.** Con los pases del lunes no alcanza para saber por qué quien cierra contó una persona más.
- **Q.** Con el cambio de la nota M saldría lo mismo para cualquier lista: nadie sale sin haber entrado.
- **R.** Con el doble de pases, el bucle da el doble de vueltas, sin importar cuánta gente haya.

Anotá tu veredicto para cada nota antes de hacer ninguna tabla. Después comprobá con lápiz o en Python Tutor. Para cada error, mostrá **la lista, la frase del pedido o la cantidad que lo refuta**, y escribí una nota que sí firmarías. Para cada acierto, decí qué lo respalda. Antes de abrir la solución, marcá cuál te hizo dudar más.

> **Fuente:** que `and` no calcula la segunda parte cuando la primera es falsa está en la [referencia de Python, sección 6.11](https://docs.python.org/es/3.14/reference/expressions.html#boolean-operations). Solo enlace. El programa y las notas son propios.
