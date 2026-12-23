# Del conteo ajeno al tuyo

**Ayuda permitida: documentación.** Las tres lecturas y el tutorial de Python, secciones [4.2](https://docs.python.org/es/3.14/tutorial/controlflow.html#for-statements) y [5.5](https://docs.python.org/es/3.14/tutorial/datastructures.html#dictionaries). Las predicciones van sin ayuda. Todos los casos son ficticios. Numerá las líneas de cada programa en tu hoja, desde el 1.

**Dónde se corre.** En [Python Tutor](https://pythontutor.com/visualize.html), gratis, sin cuenta y sin instalar nada. Está en inglés.

1. Dejá Python 3.11 y escribí el programa. Después de los dos puntos, la página corre sola el renglón siguiente. **Cada vez que apretás la tecla de borrar en un renglón vacío, volvés cuatro espacios.** Para pasar de una línea con ocho espacios al margen, apretala dos veces.
2. Destildá *show strings and numbers as objects*. Las listas y los diccionarios se siguen viendo con flechas, y el dibujo queda más claro.
3. Apretá *Visualize Execution* y avanzá con *Next*. Mirá cómo la flecha roja vuelve a la línea del `for`. Si la salida no entra en su recuadro, agrandalo desde la esquina.
4. Si el programa se detiene con un error, la página abre en ese paso: apretá *First* y avanzá desde ahí. Para cambiar algo, apretá *Edit this code*.

Tu programa se envía a su servidor, así que no escribas datos personales. Si aparece un aviso que pide donaciones, cerralo y seguí.

**Si no abre**, usá la consola de [python.org/shell](https://www.python.org/shell/). También corre sola el renglón y muestra tres puntos (`...`) mientras el bucle sigue abierto. La tecla de borrar vuelve de a cuatro espacios. Al terminar el cuerpo, apretá *Enter* en un renglón vacío: ahí se cumple el bucle entero. Después escribí lo que va al margen. Para empezar otro programa, escribí `exit()`, apretá *Enter* y recargá la página. Si solo la recargás, los nombres de antes siguen ahí. **Si no podés usar ninguna**, hacé todo en papel y compará con la solución, que trae las tablas y las salidas. Anotá que no lo corriste.

**Si Python da un `IndentationError` o un `SyntaxError`**, revisá los dos puntos y contá los espacios de la línea que marca y de la de arriba. **Si un programa no termina**, en la consola apretá Ctrl+C. En esta práctica, los que no terminan se deciden en papel.

**Antes de correr** escribí la tabla, qué sale y qué te haría cambiar de idea. **Al comparar**, pará en la primera diferencia y no borres tu predicción. Cerrá cada parte con algo que tus pruebas no demuestran.

**Podés hacer la clase en dos sesiones.** Cortá al terminar la parte 2.

## 1. Predecí y corré (30 min)

Una biblioteca anota cuántos libros prestó cada día. El programa lo escribió otra persona.

```python
prestamos = [4, 0, 7, 2, 0]
dias = 0
libros = 0
for cantidad in prestamos:
    dias = dias + 1
    libros = libros + cantidad
print("Días:", dias)
print("Libros:", libros)
```

Copiá la tabla y completala, con una fila por vuelta.

| Vuelta | `cantidad` | `dias` | `libros` |
| --- | --- | --- | --- |
| antes del bucle | — | 0 | 0 |
| 1 | ____ | ____ | ____ |

- Corré el programa y compará al final de cada vuelta. ¿Cuál de las dos variables es un contador? ¿Qué junta la otra?
- Pasá la línea 3 adentro del bucle, como primera línea del cuerpo. Predecí las dos salidas y corré.
- Con ese mismo cambio, inventá una lista de cinco días, con al menos un número distinto de 0, en la que la falla no se note.
- Volvé al original. Agregales cuatro espacios adelante a las líneas 7 y 8. Predecí cuántos renglones salen y cuáles son los dos últimos.
- Volvé al original. Cambiá la lista por `[]`. Predecí qué sale en el original y qué sale si la línea 3 está adentro del bucle.

**Para retomar:** guardá la tabla y marcá la predicción que más dudaste.

## 2. Investigá por qué funciona (30 min)

Un vivero cuenta las plantas que miden 20 centímetros o más.

```python
alturas = [12, 25, 20, 9]
altas = 0
for altura in alturas:
    if altura >= 20:
        altas = altas + 1
print("Altas:", altas)
```

- Hacé la tabla con tres columnas: ya recorridas, cuántas quedan y `altas`. Una fila antes de empezar y una después de cada vuelta. Corré y compará.
- Escribí el invariante y defendelo en tres pasos: al empezar, en cada vuelta y al salir.
- Alguien propone otras dos frases. **Frase 1:** «`altas` es la cantidad de vueltas que ya se dieron». **Frase 2:** «`altas` no es mayor que la cantidad de plantas ya recorridas». Para cada una, decí si vale en todas las filas y si alcanza para asegurar el resultado final.
- ¿Qué cantidad disminuye? ¿Qué línea del programa la hace bajar?

Ahora mirá este otro. **No lo corras todavía.**

```python
litros = 6
while litros != 0:
    litros = litros - 2
print("Vacío")
```

- Hacé la tabla con 6. ¿Termina? Hacela con 5 hasta que puedas decidir.
- `litros` baja en cada vuelta en los dos casos. ¿Por qué eso no alcanza para asegurar que termina?
- ¿Con qué números enteros en la línea 1 termina? Cambiá solo la condición para que termine con cualquier número entero.
- Corré el original con 6 y tu versión con 5.

**Para retomar:** guardá el invariante y la lista de números que terminan. Si cortás acá, la próxima sesión empieza con las tiras de la parte 3.

## 3. Líneas mezcladas (30 min)

Copiá cada línea en una tira de papel, con sus espacios. Los espacios no se cambian. Ordená las tiras antes de correr nada.

**Juego A.** Una feria cuenta cuántas ventas llegaron a 1000 y cuántas hubo en total. Tiene que salir `Grandes: 2 de 4`. **Sobra una tira.**

```text
    if monto >= 1000:
print("Grandes:", grandes, "de", total)
    grandes = 0
total = 0
        grandes = grandes + 1
ventas = [300, 1500, 1000, 40]
    total = total + 1
grandes = 0
for monto in ventas:
```

**Juego B.** Un bar cuenta cuántas veces se pidió cada bebida. Tiene que salir `{'té': 2, 'café': 1}`. Se usan todas.

```text
    else:
cuenta = {}
        cuenta[pedido] = 1
for pedido in pedidos:
print(cuenta)
        cuenta[pedido] = cuenta[pedido] + 1
pedidos = ["té", "café", "té"]
    if pedido in cuenta:
```

- Escribí tu orden de cada juego y su tabla, con una fila por vuelta. Después correlo.
- En el juego A, ¿qué tira sobra? Predecí qué sale si la usás, como primera línea del cuerpo, además de todas las otras.
- En el juego A hay varios órdenes que cumplen. ¿Qué tiras se pueden mover, y entre qué lugares? Contá cuántos órdenes hay sin escribirlos todos.
- En el juego B, intercambiá las dos tiras que tienen ocho espacios. Predecí en qué vuelta se detiene y con qué error.
- ¿Cuántos órdenes admite el juego B? Explicá por qué.

**Para retomar:** pegá o copiá un orden que sirvió de cada juego.

## 4. Modificá y creá (40 min)

Un barrio vota dónde hacer una fiesta. Este programa cuenta los votos.

```python
votos = ["plaza", "río", "plaza", "museo", "plaza"]
total = 0
for voto in votos:
    total = total + 1
print("Votos:", total)
```

- **Primer cambio.** Que cuente solo los votos de `"plaza"`. Predecí, corré y probá también con una lista donde nadie vote la plaza.
- **Segundo cambio.** Que cuente los votos de **cada** lugar con un diccionario que empieza vacío. Hacé la tabla y corré. Probá también con la lista vacía.
- A ese segundo programa agregale al final `print("Club:", cuenta["club"])`. Predecí qué llega a salir y cómo termina.
- El barrio pide que se vean también los lugares sin votos: los posibles son plaza, río, museo y club. ¿Qué línea cambiarías? ¿Qué pasa ahora si aparece un voto para `"bar"`?
- Volvé al segundo programa. Entre las líneas 1 y 2 agregá `borrador = votos` y después `borrador.append("río")`. Predecí la salida y dibujá las flechas. ¿Cuántas listas hay?

**Creá una variante.** Un ropero comunitario recibe prendas y anota el talle de cada una. Solo clasifica los talles S, M y L. El programa tiene que mostrar:

- cuántas prendas hay de cada uno de esos tres talles, **también si hay 0**;
- cuántas prendas son de cualquier otro talle, en un solo número.

Con `talles = ["M", "S", "XL", "M", "S", "M"]` tiene que salir:

```text
{'S': 2, 'M': 3, 'L': 0}
Otras: 1
```

- Escribí el plan en palabras, el programa y su tabla.
- Probalo con esa lista, con la lista vacía y con una elegida por vos que tenga alguna L y dos talles distintos que no sean S, M ni L. Predecí antes de correr.
- Escribí un invariante que relacione los tres valores, `otras` y las prendas ya recorridas.

**Para retomar:** guardá tu programa y sus tres pruebas. Usá una hoja limpia para el último encargo.

## 5. El cierre del almacén (20 min)

Un almacén quiere un papel con lo que había al abrir y lo que quedó al cerrar.

```python
stock = {"pan": 9, "leche": 4}
apertura = stock
ventas = ["pan", "leche", "pan"]
for producto in ventas:
    stock[producto] = stock[producto] - 1
print("Al abrir:", apertura)
print("Al cerrar:", stock)
```

El informe dice: «Lo probé con la lista de ventas vacía y los dos renglones dieron bien. Con las tres ventas de arriba, el cierre dio 7 panes y 3 leches, que es correcto. El bucle termina, porque la lista de ventas no cambia. No hay `KeyError`, porque los dos productos están en el diccionario. Queda aprobado para cualquier día».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

**Para retomar:** guardá el dictamen antes de abrir las soluciones. Dejá escrito qué esperás que la solución confirme o contradiga.

Los programas, datos y encargos son propios. De Python Tutor, de Philip Guo, solo se describe el uso.
