# Notas sobre tres programas

Casos ficticios. El cuaderno tiene **cuatro notas equivocadas**.

**Horno.** Dice cuántos minutos va un pan según su peso.

```python
def minutos(kilos):
    if kilos > 2:
        return 90
    return 60
    print("Listo")
print(minutos(2))
```

**Kermés.** Suma las fichas de cada puesto.

```python
def sumar(fichas):
    total = 0
    for f in fichas:
        total = total + f
    print(total)
total = 10
resultado = sumar([5, 5, 2])
print(total, resultado)
```

**Marcador.** Agrega 5 puntos y duplica.

```python
def bono(puntos):
    puntos = puntos + 5
    return puntos
def final(puntos):
    return bono(puntos) * 2
puntos = 10
print(final(puntos))
print(puntos)
```

- **J.** En el horno, `Listo` no sale con ningún peso, porque los dos caminos devuelven algo antes de llegar a esa línea.
- **K.** En el horno, `minutos(3)` devuelve 60, porque la línea 4 está fuera del `if` y se cumple siempre.
- **L.** En la kermés, lo primero que sale es `12`, y lo muestra la función.
- **M.** En la kermés, el `total` de la línea 6 no se mezcla con la suma: la función usa otro nombre que se escribe igual.
- **N.** En la kermés, `resultado` se refiere al 12 que calculó la función.
- **O.** En la kermés, si la línea 5 dijera `return total`, saldría una sola línea: `10 12`.
- **P.** En el marcador, la última salida es `15`, porque la línea 2 le suma 5 a `puntos`.
- **Q.** En el marcador, si se define `final` antes que `bono`, el programa se detiene con un `NameError`.
- **R.** En el marcador, `bono` se puede probar sola con cualquier número, aunque `final` todavía no esté escrita.

Anotá tu veredicto para cada nota antes de hacer las tablas. Después hacelas y comprobá en Python Tutor. Si no lo podés abrir, alcanza con las tablas. Para cada error, citá la línea y el valor que lo refutan, y escribí una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

Los programas y las notas son propios.
