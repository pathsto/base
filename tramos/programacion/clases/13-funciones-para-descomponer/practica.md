# De la función ajena a tu plan

**Ayuda permitida: documentación.** Las tres lecturas y la [sección 4.8 del tutorial de Python](https://docs.python.org/es/3.14/tutorial/controlflow.html#defining-functions). Las predicciones van sin ayuda. Todos los casos y sus números son ficticios. Numerá las líneas de cada programa en tu hoja, desde el 1.

**Dónde se corre.** En [Python Tutor](https://pythontutor.com/visualize.html), gratis, sin cuenta y sin instalar nada. Está en inglés.

1. Dejá Python 3.11, tildá *show strings and numbers as objects* para ver las flechas y escribí el programa. Después de una línea que termina con dos puntos, la página corre sola el renglón siguiente. **Cuando una línea va menos corrida que la de arriba, apretá la tecla de borrar una vez por cada nivel** antes de escribirla.
2. Apretá *Visualize Execution* y avanzá con *Next*. La flecha roja marca la próxima línea. Cuando se llama a una función aparece un recuadro con sus nombres, y *Return value* muestra lo que devuelve.
3. Para cambiar algo apretá *Edit this code*.

Tu programa se envía a su servidor, así que no escribas datos personales. Si aparece un aviso que pide donaciones, cerralo y seguí.

**Si no abre**, usá la consola de [python.org/shell](https://www.python.org/shell/). Aparecen tres puntos (`...`) mientras la función sigue abierta. Para cerrarla, apretá *Enter* en un renglón vacío antes de la primera línea que ya no es de esa función. Hacé lo mismo entre una función y la siguiente. Hay una diferencia: si una línea es solo una llamada, como `costo(3)`, la consola muestra lo que devuelve. En un programa no sale nada. Para empezar otro programa, escribí `exit()`, apretá *Enter* y recargá la página. Si solo la recargás, los nombres de antes siguen ahí. **Si no podés usar ninguna**, hacé todo en papel y compará con la solución, que trae las tablas y las salidas. Anotá que no lo corriste.

**Si Python da un `SyntaxError` o un `IndentationError`**, revisá en la línea que marca y en la de arriba los dos puntos, los paréntesis y los espacios. **Si da un `NameError`**, mirá si el nombre está bien escrito y si se creó adentro de una función.

**Antes de correr** escribí qué sale y qué te haría cambiar de idea. **Al comparar**, pará en la primera diferencia y no borres tu predicción. Cerrá cada parte con algo que tus pruebas no demuestran.

**Podés hacer la clase en varias sesiones.** Los mejores lugares para cortar son tres: antes de empezar esta práctica, al terminar la parte 2 y al terminar la parte 5, antes del error plantado.

## 1. Predecí y corré (30 min)

Una casa de fotocopias cobra 100 cada copia, u 80 si son 10 o más. El programa lo escribió otra persona.

```python
def precio(cantidad):
    if cantidad >= 10:
        return cantidad * 80
    return cantidad * 100
def total(cantidad, envio):
    monto = precio(cantidad)
    return monto + envio
envio = 500
print("A:", total(9, envio))
print("B:", total(10, 0))
print(envio)
```

Copiá la tabla y seguila hasta que salga la primera línea.

| Paso | Línea | Adentro de qué función | Qué pasa | Sale |
| --- | --- | --- | --- | --- |
| 1 | 1 | ninguna | existe `precio` | |
| 2 | 5 | ninguna | ____ | |
| 3 | 8 | ninguna | `envio` se refiere a 500 | |
| 4 | 9 | ninguna | llama a `total`: `cantidad` es ____ y `envio` es ____ | |
| 5 | ____ | `total` | ____ | |

- Escribí las tres líneas que salen. Corré el programa y compará paso a paso.
- En la llamada de la línea 10, ¿qué vale el `envio` de adentro? ¿Y el de afuera?
- Agregá al final `print(monto)`. Predecí qué pasa y qué llega a salir.
- Volvé al original. En la línea 7, cambiá `return monto + envio` por `print(monto + envio)`. Predecí **todas** las líneas que salen, en orden.
- Volvé al original. En la línea 10, escribí `total(10)`. Predecí qué sale y con qué error se detiene.

**Para retomar:** guardá la tabla y marcá el paso que más dudaste.

## 2. Investigá qué cambia afuera (30 min)

`append` agrega un elemento al final de la lista, como en la clase 12.

```python
def recargo(monto):
    monto = monto + 50
    return monto
def anotar(lista):
    lista.append(50)
cuenta = 300
pedidos = [100, 200]
recargo(cuenta)
anotar(pedidos)
print(cuenta)
print(pedidos)
```

- Predecí las dos líneas que salen. Corré y compará.
- Dibujá los nombres y sus flechas en dos momentos: apenas empieza `anotar(pedidos)` y apenas termina la línea 2, en la llamada de la línea 8.
- Cambiá una sola línea de afuera para que la primera salida sea `350`.
- Volvé al original. Cambiá la línea 9 por `pedidos = anotar(pedidos)`. Predecí la última salida.
- Volvé al original. Cambiá la línea 5 por `lista = lista + [50]`. Entre listas, `+` arma una lista nueva. Predecí la última salida.
- Alguien dice: «Con un número, la función recibe una copia. Con una lista, recibe la original». Corregí la frase con lo que muestran tus dibujos.

**Para retomar:** guardá los dibujos. Si cortás acá, la próxima sesión empieza con las tiras de la parte 3.

## 3. Reconstruí funciones ajenas (30 min)

Copiá cada línea en una tira de papel, con sus espacios. Los espacios no se cambian. Ordená las tiras antes de correr nada.

**Juego A.** Una biblioteca no cobra multa hasta los 7 días de atraso. Después cobra 20 por cada día que pasa de 7. Tiene que salir `0 60`. **Sobra una tira.**

```text
    return extra * 20
        return 0
print(multa(7), multa(10))
    print(extra * 20)
def multa(dias):
    extra = dias - 7
    if dias <= 7:
```

**Juego B.** Una radio suma los minutos de un programa y avisa `Largo` si pasan de 60. Si no, `Corto`. Se usan todas.

```text
    return "Corto"
        total = total + m
print(aviso(total))
def aviso(total):
    total = 0
total = sumar([20, 30, 25])
    if total > 60:
    return total
def sumar(minutos):
        return "Largo"
    for m in minutos:
```

- Escribí tu orden de cada juego y predecí qué sale. Después corré.
- En el juego A, ¿qué sale si usás la tira que sobra en lugar de la que corresponde?
- En el juego B, hacé un punto por cada función y uno por cada una de las otras dos líneas sin espacios adelante: la que empieza con `total =` y la del `print`. Dibujá flechas hacia lo que cada punto necesita para cumplirse.
- Decí si cada juego admite un solo orden. Si admite más, escribilos todos. En el B, usá las flechas para justificarlo.
- Probá `aviso` sola con 60 y con 61.

**Para retomar:** pegá o copiá los órdenes que sirvieron.

## 4. Modificá y dividí tu plan (45 min)

**Modificá.** En el juego B, el límite de 60 está fijo. Hacé que `aviso` lo reciba como segundo parámetro, `limite`. Cambiá también la llamada para que salga lo mismo que antes. Probá `aviso(60, 60)`, `aviso(61, 60)` y `aviso(61, 90)`.

**Dividí.** Una escuela hace una rifa y anota cada venta en una lista. El programa tiene que mostrar tres datos:

- Cuánto se juntó.
- Cuántas ventas fueron de 1000 o más.
- El premio para quienes vendieron: 500 por cada una de esas ventas. Si en total se juntó menos de 5000, el premio es 0.

1. **Plan.** Antes de escribir Python, anotá cada función en un renglón: nombre, qué recibe y qué devuelve. Dibujá las flechas.
2. **Pruebas a mano.** Para cada función, dos llamadas con el valor que esperás. Buscá los bordes: 1000 y 5000. Para la que cuenta, poné en la misma lista una venta de 999 y una de 1000. Para la que suma, incluí una venta chica.
3. **Cada parte sola.** Escribí una función, probala y recién después pasá a la siguiente. Empezá por una que no necesite a otras. Si una prueba da distinto, no sigas: rehacé esa función con lápiz, línea por línea, con el mismo valor.
4. **Todo junto.** Corré el programa con `[1000, 3001, 999]`, con `[1000, 3000, 999]` y con `[]`. Predecí las nueve salidas.
5. **Con lápiz.** ¿Cuántas veces recorre la lista tu programa? ¿Cuántas visitas son con 4 ventas? ¿Y con 8?

Alguien quiere agregar a su plan `es_grande(venta)`, que devuelve `venta >= 1000`. Decidí qué harías y por qué.

**Para retomar:** guardá tu plan, tus flechas y tus pruebas. Usá una hoja limpia para el último encargo.

## 5. La cabaña (20 min)

Una cabaña cobra 1000 por noche y 200 por persona, una sola vez. Con 7 noches o más, descuenta 500.

```python
def estadia(noches, personas):
    return noches * 1000 + personas * 200
def descuento(noches):
    if noches >= 7:
        return 500
    return 0
def a_pagar(personas, noches):
    return estadia(personas, noches) - descuento(noches)
print(a_pagar(3, 3))
```

El informe dice: «Probé `estadia` sola con 2 noches y 5 personas, y `descuento` sola con 6 y con 7 noches. Dieron bien. Después probé el programa entero con 3 personas y 3 noches: salió 3600, lo que esperaba. Cada parte funciona y la unión también. Queda aprobado para cualquier grupo».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

**Para retomar:** guardá el dictamen antes de abrir las soluciones. Si cortás acá, la próxima sesión empieza con el error plantado. Dejá escrito qué esperás que la solución confirme o contradiga.

Lo que hacen `append` y el `+` entre listas se explica con palabras propias a partir de [El tutorial de Python, sección 3.1.3](https://docs.python.org/es/3.14/tutorial/introduction.html#lists), de la Python Software Foundation. Solo enlace. Los programas, datos y encargos son propios. De Python Tutor, de Philip Guo, solo se describe el uso.
