# Notas sobre tres decisiones

Casos ficticios. El cuaderno tiene **cuatro notas equivocadas**.

**Cinta.** Elige la caja de un paquete según su peso.

```python
peso = int(input("Peso: "))
if peso >= 10:
    caja = "mediana"
elif peso >= 20:
    caja = "grande"
else:
    caja = "chica"
print(caja)
```

**Riego.** Riega si la tierra está seca y es de noche.

```python
seca = False
noche = True
if seca and noche:
    print("Regar")
else:
    print("Esperar")
```

**Cupón.** Descuenta 200 con los cupones 5 y 8.

```python
cupon = int(input("Cupón: "))
precio = 1000
if cupon == 5 or 8:
    precio = precio - 200
if precio < 1000:
    print("Con descuento")
print(precio)
```

- **J.** En la cinta, con un paquete de 10 justo sale `mediana`, porque el borde está incluido en la línea 2.
- **K.** En la cinta, con un paquete de 25 sale `grande`, porque 25 también cumple la línea 4.
- **L.** En el riego, si la línea 3 dijera `or` en lugar de `and`, la salida cambiaría en dos de los cuatro casos.
- **M.** En el cupón, con 8 salen `Con descuento` y `800`. Esa prueba sola no muestra ninguna falla.
- **N.** En el riego, `Esperar` sale solo cuando la tierra no está seca y no es de noche.
- **O.** En la cinta, no hay ningún peso con el que salga `grande`, aunque la palabra esté escrita en el programa.
- **P.** En el cupón, con 3 sale solo `1000`, porque 3 no es ni 5 ni 8.
- **Q.** En el riego, si la línea 3 dijera `if not seca or not noche:` y se intercambiaran los dos textos, saldría lo mismo en los cuatro casos.
- **R.** En el cupón, si la línea 5 dijera `elif`, con 8 saldría lo mismo que ahora.

Anotá tu veredicto para cada nota antes de hacer las tablas. Después hacelas y comprobá en Python Tutor. Si no lo podés abrir, alcanza con las tablas. Para cada error, citá la condición y el valor que lo refutan, y escribí una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

Los programas y las notas son propios.
