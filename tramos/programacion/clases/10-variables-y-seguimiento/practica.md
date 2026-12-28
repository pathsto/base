# De la predicción a tu programa

**Ayuda permitida: documentación.** Las cuatro lecturas y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/introduction.html). Las predicciones van sin ayuda. Todos los casos son ficticios. Numerá las líneas de cada programa en tu hoja, desde el 1.

**Dónde se corre.** En [Python Tutor](https://pythontutor.com/visualize.html), una página gratuita que muestra el programa paso a paso. No pide cuenta ni instalar nada. Está en inglés.

1. En *Write code in* dejá Python 3.11. Escribí el programa sin espacios al principio de las líneas.
2. Fijate que *show strings and numbers as objects* quede tildada, para ver las flechas. La página suele recordarla.
3. Apretá *Visualize Execution*. Cada *Next* cumple una línea. La flecha verde marca la que se acaba de cumplir y la roja, la próxima. Si el programa se detiene con un error, la página abre en ese paso y *Next* queda apagado: apretá *First* y avanzá desde ahí. Si es un `SyntaxError`, no hay pasos y el mensaje sale debajo del programa.
4. Si el programa tiene `input`, al llegar a esa línea aparece un recuadro. Escribí la respuesta y apretá *Submit*. La pregunta y tu respuesta también quedan en la salida.
5. Para cambiar algo o probar otra respuesta, apretá *Edit this code*.

La página tiene publicidad y a veces abre un aviso que pide donaciones: cerralo y seguí. Tu programa se envía a su servidor, así que no escribas datos personales.

**Si no abre**, usá la consola de [python.org/shell](https://www.python.org/shell/), que tampoco pide cuenta. Escribí una línea, apretá *Enter* y recién después la siguiente. No muestra flechas. Si una línea da un error, pará ahí: un programa entero no seguiría. El número de línea de ese mensaje no es el de tu hoja. Si aparecen tres puntos (`...`), la línea quedó sin terminar: apretá Ctrl+C y escribila de nuevo. Para empezar otro programa, escribí `exit()`, apretá *Enter* y recargá la página. Si solo la recargás, los nombres de antes siguen ahí. **Si no podés usar ninguna de las dos**, hacé todo en papel y compará con la solución, que trae las tablas y las salidas. Anotá que no lo corriste.

**Antes de correr** escribí la tabla completa, lo que esperás que salga y qué te haría cambiar de idea. **Al comparar**, pará en la primera diferencia, escribí qué habías entendido y no borres tu predicción. Cerrá cada parte con algo que tus pruebas no demuestran.

**Podés hacer la clase en dos sesiones.** Cortá al terminar la parte 2.

## 1. Predecí y corré (35 min)

Una imprenta anota sus hojas. El programa lo escribió otra persona.

```python
hojas = 120
usadas = 35
quedan = hojas - usadas
print("Quedan", quedan)
usadas = usadas + 50
print("Quedan", quedan)
quedan = hojas - usadas
print("Quedan", quedan)
```

Copiá la tabla, completá los espacios y seguí hasta la línea 8.

| Línea | `hojas` | `usadas` | `quedan` | Sale |
| --- | --- | --- | --- | --- |
| 1 | 120 | — | — | |
| 2 | 120 | ____ | — | |
| 3 | 120 | 35 | ____ | |
| 4 | 120 | 35 | ____ | ____ |

- Corré el programa y compará después de cada *Next*. Si dos flechas llegan al mismo número, no alcanza para decir que un nombre sigue al otro: mirá qué pasa en las líneas que siguen.
- Quien lo escribió esperaba ver 85, 35 y 35. ¿Qué creyó sobre la línea 5? Mové una sola línea para que salga eso.
- Volvé al programa original. En la línea 4, sacale las comillas a `"Quedan"`. Predecí qué pasa y qué llega a salir. Después comprobalo.

**Para retomar:** guardá la tabla y marcá la fila que más dudaste.

## 2. Investigá qué cambia (30 min)

```python
inicio = 8
fin = inicio
inicio = inicio + 4
fin = fin + inicio
inicio = "cerrado"
print(inicio, fin)
```

- Dibujá los nombres, los objetos y las flechas después de cada línea, de la 1 a la 5. Escribí qué sale.
- Corré el programa y compará cada dibujo con el de Python Tutor. No importa en qué lugar aparece cada objeto. Importa a cuál llega cada flecha.
- Después de la línea 2, ¿cuántos objetos 8 hay? ¿Cuántos 8 habría en la máquina si hicieras `LDA 20` y `STA 21`?
- Predecí qué sale si intercambiás las líneas 2 y 3. Comprobalo y volvé al original.
- Cambiá solo el número de la línea 1 para que `fin` termine en 30. Encontralo con una cuenta, sin probar de a uno.
- Cambiá la línea 1 por `inicio = "8"`. Predecí en qué línea se detiene y con qué tipo de error.
- Alguien dice: «En el original, la línea 5 cambia también a `fin`, porque `fin` se calculó con `inicio`». Corregí la frase.

**Para retomar:** guardá el dibujo de la línea 2 y el de la línea 3. Si cortás acá, la próxima sesión empieza con las tiras de la parte 3.

## 3. Líneas mezcladas (30 min)

Copiá cada línea en una tira de papel. Ordená las tiras antes de correr nada.

**Juego A.** El programa pide unos minutos, les agrega 10 de espera y muestra el total en segundos. Con 5 tiene que salir `900`. **Sobra una tira.**

```text
print(segundos)
minutos = int(texto)
segundos = minutos * 60
minutos = texto + 10
texto = input("Minutos: ")
minutos = minutos + 10
```

**Juego B.** Se usan todas. Tiene que salir `Antes 600 ahora 750`.

```text
precio = 250
print("Antes", total, "ahora", precio * cantidad)
cantidad = 3
total = precio * cantidad
precio = 200
```

- Escribí tu orden de cada juego y su tabla. Después correlo.
- En el juego A, ¿qué tira sobra? ¿Qué pasaría si la pusieras en lugar de la que tiene `int`?
- En el juego A, buscá un orden de las mismas cinco tiras que corra sin errores y muestre otro número.
- Decí si cada juego admite un solo orden. Si admite más, escribilos todos y explicá qué tiras se pueden cambiar de lugar y por qué.

**Para retomar:** pegá o copiá los órdenes que sirvieron.

## 4. Dibujá, modificá y creá (50 min)

**Dibujá y achicá.** Un salón junta mesas cuadradas en una sola fila. En una mesa sola entran 4 personas, una por lado. Donde dos mesas se tocan no se sienta nadie. ¿Cuántas personas entran con 25 mesas?

1. En papel, dibujá 1, 2 y 3 mesas y anotá cuántas personas entran en cada caso.
2. Alguien dibujó solo 2 mesas y dice: «Son 3 personas por mesa». ¿Cuál de tus dibujos lo contradice?
3. Escribí una regla y su razón, señalando los lugares en el dibujo. Predecí con ella 4 mesas y después dibujalas. Contestá para 25.
4. Escribí el programa: recibe la cantidad de mesas y muestra las personas. Probalo con 3 y con 25.
5. ¿Qué muestra con 0? ¿Está bien? Decí desde qué cantidad vale tu regla.

Si la regla no aparece, marcá con un color los lugares de los costados largos de la fila y con otro los de las dos puntas.

Una boletería hace un descuento fijo de 500 por compra.

```python
precio = 1200
personas = int(input("Personas: "))
total = precio * personas
descuento = 500
total = total - descuento
print("A pagar:", total)
```

- Hacé la tabla con 3 personas y comprobala.
- **Modificá una sola asignación** para que el descuento sea de 300 por persona. Predecí qué sale con 3 y con 1. Comprobalo.
- Predecí qué sale con 0 personas en el original y en tu versión. ¿Cuál de los dos resultados le mostrarías a la boletería como un problema?
- Volvé al original. Agregá una sola línea para que muestre también el total antes del descuento, sin inventar otro nombre. Decí entre qué líneas puede ir.

**Creá una variante.** En un juego entran los puntos de dos rondas, de a uno. Después de cada ronda hay que mostrar cuántos puntos se acumularon. Usá solo dos nombres: `total` y `ronda`.

- Escribí el plan en palabras. Después el programa y su tabla con 12 y 7.
- Correlo con 12 y 7, con 0 y 5, y con un par elegido por vos.
- Hacé la tabla con letras: *a* para la primera ronda y *b* para la segunda. Usala para decir con qué entradas vale tu programa.

**Para retomar:** guardá tu programa y sus tres pruebas. Usá una hoja limpia para el último encargo.

## 5. La recaudación (20 min)

Un teatro devuelve la plata de cada entrada devuelta. El pedido es mostrar cuántas entradas quedaron vendidas y cuánta plata quedó.

```python
entradas = int(input("Vendidas: "))
precio = 800
recaudado = entradas * precio
devueltas = int(input("Devueltas: "))
entradas = entradas - devueltas
print("Entradas:", entradas)
print("Recaudado:", recaudado)
```

El informe dice: «Lo probé con 10 vendidas, con 25 y con 3, y no hubo devoluciones. Las dos salidas dieron bien las tres veces. Los dos datos se convierten con `int`. Queda aprobado para cualquier función».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

**Para retomar:** guardá el dictamen antes de abrir las soluciones. Dejá escrito qué esperás que la solución confirme o contradiga.

Los programas, datos y encargos son propios. De Python Tutor, de Philip Guo, solo se describe el uso.
