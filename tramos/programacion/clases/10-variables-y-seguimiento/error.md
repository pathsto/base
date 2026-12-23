# Notas sobre tres programas

Casos ficticios. El cuaderno tiene **cuatro notas equivocadas**.

**Pileta.** Anota el cupo y los lugares libres.

```python
cupo = 50
libres = cupo
cupo = cupo + 20
libres = libres - 15
print(cupo, libres)
```

**Cartel.** Arma el cartel de un departamento.

```python
piso = "4"
puerta = 4
print(piso, puerta)
piso = piso + "B"
print(piso)
```

**Balanza.** Suma los 2 kilos de la caja. Alguien escribe `30`, salvo que la nota diga otra cosa.

```python
lectura = input("Kilos: ")
peso = int(lectura)
print("Lectura:", lectura)
peso = peso + 2
print("Con caja:", peso)
```

- **J.** En la pileta, después de la línea 2, `cupo` y `libres` se refieren al mismo 50.
- **K.** En el cartel, la línea 3 muestra `4 4`. Con esa salida sola no se sabe cuál de los dos es un string.
- **L.** En la balanza, después de la línea 2, `lectura` y `peso` se refieren a un número.
- **M.** En la pileta sale `70 55`, porque la línea 3 también le suma 20 a `libres`.
- **N.** En el cartel, si la línea 4 dice `piso = piso + puerta`, la línea 5 muestra `44`.
- **O.** En la balanza, si se escribe `30 kg`, no llega a salir «Lectura: 30 kg», porque el programa se detiene en la línea 2.
- **P.** En la pileta, si se intercambian las líneas 3 y 4, la salida no cambia.
- **Q.** En el cartel, agregar al final `piso = 7` detiene el programa, porque `piso` ya era un string.
- **R.** En la pileta, si se intercambian las líneas 2 y 3, sale `70 55`, porque `libres` toma el cupo más tarde.

Anotá tu veredicto para cada nota antes de hacer las tablas. Después hacelas y comprobá en Python Tutor. Si no lo podés abrir, alcanza con las tablas. Para cada error, citá la fila, la flecha o el mensaje que lo refuta y escribí una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

Los programas y las notas son propios.
