# Del resultado equivocado a la línea

**Ayuda permitida: documentación.** Las tres lecturas y la [sección 4 del tutorial de Python](https://docs.python.org/es/3.14/tutorial/controlflow.html). Las hipótesis, los valores esperados y las predicciones van sin ayuda. Todos los casos son ficticios. Numerá las líneas de cada programa en tu hoja, desde el 1.

**Dónde se corre.** En [Python Tutor](https://pythontutor.com/visualize.html), gratis, sin cuenta y sin instalar nada. Está en inglés.

1. Dejá Python 3.11 y escribí o pegá el programa con sus pruebas. Si lo escribís, la tecla de borrar en un renglón vacío vuelve cuatro espacios.
2. Apretá *Visualize Execution* y después *Last*, para ir directo a la salida. La página también deja ver los valores paso a paso: en esta clase, no los mires hasta tener escrita tu hipótesis.
3. Para agregar un `print` o corregir, apretá *Edit this code*.

Tu programa se envía a su servidor, así que no escribas datos personales. Si aparece un aviso que pide donaciones, cerralo y seguí.

**Si no abre**, usá la consola de [python.org/shell](https://www.python.org/shell/). Escribí una función por vez y apretá *Enter* en un renglón vacío para cerrarla. Después escribí las pruebas, de a una. Para cambiar una función, escribila entera otra vez. **Si no podés usar ninguna**, seguí cada llamada con lápiz: cuando la consigna dice «mirá», calculá qué valor tiene el programa en ese punto. Compará con la solución, que trae los valores. Anotá que no lo corriste.

**Si Python se detiene con un error**, leé la última línea. Un `SyntaxError` o un `IndentationError` avisan que falta un signo o que los espacios no coinciden. Un `NameError` suele ser un nombre mal escrito. Un `UnboundLocalError`, un `print` puesto antes de la línea que le da valor a ese nombre. Ninguno de los programas de esta práctica se detiene si está bien copiado.

**El registro.** En cada parte llevá esta tabla. Las tres primeras columnas se escriben **antes** de mirar y no se borran.

| Hipótesis: dónde nace | Si es cierta, se ve | La descarta | Se vio | Qué queda |
| --- | --- | --- | --- | --- |

**Podés hacer la clase en varias sesiones.** Los mejores lugares para cortar son tres: antes de empezar esta práctica, al terminar la parte 2 y al terminar la parte 5, antes del error plantado.

## 1. Tres hipótesis y una mirada (25 min)

Una feria de libros pide: **«Recibís el precio de cada libro que lleva una persona. Los precios son números enteros mayores que 0 y hay al menos uno. Sumalos. Si son 3 libros o más, descontá 200. Al final sumá 50 por la bolsa»**.

```python
def sumar(precios):
    total = 0
    for precio in precios:
        total = total + precio
    return total
def contar(precios):
    cuantos = 0
    for precio in precios:
        if precio > 100:
            cuantos = cuantos + 1
    return cuantos
def pagar(precios):
    total = sumar(precios)
    cuantos = contar(precios)
    if cuantos >= 3:
        total = total - 200
    return total + 50
print(pagar([400, 300]), 750)
print(pagar([400, 300, 100]), 650)
```

La segunda prueba sale `850 650`. Hay tres hipótesis:

- **A.** `sumar` da un total equivocado.
- **B.** `contar` da menos de 3.
- **C.** `contar` da 3 y aun así no se hace el descuento.

1. Pasalas al registro. Para cada una, escribí qué valor se vería después de la línea 14 y cuál la descarta. Si para alguna hace falta otro punto, decí cuál.
2. Elegí **un solo** `print` que te permita decidir entre las tres. ¿Entre qué líneas va? Agregalo, corré la prueba que falla y completá el registro.
3. ¿En qué línea se ve la falla y en cuál nace?
4. Antes de corregir, usá tu explicación para anunciar otra lista que también tenga que fallar. Elegí precios que sumen 200 o más, así el pago no queda por debajo de 0. Comprobalo.
5. Alguien propone cambiar la línea 15 por `if cuantos >= 2:`. ¿Qué pasa con las dos pruebas?
6. Corregí, repetí todas las pruebas, sacá el `print` y corré una vez más.

**Para retomar:** guardá el registro completo.

## 2. Partir una cuenta larga (35 min)

Una casa de comidas pide: **«El plato de cada persona adulta cuesta 300 y el de cada chico, 200. Las jarras cuestan 50 por persona adulta y los jugos, 30 por chico. La vajilla cuesta 20 por persona, sin importar la edad. Con 30 personas o más se descuentan 1000»**.

```python
def fiesta(adultos, chicos):
    platos = adultos * 300
    menus = chicos * 200
    comida = platos + menus
    jarras = adultos * 50
    jugos = adultos * 30
    bebida = jarras + jugos
    subtotal = comida + bebida
    personas = adultos + chicos
    vajilla = personas * 20
    total = subtotal + vajilla
    if personas >= 30:
        total = total - 1000
    return total
print(fiesta(10, 10), 6200)
print(fiesta(20, 10), 8900)
```

Salen `6200 6200` y `9200 8900`. Quizá ya veas el error. Hacé igual el recorrido: lo que se practica es cómo encontrarlo cuando no se ve.

1. Para `fiesta(20, 10)`, calculá desde el pedido lo esperado en `comida`, `jarras`, `jugos`, `bebida`, `subtotal`, `vajilla` y `total`, este último antes y después del descuento.
2. Una mirada muestra **un solo** valor. Elegí la primera para que descarte lo más posible, diga lo que diga. Escribí la hipótesis que pone a prueba.
3. Mirá, anotá qué queda y elegí la siguiente. Seguí hasta llegar a una línea.
4. Después de tu primera mirada, ¿qué sabías de `vajilla`? ¿La habías descartado?
5. ¿Por qué la prueba con 10 y 10 no mostraba nada?
6. Alguien propone `return total - 300`. Decí qué prueba lo descarta y con qué valor.
7. Corregí. Antes de correr, escribí lo esperado para `fiesta(5, 8)` y qué devolvía el programa sin corregir. Repetí las tres pruebas y sacá lo que agregaste.

**Para retomar:** guardá el registro. Si cortás acá, la próxima sesión empieza con el bucle de la parte 3.

## 3. En qué vuelta (40 min)

Un juego pide: **«Recibís los puntos de cada mano. Una mano de 10 o más vale el doble. Las manos con signo menos restan. El total nunca queda por debajo de 0: si una resta lo deja ahí, pasa a ser 0»**.

```python
def partida(manos):
    total = 0
    for puntos in manos:
        if total < 0:
            total = 0
        if puntos > 10:
            puntos = puntos * 2
        total = total + puntos
    return total
print(partida([12]), 24)
print(partida([5, 3, 10, 4, -40, 6, 10, 2]), 28)
print(partida([4, -5]), 0)
```

Salen `24 24`, `18 28` y `-1 0`. Hay dos pruebas que fallan. Una falla por vez: empezá por la lista larga.

1. Copiá la tabla y completá «Esperado» con el pedido, sin mirar el código.

| Vuelta | `puntos` | Esperado al terminar la vuelta | Se ve |
| --- | --- | --- | --- |
| 1 | 5 | ____ | ____ |
| … | | | |
| 8 | 2 | ____ | ____ |

2. Elegí una vuelta para mirar primero y escribí qué descartás en cada caso. Después agregá un `print` como última línea del cuerpo del bucle, con ocho espacios, y corré solo la prueba de la lista larga. Muestra las ocho vueltas de una vez, y con ocho alcanzaría con leerlas todas. Tapá la salida con una hoja para practicar qué harías con ocho mil: destapá solo la vuelta que elegiste, anotá qué descarta y elegí la siguiente, hasta quedarte con una. Si en la pantalla es incómodo taparla, calculá con lápiz qué da el programa en la vuelta elegida, antes de mirar la salida. Al final mirá todo, completá «Se ve» y comprobá si era la primera que no coincide.
3. ¿Qué línea da mal en esa vuelta? Corregí **solo eso** y repetí las tres pruebas.
4. Iván había mirado solamente la vuelta 6 del programa original. Vio `6`, esperaba 6 y anotó: «De la 1 a la 6 no hay errores. La falla nace en la 7 o en la 8». ¿Qué parte es cierta y cuál no?
5. Queda una prueba que falla. Escribí una hipótesis nueva, con su valor, y repetí el recorrido. ¿Por qué la lista larga no mostraba este segundo bug en su resultado?
6. Buscá **dos** correcciones distintas para el segundo bug. ¿Cumplen las dos con cualquier lista? Da una razón.

**Para retomar:** guardá la tabla y los dos registros.

## 4. Tu registro completo (40 min)

Un laberinto de espejos pide: **«Recibís, en orden, el número de pulsera de cada persona que entró hoy. Cada una paga 200 la primera vez del día y 50 cada una de las siguientes. Si en total se juntan 1000 o más, se donan 100. Devolvé lo que queda en la caja»**.

`pulsera in vistas` pregunta si ese número está en la lista, igual que con las claves de un diccionario.

```python
def cuota(pulsera, vistas):
    if pulsera in vistas:
        return 50
    return 200
def recaudar(entradas):
    total = 0
    for pulsera in entradas:
        vistas = []
        total = total + cuota(pulsera, vistas)
        vistas.append(pulsera)
    return total
def donar(total):
    if total >= 1000:
        return total - 100
    return total
def caja(entradas):
    total = recaudar(entradas)
    return donar(total)
print(caja([4, 8]), 400)
print(caja([1, 2, 3, 4, 5]), 900)
print(caja([1, 2, 3, 4, 1]), 850)
```

La tercera sale `900 850`. Esta vez el recorrido es tuyo. Entregá:

- Un registro con **tres hipótesis o más**, escritas antes de mirar. Al menos una tiene que quedar descartada.
- Las miradas que hiciste, en orden, y por qué elegiste la primera.
- Dónde se ve la falla y dónde nace.
- Otra lista, anunciada por tu explicación, que también fallaba.
- La corrección y todas las pruebas repetidas, ya sin los `print` que agregaste para mirar. Sumá una lista vacía y una con una pulsera que entra tres veces.
- Qué contestarías a quien propone dejar todo igual y escribir `return donar(total) - 50`.

**Si te trabás** más de diez minutos, probá `cuota` y `donar` solas, con valores elegidos por vos, como en la clase 13. Si las dos cumplen, mirá qué reciben. Si igual no aparece, anotá hasta dónde llegaste y qué descartaste: eso también se entrega.

**Para retomar:** guardá todo. Usá una hoja limpia para el último encargo.

## 5. Un informe para firmar (20 min)

Una panadería pide: **«Cada medialuna cuesta 100. De cada 5 medialunas, una es gratis: con 5 se pagan 4 y con 10 se pagan 8. Recibís cuántas lleva una persona, 1 o más. Devolvé cuánto paga»**.

```python
def gratis(medialunas):
    libres = 0
    if medialunas >= 5:
        libres = 1
    return libres
def precio(pagas):
    return pagas * 100
def cuenta(medialunas):
    libres = gratis(medialunas)
    return precio(medialunas - libres)
print(cuenta(10), 800)
```

El informe dice: «`cuenta(10)` daba 900 y se esperaba 800. Hipótesis 1: `precio` da mal con 9. La descartaba ver 900, y vi 900. Hipótesis 2: `gratis` da mal con 10. La descartaba ver 2, y vi 1. La falla nace en `gratis`: con 10 medialunas cuenta una sola. Corrección: después de la línea 4 agregué `if medialunas >= 10:` con `libres = 2`. Saqué los `print` y repetí las pruebas. Con 4 da 400, con 5 da 400, con 9 da 800, con 10 da 800 y con 14 da 1200. Las cinco coinciden. Queda corregida para cualquier cantidad».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

**Para retomar:** guardá el dictamen antes de abrir las soluciones. Dejá escrito qué esperás que la solución confirme o contradiga. Si cortás acá, la próxima sesión empieza con el error plantado.

Los programas, pedidos, datos y encargos son propios. De Python Tutor, de Philip Guo, solo se describe el uso.
