# Cuaderno de depuración

Casos ficticios. El cuaderno tiene **cuatro notas equivocadas**. Los tres programas tienen un bug cada uno, y ese no es el error que buscás: se juzga lo que dice cada nota.

**Canoas.** Pedido: «Cada hora de canoa cuesta 500. Cada chaleco suma 100. El seguro suma 300, una sola vez». `canoas(2, 3)` tiene que dar 1600 y da 1900.

```python
def canoas(horas, chalecos):
    monto = horas * 500
    monto = monto + chalecos * 100
    return monto + horas * 300
```

**Pasos.** Pedido: «Recibís los pasos de cada día, en orden. Devolvé cuántas veces un día superó al anterior. El primer día no tiene anterior». `mejoras([300, 200, 400])` tiene que dar 1 y da 2.

```python
def mejoras(pasos):
    anterior = 0
    veces = 0
    for dia in pasos:
        if dia > anterior:
            veces = veces + 1
        anterior = dia
    return veces
```

**Reparto.** Pedido: «Los paquetes de más de 20 kilos no viajan. Cobrá 10 por cada kilo de los que viajan». `cobro([20, 5, 30])` tiene que dar 250 y da 50.

```python
def aceptados(pesos):
    van = []
    for peso in pesos:
        if peso < 20:
            van.append(peso)
    return van
def kilos(van):
    total = 0
    for peso in van:
        total = total + peso
    return total
def cobro(pesos):
    van = aceptados(pesos)
    return kilos(van) * 10
```

- **J.** En las canoas, un `print` entre las líneas 2 y 3 muestra `1000` cuando se corre `canoas(2, 3)`. Con ese caso, queda descartado que la falla nazca en la línea 2.
- **K.** En las canoas, si se agrega `- 300` al final de la línea 4, `canoas(2, 3)` da 1600. El bug queda corregido.
- **L.** En las canoas, una persona corrige la línea 4 con `return monto + 300`. Otra deja ahí `return monto` y escribe `monto = 300 + horas * 500` en la línea 2. Las dos correcciones cumplen el pedido.
- **M.** En los pasos, la lista `[300]` alcanza para ver la falla: se espera 0 y devuelve 1.
- **N.** En los pasos, con `[300, 200, 400]`, al terminar la vuelta 2 se ve `veces` en 1 y se esperaba 0. La falla nace en la vuelta 2.
- **O.** En los pasos, con `[0, 500]` el programa devuelve 1, que es lo esperado. Por eso, esa lista sola no sirve para encontrar el bug.
- **P.** En el reparto, `kilos([20, 5])` devuelve 25. Con esa lista la función hace lo que tiene que hacer, así que conviene mirar qué lista recibe cuando la llama `cobro`.
- **Q.** En el reparto, con `[20, 5, 30]`, antes de la línea 11 se ve `total` en 5 y se esperaba 25. La falla nace en `kilos`.
- **R.** En el reparto, `cobro([10, 5, 30])` da 150, lo esperado. Eso descarta que la falla nazca en `aceptados`.

Anotá tu veredicto para cada nota antes de correr nada. Después comprobá en Python Tutor, agregando el `print` o el cambio que dice la nota. Si no lo podés abrir, seguí las llamadas con lápiz. Para cada error, escribí el valor o la prueba que lo refuta y una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

Los programas y las notas son propios.
