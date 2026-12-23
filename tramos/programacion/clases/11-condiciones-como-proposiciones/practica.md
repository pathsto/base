# De la condición ajena a la tuya

**Ayuda permitida: documentación.** Las tres lecturas y la [sección 4.1 del tutorial de Python](https://docs.python.org/es/3.14/tutorial/controlflow.html#if-statements). Las predicciones van sin ayuda. Todos los casos y sus números son ficticios. Numerá las líneas de cada programa en tu hoja, desde el 1.

**Dónde se corre.** En [Python Tutor](https://pythontutor.com/visualize.html), gratis, sin cuenta y sin instalar nada. Está en inglés.

1. Dejá Python 3.11 y escribí el programa. Después de una línea que termina con dos puntos, la página corre sola el renglón siguiente. **Antes de escribir `elif`, `else` o una línea que ya no depende de la condición, apretá una vez la tecla de borrar** para volver al margen.
2. Apretá *Visualize Execution* y avanzá con *Next*. La flecha roja marca la próxima línea: mirá a qué rama va.
3. Si hay `input`, escribí la respuesta en el recuadro y apretá *Submit*.
4. Para probar otra respuesta apretá *Edit this code*. La página guarda la anterior en *Edit user inputs*: cambiala ahí y volvé a correr.

Tu programa se envía a su servidor, así que no escribas datos personales. Si aparece un aviso que pide donaciones, cerralo y seguí.

**Si no abre**, usá la consola de [python.org/shell](https://www.python.org/shell/). Escribí las líneas en orden. Después de los dos puntos también corre sola el renglón, y aparecen tres puntos (`...`) mientras el `if` sigue abierto. Antes de escribir `elif` o `else`, apretá una vez la tecla de borrar, igual que en Python Tutor. Para cerrarlo, apretá *Enter* en un renglón vacío antes de la primera línea que ya no es de ese `if`. Ahí se cumple. Para empezar otro programa, escribí `exit()`, apretá *Enter* y recargá la página. Si solo la recargás, los nombres de antes siguen ahí. **Si no podés usar ninguna**, hacé todo en papel y compará con la solución, que trae las tablas y las salidas. Anotá que no lo corriste.

**Si Python da un `SyntaxError` o un `IndentationError`**, revisá tres cosas en la línea que marca y en la de arriba: los dos puntos, los cuatro espacios y que `elif` y `else` empiecen en la misma columna que su `if`. En Python Tutor, el mensaje sale debajo del programa.

**Antes de correr** escribí qué da cada condición, qué sale y qué te haría cambiar de idea. **Al comparar**, pará en la primera diferencia y no borres tu predicción. Cerrá cada parte con algo que tus pruebas no demuestran.

**Podés hacer la clase en dos sesiones.** Cortá al terminar la parte 2.

## 1. Predecí y corré (30 min)

Una casa de fotocopias baja el precio de cada copia si son muchas.

```python
copias = int(input("Copias: "))
if copias < 10:
    precio = 50
elif copias < 100:
    precio = 40
else:
    precio = 30
print("Total:", copias * precio)
```

Copiá la tabla y completala. Si una condición no llega a calcularse, poné «no se mira».

| Entra | `copias < 10` | `copias < 100` | `precio` | Sale |
| --- | --- | --- | --- | --- |
| 9 | ____ | ____ | ____ | ____ |
| 10 | ____ | ____ | ____ | ____ |
| 99 | ____ | ____ | ____ | ____ |
| 100 | ____ | ____ | ____ | ____ |

- Corré los cuatro casos y compará.
- El cartel del local dice: «Hasta 10 copias, 50 cada una». ¿Con qué cantidad se nota que el programa no cumple? Corregí la línea 2.
- Volvé al original. Cambiá `elif` por `if`. Predecí con qué cantidades, de 1 en adelante, cambia el total. Probá una que cambie y otra que no.
- Con ese mismo cambio, ¿qué pasa si entra 0? ¿La salida alcanza para saber si `precio` cambió?

**Para retomar:** guardá la tabla y marcá el borde que más dudaste.

## 2. Investigá una negación (30 min)

Una biblioteca presta si el carnet está vigente y no hay multas.

```python
vigente = True
multa = False
if vigente and not multa:
    print("Se presta")
else:
    print("No se presta")
```

- Armá la tabla de verdad de `vigente and not multa`, con sus cuatro filas. Corré los cuatro casos cambiando las líneas 1 y 2.
- Alguien quiere que la rama de «No se presta» vaya primero. Escribí la condición de dos maneras: una con `not` delante de un paréntesis y otra con De Morgan, sin ese paréntesis.
- Un compañero propone `not vigente and multa`. Otro, `not vigente and not multa`. Agregá una columna para cada propuesta y marcá en qué filas se equivoca cada una.
- Corré, para cada propuesta, un caso que la descarte.
- Otra biblioteca presta si la deuda es 0 y hay menos de 3 libros prestados: `deuda == 0 and libros < 3`. Escribí la condición para **no** prestar, sin `not`. Decí qué da con deuda 0 y 2 libros, y con deuda 0 y 3 libros.

**Para retomar:** guardá la tabla con todas las columnas. Si cortás acá, la próxima sesión empieza con las tiras de la parte 3.

## 3. Líneas mezcladas (30 min)

Copiá cada línea en una tira de papel, con sus espacios. Los espacios no se cambian. Ordená las tiras antes de correr nada.

**Juego A.** En un museo no pagan los menores de 6 años. De 6 a 17 pagan 700. Desde los 18, 1400. **Sobra una tira.**

```text
    tarifa = 1400
elif edad < 18:
print("Tarifa:", tarifa)
if edad < 6:
    tarifa = 700
elif edad <= 18:
edad = int(input("Edad: "))
    tarifa = 0
else:
```

**Juego B.** Una tienda descuenta 500 si la compra llega a 4000. El envío cuesta 300, pero es gratis si el total **ya descontado** llega a 5000. Se usan todas.

```text
    envio = 0
if total >= 4000:
print("A pagar:", total + envio)
envio = 300
if total >= 5000:
total = int(input("Compra: "))
    total = total - 500
```

- Escribí tu orden de cada juego. Predecí qué sale en el A con 5, 6, 17 y 18, y en el B con 3999, 4000, 5000 y 5500. Después corré.
- En el juego A, ¿qué tira sobra? ¿Qué edades cobran mal si la usás en lugar de la otra?
- En el juego B, poné el bloque del envío antes que el del descuento. ¿Con qué compras, contadas en pesos enteros, cambia lo que sale?
- En el juego B hay dos `if` y no un `elif`. ¿Qué se rompería con `elif`?
- Decí si cada juego admite un solo orden. Si admite más, escribilos todos y explicá qué tira se puede mover y por qué.

**Para retomar:** pegá o copiá los órdenes que sirvieron.

## 4. Modificá y creá (40 min)

A un juego de plaza se sube midiendo de 100 a 140 centímetros, los dos incluidos. Son números inventados: no sirven como regla de seguridad.

```python
altura = int(input("Altura: "))
if altura >= 100 and altura <= 140:
    print("Sube")
else:
    print("No sube")
```

- Reescribilo para que la primera rama sea la de «No sube», sin usar `not`. Predecí y corré 99, 100, 140 y 141.
- Alguien lo hizo con `altura < 100 and altura > 140`. ¿Con qué alturas dice «No sube»?
- Ahora quien mide menos de 100 puede subir con un adulto. El máximo de 140 sigue valiendo para todos. Agregá después de la línea 1 `adulto = input("¿Con adulto? (si/no): ")`, donde se contesta `si`, sin tilde, o `no`. Cambiá la condición del programa original. Probá 90 con `si`, 90 con `no`, 120 con `no`, 150 con `si` y 150 con `no`.

**Creá una variante.** El cartel de un parque muestra **un solo** aviso:

- `Cerrado`, con viento de 60 o más.
- `Con cuidado`, si no está cerrado y pasa al menos una de estas dos cosas: el viento es de 40 o más, o llueve.
- `Abierto`, en los demás casos.

El programa recibe el viento, un número entero, y después si llueve, con `si` o `no`.

- Escribí el plan en palabras y el programa.
- Elegí al menos seis pruebas. Tienen que pasar por todas las ramas y por los dos bordes del viento, con el valor justo y el de al lado. Al menos una tiene que dar otro aviso solo porque llueve. Predecí todas antes de correr.
- Explicá por qué no puede salir más de un aviso ni quedar el cartel vacío.

**Para retomar:** guardá tu programa y sus pruebas. Usá una hoja limpia para el último encargo.

## 5. La mesa reservada (20 min)

Un comedor toma reservas de 2 a 8 personas, los dos números incluidos. Los lunes no toma ninguna. Quien atiende escribe siempre números enteros, y el día va de 1, lunes, a 7, domingo.

```python
personas = int(input("Personas: "))
dia = int(input("Día: "))
if personas < 2 and personas > 8 or dia == 1:
    print("Sin reserva")
else:
    print("Reserva")
```

El informe dice: «Lo probé un martes con 2, con 5 y con 8, y un lunes con 4. Las cuatro salidas dieron bien. Pasé por las dos ramas y por los dos bordes. Queda aprobado para cualquier grupo y cualquier día».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

**Para retomar:** guardá el dictamen antes de abrir las soluciones. Dejá escrito qué esperás que la solución confirme o contradiga.

Los programas, datos y encargos son propios. De Python Tutor, de Philip Guo, solo se describe el uso.
