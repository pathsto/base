# Notas sobre tres funciones

Casos ficticios. El cuaderno tiene **cuatro notas equivocadas**.

**Ascensor.** Pedido: «Sube con 6 personas como máximo».

```python
def sube(personas):
    return personas < 6
```

**Caja.** Pedido: «Sumá todos los importes de la lista. Las devoluciones vienen con signo menos y también se suman».

```python
def caja(importes):
    total = 0
    for importe in importes:
        if importe > 0:
            total = total + importe
    return total
```

**Turnos.** Pedido: «Devolvé `True` si una misma persona aparece dos veces seguidas. Si no, `False`».

```python
def repite(turnos):
    anterior = None
    for persona in turnos:
        if persona == anterior:
            return True
        anterior = persona
    return False
```

- **J.** En el ascensor, con 5 y con 7 personas devuelve lo que se pide. El 6 está en el medio, así que también queda cubierto.
- **K.** En el ascensor, si la línea 2 dijera `personas <= 7`, una prueba con 6 pasaría y no mostraría que hay un error.
- **L.** En el ascensor, con `sube(6)` alcanza para decir que la función no cumple, aunque pasen otras veinte pruebas.
- **M.** En la caja, la prueba con la lista vacía pasa. Por sí sola no muestra ninguna falla.
- **N.** En la caja, hay contraejemplos de un solo importe.
- **O.** En la caja, para la lista `[100, -30]` hay que anotar 100 como esperado.
- **P.** En los turnos, `["Ana", "Ana"]` y `["Luz", "Ana", "Ana"]` dan `True`. Una función que siempre devuelve `True` también pasa esas dos pruebas.
- **Q.** En los turnos, `["Ana", "Luz", "Ana"]` es un contraejemplo: Ana está dos veces y la función devuelve `False`.
- **R.** En los turnos, si la última línea fuera `return None`, la prueba con la lista vacía seguiría pasando.

Anotá tu veredicto para cada nota antes de correr nada. Después comprobá en Python Tutor. Si no lo podés abrir, seguí las llamadas con lápiz. Para cada error, citá la frase del pedido o la llamada que lo refuta, y escribí una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

Los programas y las notas son propios.
