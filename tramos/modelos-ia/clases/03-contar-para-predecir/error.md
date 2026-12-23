# Notas sobre una tabla de sopa y pan

Caso ficticio. El texto tiene once palabras:

> hoy hay sopa y hoy hay pan y mañana hay sopa

Alguien armó la tabla con el programa de la clase, que agrega `<fin>` y usa estas funciones:

```python
def proporciones(fila):
    total = 0
    for siguiente in fila:
        total = total + fila[siguiente]
    resultado = {}
    for siguiente in fila:
        resultado[siguiente] = fila[siguiente] / total
    return resultado

def una_proporcion(cuentas, actual, siguiente):
    fila = cuentas[actual]
    total = 0
    for token in fila:
        total = total + fila[token]
    if siguiente in fila:
        return fila[siguiente] / total
    return 0 / total
```

Después escribió nueve notas. **Cuatro están equivocadas.**

- **J.** Las cuentas de toda la tabla suman 11, una por cada palabra del texto.
- **K.** Después de `hay`, la proporción de `pan` es 1 de 11.
- **L.** Si el primer `hoy` estuviera escrito `Hoy`, la tabla tendría ocho filas en lugar de siete, y la única sin cuentas seguiría siendo la de `<fin>`.
- **M.** Si el programa no agregara `<fin>`, la fila de `sopa` seguiría sumando 1, pero la proporción de `y` sería otra.
- **N.** Si `<fin>` no se agregara, `pan` tendría otra proporción después de `hay`.
- **O.** `una_proporcion(cuentas, "<fin>", "hoy")` devuelve `0.0`, porque ese par no apareció.
- **P.** `proporciones(cuentas["<fin>"])` devuelve `{}` y el programa sigue, porque no llega a dividir.
- **Q.** Si el primer `hoy` estuviera escrito `Hoy`, habría dos filas distintas, y en las dos `hay` tendría proporción 1.
- **R.** Las seis filas con cuentas suman 1, así que los pares quedaron bien contados.

Anotá tu veredicto para cada nota antes de armar la tabla. Después armala a mano y, si podés, comprobá con tu `pares.py`. Para cada error, citá la fila, el número o el mensaje que lo refuta y escribí una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

El texto, las funciones y las notas son propios.
