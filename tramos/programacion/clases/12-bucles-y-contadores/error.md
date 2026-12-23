# Notas sobre tres bucles

Casos ficticios. El cuaderno tiene **cuatro notas equivocadas**.

**Lluvia.** Cuenta los días secos y suma los milímetros.

```python
lluvia = [12, 0, 5, 0]
secos = 0
total = 0
for milimetros in lluvia:
    total = total + milimetros
    if milimetros == 0:
        secos = secos + 1
print(secos, total)
```

**Tanque.** Saca de a tres litros mientras quede más de uno.

```python
litros = 7
while litros > 1:
    litros = litros - 3
    print(litros)
print("Fin")
```

**Mascotas.** Cuenta los turnos de una veterinaria.

```python
turnos = ["gato", "perro", "gato"]
cuenta = {}
for mascota in turnos:
    if mascota in cuenta:
        cuenta[mascota] = cuenta[mascota] + 1
    else:
        cuenta[mascota] = 1
resumen = cuenta
print(resumen)
```

- **J.** En la lluvia, cada vez que el bucle está por decidir si da otra vuelta, `total` es la suma de los milímetros ya recorridos.
- **K.** En la lluvia, si la línea 3 pasa a ser la primera del cuerpo, la salida no cambia, porque `total` sigue empezando en 0.
- **L.** En la lluvia, con la lista vacía sale `0 0`, y las líneas 5, 6 y 7 no se cumplen nunca.
- **M.** En el tanque, el número 1 sale en la pantalla, aunque con 1 litro la condición de la línea 2 sea falsa.
- **N.** En el tanque, si la línea 2 dice `while litros != 1:`, termina con cualquier número mayor que 1, porque `litros` siempre baja.
- **O.** En el tanque, si la línea 4 pierde sus cuatro espacios, salen solo `1` y `Fin`, porque el `print` queda fuera del bucle.
- **P.** En las mascotas, la primera vuelta cumple la línea 5, porque una clave nueva empieza en 0.
- **Q.** En las mascotas, si se agrega al final `print(cuenta["loro"])`, primero sale el diccionario y después el programa se detiene con un `KeyError`.
- **R.** En las mascotas, si entre las líneas 8 y 9 se agrega `cuenta["loro"] = 1`, la última línea muestra lo mismo que antes.

Anotá tu veredicto para cada nota antes de hacer las tablas. Después hacelas y comprobá en Python Tutor. Si una nota habla de un programa que podría no terminar, decidila en papel. Si no podés abrir la página, alcanza con las tablas. Para cada error, citá la vuelta, el valor o el mensaje que lo refuta y escribí una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

Los programas y las notas son propios.
