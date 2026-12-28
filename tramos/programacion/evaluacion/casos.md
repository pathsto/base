# Casos para validarte Resolución de problemas y programación

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases. En cada uno hay un pedido que no viste y una función corta que otra persona escribió para cumplirlo.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar, sin ayuda y sin correr código**. Alcanza con papel y lápiz. Respondé las preguntas en orden, sin leer la siguiente hasta terminar la anterior. Escribí las respuestas completas y guardalas.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Mirá solo el dato nuevo.** Es el primer párrafo de «Para comparar». Tapá el resto. Escribí si acertaste y explicá, siguiendo las vueltas, de dónde sale ese resultado.
4. **Compará y marcá.** Leé lo demás y marcá la [lista](lista.md) con tu frase, tu tabla o tu cuenta al lado de cada casilla.
5. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 a 4. Mide lo mismo con otra regla: no esperes la misma respuesta.

<!-- con-niveles
**Si hacés solo lo esencial, usá el caso A y su variante, A2.** B y B2 piden también clases para profundizar: son para la versión completa. Si algo queda en «todavía no», no sigas con B: repasá y pedile a tu asistente un caso nuevo y su variante sobre las clases 10 a 13, con los mismos cinco criterios. O esperá unas semanas y volvé a resolver A y A2 sin mirar lo que habías escrito. Las dos formas cuentan, siempre que el caso y su variante sean en días distintos.
-->

Calculá alrededor de una hora y cuarto para responder y media hora más para comparar y marcar. Podés hacer un corte entre las dos. Es una estimación: todavía no la medimos con estudiantes. Si tardás más, terminá igual, porque el tiempo no se evalúa.

**Tu función y tu plan pueden ser distintos de los que están escritos acá.** Valen si cumplen el pedido con todas las entradas permitidas. En papel, un signo olvidado no cuenta como error si se entiende qué hace cada línea y qué depende de qué.

**Qué se entiende por «límite».** Una entrada donde algo cambia o casi no hay nada: la lista vacía, un solo dato o una distancia justa.

Si después tenés Python a mano, podés correr tu función con las pruebas de «Para comparar». No hace falta.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con problemas nuevos y no decide si aprobaste. Todavía no lo probamos en ningún asistente.

<!-- con-niveles
**Ayuda para la pregunta 3 de los casos A y A2: volvé acá cuando llegues a esa pregunta.** Si no sabés por dónde empezar, probá las listas por cantidad de datos: primero la más corta permitida, después las de un dato más, y así hasta que la función falle. Para explicar por qué una cantidad no puede fallar, no alcanza con probar algunas listas: fijate qué caminos del `if` puede tomar cada vuelta y explicá qué pasa en cada uno.
-->

---

## Caso A · La luz del pasillo

Un edificio puso un sensor en un pasillo de 12 metros. Cada vez que alguien pasa, la luz queda prendida 5 minutos contados desde esa pasada. Si ya estaba prendida, los 5 minutos se vuelven a contar desde la pasada nueva.

Quien administra el edificio pide: **«Decime cuántos minutos en total estuvo prendida la luz»**. Se cuentan también los que siguen a la última pasada.

Las pasadas llegan en una lista de minutos enteros, desde el 0, de menor a mayor y sin repetidos. La lista puede estar vacía. Por ejemplo, con `[4, 10]` son 10 minutos: del 4 al 9 y del 10 al 15. En el minuto 15 ya está apagada.

Alguien del edificio escribió esta función:

```python
def minutos_con_luz(pasadas):
    total = 0
    fin = 0
    for minuto in pasadas:
        if minuto >= fin:
            total = total + 5
            fin = minuto + 5
        else:
            total = total + minuto + 5 - fin
    return total
```

1. **Entender y planear.** Sin mirar la función, calculá qué hay que responder con `[0, 3, 12, 16]` y con la lista vacía. Mostrá la cuenta y decí por qué la lista vacía da eso. Después escribí un plan en pasos, sin código, que sirva para cualquier lista. Decí qué hay que recordar o marcar mientras se recorre.
2. **Seguir la función.** Seguí a mano `minutos_con_luz([3, 5, 20])`. Hacé una tabla con una fila por vuelta y anotá cuánto valen `minuto`, `total` y `fin` al terminarla. Decí qué devuelve. Calculá aparte lo que pide la regla, con la cuenta a la vista, y decí si coincide.
3. **El contraejemplo más corto.** La función no cumple el pedido. Encontrá una lista con la menor cantidad posible de pasadas con la que falle. Escribí lo esperado y lo que devuelve, con las cuentas. Explicá por qué con menos pasadas no puede fallar.
4. **Escribir o corregir.** Escribí entera una función que cumpla el pedido: puede ser esta corregida u otra. Seguila a mano con tu contraejemplo y con otras dos listas, una de ellas límite. Anotá lo esperado antes de seguirla.
5. **Defender y predecir.** Tiene dos partes:
   - Explicá por qué tu función cumple con **cualquier** lista permitida, no solo con las que probaste.
   - Volvé a la función original, sin tu corrección. Con `[10, 15, 18]` devuelve 13. Alguien cambia `>=` por `>` y dice que da lo mismo. Predecí qué devuelve ahora con esa lista y escribí el motivo. Lo comprobás en «Para comparar».

### Para comparar (A)

**El dato nuevo.** Con el cambio, `minutos_con_luz([10, 15, 18])` devuelve 15. Antes de seguir leyendo, escribí si acertaste y explicá, siguiendo las vueltas, de dónde sale ese resultado.

**1 · Entender y planear.** Con `[0, 3, 12, 16]` son **17**: del 0 al 8 son 8 minutos y del 12 al 21 son 9. Con la lista vacía es **0**, porque nadie prendió la luz.

Un plan posible: «Por cada pasada, miro si la luz ya se apagó. Si se apagó, sumo 5. Si sigue prendida, sumo solo lo que se alarga. Anoto hasta cuándo queda prendida ahora». Otro: «Sumo 5 por la última pasada y, por cada una de las otras, lo que tarda en llegar la siguiente, con un tope de 5». Otro: «Dibujo una fila de minutos, marco los 5 de cada pasada sin marcar dos veces el mismo y cuento las marcas».

- **No puede faltar:** qué se hace cuando una pasada llega con la luz prendida, y qué se recuerda: hasta cuándo dura, el minuto de la pasada anterior o los minutos ya marcados.
- **Para destacado:** decir que los 12 metros no hacen falta: la luz depende solo de cuándo pasa alguien.

**2 · Seguir la función.** Devuelve **12**.

| Vuelta | `minuto` | `total` | `fin` |
|---|---|---|---|
| antes | | 0 | 0 |
| 1 | 3 | 5 | 8 |
| 2 | 5 | 7 | 8 |
| 3 | 20 | 12 | 25 |

La regla también da 12: del 3 al 10 son 7 y del 20 al 25 son 5. Con esta lista coincide.

- **No puede faltar:** `fin` sigue en 8 después de la segunda vuelta.
- **Para destacado:** decir por qué acá no se nota el error. La pasada del 5 alarga la luz hasta el 10 y `fin` quedó en 8, pero la siguiente llega recién en el 20, después de los dos.

**3 · El contraejemplo más corto.** Tiene **3 pasadas**. Por ejemplo, con `[0, 2, 4]` se espera 9 (del 0 al 9) y la función devuelve 11: `total` pasa por 5, 7 y 11. Sirve cualquier lista de 3 en la que cada pasada llegue menos de 5 minutos después de la anterior, y ninguna otra de 3.

Con menos no puede fallar. Con ninguna, devuelve 0. Con una, 5. Con dos, `fin` quedó bien en la primera vuelta y la segunda hace bien la cuenta. El error es que esa segunda vuelta no actualiza `fin`, y hace falta una tercera para que se note.

- **No puede faltar:** el motivo para 0, 1 y 2 pasadas. «Probé varias de dos y andan» no alcanza.

**4 · Escribir o corregir.** `fin` tiene que cambiar en todas las vueltas, después de hacer la cuenta:

```python
def minutos_con_luz(pasadas):
    total = 0
    fin = 0
    for minuto in pasadas:
        if minuto >= fin:
            total = total + 5
        else:
            total = total + minuto + 5 - fin
        fin = minuto + 5
    return total
```

Otra que también cumple, con la distancia a la pasada anterior:

```python
def minutos_con_luz(pasadas):
    total = 0
    anterior = None
    for minuto in pasadas:
        if anterior is None or minuto - anterior >= 5:
            total = total + 5
        else:
            total = total + minuto - anterior
        anterior = minuto
    return total
```

La tuya tiene que dar esto en todas:

| Lista | Esperado |
|---|---|
| `[]` | 0 |
| `[0, 4, 8]` | 13 |
| `[0, 6, 12]` | 15 |
| `[1, 3, 20]` | 12 |

- **Un arreglo que parece bueno y falla:** poner `fin = minuto + 5` en el `else` antes de sumar. La cuenta pasa a dar 0, y con `[0, 1]` devuelve 5.

**5 · Defender y predecir.** Una defensa para la primera función: después de cada vuelta, `total` es lo que habrá estado prendida la luz si nadie más pasa, y `fin` es cuándo se apaga. Antes de empezar vale, con 0 y 0. En cada vuelta se conserva: si la luz estaba apagada se agregan 5 minutos enteros, y si estaba prendida se agrega solo lo que va de `fin` a `minuto + 5`. Después `fin` se actualiza. Al terminar, ya se vieron todas las pasadas y `total` es lo pedido. Para la segunda función vale otra frase, con `anterior` en lugar de `fin`.

- **No puede faltar:** una razón que valga para cualquier lista permitida, no una lista de pruebas. Puede ser algo que es cierto al terminar cada vuelta u otro argumento que cubra todos los casos.

El cambio da 15 y no 13. Con el 10, `total` queda en 5 y `fin` en 15. Con el 15, `15 > 15` es falso y se va por el `else`: suma 15 + 5 − 15 = 5, igual que antes, pero `fin` se queda en 15. Con el 18, `18 > 15` es verdadero y suma otros 5. Quien predijo 13 miró que en el empate se suma 5 de las dos maneras, y le faltó `fin`. Equivocarse no baja el criterio si explicás dónde.

- **Para destacado:** decir qué no muestra esa corrida. Habla de una sola lista. En la función corregida, el mismo cambio no altera ningún resultado: en el empate las dos ramas suman 5 y `fin` se actualiza siempre.

---

## Caso A2 · El bebedero de la plaza (otro día)

El bebedero de una plaza está a 30 metros de la entrada y tiene un botón. Al tocarlo, sale agua durante 4 segundos. Si alguien lo toca mientras sale agua, no pasa nada: el agua no se alarga ni vuelve a empezar.

Quien lo mantiene pide: **«Decime cuántos toques fueron de más»**, es decir, cuántos se hicieron mientras salía agua.

Los toques llegan en una lista de segundos enteros, desde el 0, de menor a mayor y sin repetidos. La lista puede estar vacía. Si el agua empieza a salir en el segundo 10, se corta en el 14, y un toque en el 14 ya la hace salir de nuevo.

Alguien escribió esta función:

```python
def toques_de_mas(toques):
    de_mas = 0
    anterior = -4
    for segundo in toques:
        if segundo - anterior < 4:
            de_mas = de_mas + 1
        anterior = segundo
    return de_mas
```

1. **Entender y planear.** Sin mirar la función, calculá qué hay que responder con `[1, 3, 8, 10, 15]` y con la lista vacía. Mostrá cómo lo sabés. Después escribí un plan en pasos, sin código, que sirva para cualquier lista. Decí qué hay que recordar o marcar mientras se recorre.
2. **Seguir la función.** Seguí a mano `toques_de_mas([2, 5, 9, 20])`. Hacé una tabla con una fila por vuelta y anotá cuánto valen `segundo`, `de_mas` y `anterior` al terminarla. Decí qué devuelve. Calculá aparte lo que pide la regla, con la cuenta a la vista, y decí si coincide.
3. **El contraejemplo más corto.** La función no cumple el pedido. Encontrá una lista con la menor cantidad posible de toques con la que falle. Escribí lo esperado y lo que devuelve, con las cuentas. Explicá por qué con menos toques no puede fallar.
4. **Escribir o corregir.** Escribí entera una función que cumpla el pedido: puede ser esta corregida u otra. Seguila a mano con tu contraejemplo y con otras dos listas, una de ellas límite. Anotá lo esperado antes de seguirla.
5. **Defender y predecir.** Tiene dos partes:
   - Explicá por qué tu función cumple con **cualquier** lista permitida, no solo con las que probaste.
   - Volvé a la función original, sin tu corrección. Con `[0, 4, 9, 13]` devuelve 0. Alguien cambia `<` por `<=`. Predecí qué devuelve ahora con esa lista y escribí el motivo. Lo comprobás en «Para comparar».

### Para comparar (A2)

**El dato nuevo.** Con el cambio, `toques_de_mas([0, 4, 9, 13])` devuelve 3. Antes de seguir leyendo, escribí si acertaste y explicá, siguiendo las vueltas, de dónde sale ese resultado.

**1 · Entender y planear.** Con `[1, 3, 8, 10, 15]` son **2**. El toque del 1 da agua hasta el 5, así que el 3 es de más. El del 8 da agua hasta el 12, así que el 10 es de más. El 15 abre otra vez. Con la lista vacía es **0**: no hubo toques.

Un plan posible: «Recuerdo cuándo fue el último toque que hizo salir agua. Si el toque nuevo llega antes de que pasen 4 segundos, lo cuento y no cambio lo que recuerdo. Si no, abre: lo recuerdo a él». Otro: «Anoto cuándo se corta el agua y comparo cada toque con ese segundo».

- **No puede faltar:** qué se recuerda (el último toque que abrió, o cuándo se corta) y que un toque de más **no** lo cambia.
- **Para destacado:** decir que los 30 metros no hacen falta: el agua depende solo de cuándo se toca el botón.

**2 · Seguir la función.** Devuelve **1**.

| Vuelta | `segundo` | `de_mas` | `anterior` |
|---|---|---|---|
| antes | | 0 | −4 |
| 1 | 2 | 0 | 2 |
| 2 | 5 | 1 | 5 |
| 3 | 9 | 1 | 9 |
| 4 | 20 | 1 | 20 |

La regla también da 1: el 2 abre hasta el 6, el 5 es de más, y el 9 y el 20 abren. Con esta lista coincide.

- **No puede faltar:** `anterior` pasa a 5 en la segunda vuelta, aunque ese toque fue de más.
- **Para destacado:** decir por qué acá no se nota el error. El 9 está a 4 segundos justos del 5 y también a más de 4 del 2, que fue el que abrió: con los dos da lo mismo.

**3 · El contraejemplo más corto.** Tiene **3 toques**. Por ejemplo, con `[0, 3, 5]` se espera 1: el 0 abre hasta el 4, el 3 es de más y el 5 abre. La función devuelve 2, porque compara el 5 con el 3. Sirve cualquier lista de 3 en la que cada toque llegue menos de 4 segundos después del anterior y el tercero, 4 o más después del primero. Ninguna otra de 3 falla.

Con menos no puede fallar. Con ninguno, devuelve 0. Con uno, la resta con −4 da 4 o más y no lo cuenta. Con dos, el toque anterior al segundo es el primero, que siempre abre: comparar con él es lo correcto. Hace falta que haya un toque de más en el medio.

- **No puede faltar:** el motivo para 0, 1 y 2 toques. «Probé varias de dos y andan» no alcanza.

**4 · Escribir o corregir.** Solo un toque que abre tiene que quedar recordado:

```python
def toques_de_mas(toques):
    de_mas = 0
    abrio = -4
    for segundo in toques:
        if segundo - abrio < 4:
            de_mas = de_mas + 1
        else:
            abrio = segundo
    return de_mas
```

Otra que también cumple, con el segundo en que se corta el agua:

```python
def toques_de_mas(toques):
    de_mas = 0
    corte = 0
    for segundo in toques:
        if segundo < corte:
            de_mas = de_mas + 1
        else:
            corte = segundo + 4
    return de_mas
```

La tuya tiene que dar esto en todas:

| Lista | Esperado |
|---|---|
| `[]` | 0 |
| `[0, 1]` | 1 |
| `[0, 4]` | 0 |
| `[0, 5, 8]` | 1 |
| `[2, 3, 4, 5, 6, 7]` | 4 |

- **Un arreglo que parece bueno y falla:** empezar el nombre que recuerda en 0 en lugar de −4. Con `[0]` cuenta el primer toque como de más.

**5 · Defender y predecir.** Una defensa para la primera función: después de cada vuelta, `abrio` es el último toque que hizo salir agua y `de_mas` es la cantidad de toques de más ya vistos. Antes de empezar no hubo ninguno, y el −4 hace que el primer toque abra aunque sea en el 0. En cada vuelta, si pasaron menos de 4 segundos desde `abrio`, sale agua: se cuenta y `abrio` queda igual. Si no, ya se cortó: ese toque abre y se lo recuerda. Al terminar se vieron todos.

- **No puede faltar:** una razón que valga para cualquier lista permitida, no una lista de pruebas. Puede ser algo que es cierto al terminar cada vuelta u otro argumento que cubra todos los casos.

El cambio da 3 y no 0. Con el 0, la resta es 0 − (−4) = 4, y `4 <= 4` es verdadero: hasta el primer toque se cuenta. Con el 4 da 4 y se cuenta. Con el 9 da 5 y no. Con el 13 da 4 y se cuenta. Quien predijo 2 vio las distancias entre toques y le faltó la del primero con el −4. Equivocarse no baja el criterio si explicás dónde.

- **Para destacado:** decir qué no muestra esa corrida. Habla de una lista donde tres restas dan 4 justo. Si ninguna resta da 4, el cambio no se nota, y eso no querría decir que da lo mismo.

---

## Caso B · Los guantes perdidos

Un club junta en una caja los guantes que la gente pierde. Todos son grises. En una lista están los talles de los guantes izquierdos y en otra, los de los derechos.

Quien cuida la caja pide: **«Decime cuántos pares se pueden armar, como máximo»**. Un par es un guante izquierdo y uno derecho del mismo talle. Cada guante puede estar en un solo par.

Los talles son números enteros. Las listas vienen en cualquier orden, pueden tener repetidos y pueden estar vacías.

Alguien del club escribió esta función:

```python
def pares(izquierdos, derechos):
    cuenta = 0
    for talle in izquierdos:
        if talle in derechos:
            cuenta = cuenta + 1
    return cuenta
```

1. **Entender y planear.** Sin mirar la función, calculá qué hay que responder con izquierdos `[6, 7, 9, 9]` y derechos `[9, 7, 8, 9]`, y también sin ningún izquierdo y con derechos `[8]`. Mostrá cómo lo sabés. Después escribí un plan en pasos, sin código, que sirva para cualquier par de listas. Decí qué hay que recordar o marcar mientras se recorre.
2. **Seguir la función.** Seguí a mano `pares([6, 8, 9, 7], [7, 6, 5])`. Hacé una tabla con una fila por vuelta y anotá cuánto valen `talle`, la condición del `if` y `cuenta` al terminarla. Decí qué devuelve. Calculá aparte lo que pide la regla, con la cuenta a la vista, y decí si coincide.
3. **El contraejemplo más corto.** La función no cumple el pedido. Encontrá dos listas con las que falle, con la menor cantidad posible de guantes entre las dos. Escribí lo esperado y lo que devuelve, con las cuentas. Explicá por qué con menos guantes no puede fallar.
4. **Escribir o corregir.** Escribí entera una función que cumpla el pedido: puede ser esta corregida u otra. Seguila a mano con tu contraejemplo y con otras dos entradas, una de ellas límite. Anotá lo esperado antes de seguirla.
5. **Defender y predecir.** Tiene dos partes:
   - Explicá por qué tu función cumple con **cualquier** par de listas permitido, no solo con las que probaste.
   - Volvé a la función original, sin tu corrección. `pares([7, 7, 8], [7, 8, 8, 8])` devuelve 3. Alguien da vuelta las listas y llama `pares([7, 8, 8, 8], [7, 7, 8])`. Predecí qué devuelve y escribí el motivo. Lo comprobás en «Para comparar».

### Para comparar (B)

**El dato nuevo.** `pares([7, 8, 8, 8], [7, 7, 8])` devuelve 4. Antes de seguir leyendo, escribí si acertaste y explicá, siguiendo las vueltas, de dónde sale ese resultado.

**1 · Entender y planear.** Con `[6, 7, 9, 9]` y `[9, 7, 8, 9]` son **3**: uno de talle 7 y dos de talle 9. El 6 y el 8 quedan sueltos. Sin izquierdos es **0**: a cada par le hace falta uno.

Un plan posible: «Cuento cuántos derechos hay de cada talle. Por cada izquierdo, miro si queda alguno de su talle. Si queda, sumo un par y descuento ese derecho». Otro: «Por cada talle, cuento izquierdos y derechos, me quedo con la cantidad más chica y sumo». Otro: «Tacho un derecho cada vez que lo uso».

- **No puede faltar:** que un guante usado ya no está disponible, o que de cada talle manda la cantidad más chica.
- **Para destacado:** decir que el color no hace falta: todos son iguales en eso, y el par depende solo del talle y del lado.

**2 · Seguir la función.** Devuelve **2**.

| Vuelta | `talle` | `talle in derechos` | `cuenta` |
|---|---|---|---|
| antes | | | 0 |
| 1 | 6 | `True` | 1 |
| 2 | 8 | `False` | 1 |
| 3 | 9 | `False` | 1 |
| 4 | 7 | `True` | 2 |

La regla también da 2: un par de talle 6 y uno de talle 7. Con estas listas coincide.

- **No puede faltar:** las cuatro vueltas, también las dos en que `cuenta` no cambia.
- **Para destacado:** decir por qué acá no se nota el error. Ningún talle se repite entre los izquierdos, así que ningún derecho se usa dos veces.

**3 · El contraejemplo más corto.** Tiene **3 guantes**: dos izquierdos y un derecho, todos del mismo talle. Por ejemplo, con `[7, 7]` y `[7]` se espera 1 y la función devuelve 2. Cambia solo el talle: con otra forma de repartir 3 guantes no falla.

Con menos no puede fallar. Para contar de más, dos izquierdos tienen que usar el mismo derecho, y eso ya son 3 guantes. De menos no cuenta nunca: cada izquierdo que entra en un par encuentra su talle en la otra lista.

- **No puede faltar:** el motivo para 0, 1 y 2 guantes. También vale revisarlos: si una lista está vacía da 0, y con uno de cada lado da 1 si el talle coincide y 0 si no.

**4 · Escribir o corregir.** Hay que recordar cuántos derechos quedan:

```python
def pares(izquierdos, derechos):
    quedan = {}
    for talle in derechos:
        if talle in quedan:
            quedan[talle] = quedan[talle] + 1
        else:
            quedan[talle] = 1
    cuenta = 0
    for talle in izquierdos:
        if talle in quedan and quedan[talle] > 0:
            cuenta = cuenta + 1
            quedan[talle] = quedan[talle] - 1
    return cuenta
```

Otra que también cumple, con la cantidad más chica de cada talle:

```python
def cuantos(lista, buscado):
    veces = 0
    for talle in lista:
        if talle == buscado:
            veces = veces + 1
    return veces
def pares(izquierdos, derechos):
    vistos = []
    cuenta = 0
    for talle in izquierdos:
        if talle not in vistos:
            vistos.append(talle)
            a = cuantos(izquierdos, talle)
            b = cuantos(derechos, talle)
            if a < b:
                cuenta = cuenta + a
            else:
                cuenta = cuenta + b
    return cuenta
```

También vale sacar de la lista de derechos cada guante usado. Si lo hacés sobre la lista recibida y no sobre una copia, esa lista queda cambiada para quien llamó a la función: aclaralo.

La tuya tiene que dar esto en todas:

| Izquierdos | Derechos | Esperado |
|---|---|---|
| `[]` | `[]` | 0 |
| `[6]` | `[7]` | 0 |
| `[7]` | `[6, 7]` | 1 |
| `[6, 6, 7]` | `[7, 7, 6]` | 2 |
| `[7, 7, 7, 7]` | `[7, 7, 7]` | 3 |

- **Un arreglo que parece bueno y falla:** contar cada talle una sola vez. Con cuatro izquierdos y tres derechos de talle 7 da 1 en lugar de 3.

**5 · Defender y predecir.** Una defensa para la primera función: después de cada vuelta del segundo bucle, `cuenta` es la cantidad de pares ya armados y `quedan` dice cuántos derechos de cada talle siguen libres. Antes de empezar vale: no hay pares y están todos libres. En cada vuelta, si queda uno del talle, se arma un par y se descuenta. Si no queda, ese izquierdo no puede ir con nadie. Un derecho solo sirve para su talle, así que usarlo no le quita nada a los otros talles, y por eso es el máximo.

- **No puede faltar:** por qué ningún guante se usa dos veces y por qué no se pierde ningún par posible.

Dar vuelta las listas da 4 y no 3. Ahora el bucle recorre cuatro guantes, y los cuatro talles, 7, 8, 8 y 8, están en la otra lista. El único 8 de la segunda lista se usa tres veces. Lo pedido es 2 en los dos órdenes. Quien predijo 3 pensó que el orden no importa: vale para el pedido y no para esta función. Equivocarse no baja el criterio si explicás dónde.

- **Para destacado:** decir qué no muestra esa corrida. Que dos llamadas den distinto prueba que alguna está mal. Que den igual no prueba que estén bien: con `[7, 7, 8]` y `[7, 8, 8]` devuelve 3 en los dos órdenes, y se esperaba 2.

---

## Caso B2 · El recorrido por el mercado (otro día)

Un mercado ofrece un recorrido de 90 minutos en varios idiomas. Cada guía habla un solo idioma y lleva **hasta dos personas**, que tienen que hablar ese idioma. Cada visitante habla un solo idioma.

Quien organiza pide: **«Decime cuántas personas consiguen guía, como máximo»**.

En una lista están los idiomas de quienes guían y en otra, los de quienes visitan. Vienen en cualquier orden, pueden tener repetidos y pueden estar vacías.

Alguien escribió esta función:

```python
def con_guia(guias, visitas):
    lugares = {}
    for idioma in guias:
        lugares[idioma] = 2
    cuenta = 0
    for idioma in visitas:
        if idioma in lugares and lugares[idioma] > 0:
            cuenta = cuenta + 1
            lugares[idioma] = lugares[idioma] - 1
    return cuenta
```

1. **Entender y planear.** Sin mirar la función, calculá qué hay que responder con guías `["portugués", "francés"]` y visitas `["francés", "inglés", "portugués", "francés", "francés"]`, y también sin guías y con visitas `["francés"]`. Mostrá cómo lo sabés. Después escribí un plan en pasos, sin código, que sirva para cualquier par de listas. Decí qué hay que recordar o marcar mientras se recorre.
2. **Seguir la función.** Seguí a mano `con_guia(["francés", "inglés"], ["inglés", "italiano", "inglés", "francés", "inglés"])`. Hacé una tabla con una fila por vuelta del segundo bucle y anotá cuánto valen `idioma`, `cuenta` y cada lugar de `lugares` al terminarla. Decí qué devuelve. Calculá aparte lo que pide la regla, con la cuenta a la vista, y decí si coincide.
3. **El contraejemplo más corto.** La función no cumple el pedido. Encontrá dos listas con las que falle, con la menor cantidad posible de personas entre las dos. Escribí lo esperado y lo que devuelve, con las cuentas. Explicá por qué con menos personas no puede fallar.
4. **Escribir o corregir.** Escribí entera una función que cumpla el pedido: puede ser esta corregida u otra. Seguila a mano con tu contraejemplo y con otras dos entradas, una de ellas límite. Anotá lo esperado antes de seguirla.
5. **Defender y predecir.** Tiene dos partes:
   - Explicá por qué tu función cumple con **cualquier** par de listas permitido, no solo con las que probaste.
   - Volvé a la función original, sin tu corrección. Con guías `["francés", "alemán"]` y visitas `["francés", "francés", "francés", "francés", "alemán"]` devuelve 3. Alguien cambia `> 0` por `>= 0`. Predecí qué devuelve ahora con esas listas y escribí el motivo. Lo comprobás en «Para comparar».

### Para comparar (B2)

**El dato nuevo.** Con el cambio, la función devuelve 4 con esas listas. Antes de seguir leyendo, escribí si acertaste y explicá, siguiendo las vueltas, de dónde sale ese resultado.

**1 · Entender y planear.** Son **3**: dos de las tres que hablan francés y la que habla portugués. La que habla inglés no tiene guía. Sin guías es **0**: nadie puede llevar a nadie.

Un plan posible: «Por cada guía, sumo 2 lugares a su idioma. Por cada visitante, miro si queda un lugar en su idioma. Si queda, cuento a esa persona y descuento el lugar». Otro: «Por cada idioma, comparo el doble de guías con la cantidad de visitantes, me quedo con lo más chico y sumo».

- **No puede faltar:** que los lugares de un idioma son 2 por cada guía que lo habla, y que cada lugar se ocupa una sola vez.
- **Para destacado:** decir que los 90 minutos no hacen falta: importan solo los idiomas y los dos lugares por guía.

**2 · Seguir la función.** Devuelve **3**.

| Vuelta | `idioma` | `cuenta` | lugares de francés | lugares de inglés |
|---|---|---|---|---|
| antes | | 0 | 2 | 2 |
| 1 | inglés | 1 | 2 | 1 |
| 2 | italiano | 1 | 2 | 1 |
| 3 | inglés | 2 | 2 | 0 |
| 4 | francés | 3 | 1 | 0 |
| 5 | inglés | 3 | 1 | 0 |

La regla también da 3: dos que hablan inglés y una que habla francés. Con estas listas coincide.

- **No puede faltar:** que en la última vuelta no queda lugar de inglés y nada cambia.
- **Para destacado:** decir por qué acá no se nota el error. Ningún idioma se repite en la lista de guías, así que ninguno pierde lugares.

**3 · El contraejemplo más corto.** Tiene **5 personas**: dos guías y tres visitantes, todas del mismo idioma. Por ejemplo, con `["francés", "francés"]` y `["francés", "francés", "francés"]` se espera 3 y la función devuelve 2. Cambia solo el idioma: con otra forma de repartir 5 personas no falla.

Con menos no puede fallar. El error es que, cuando un idioma aparece por segunda vez en la lista de guías, no se agregan lugares: se vuelve a poner 2. Para que exista hacen falta dos guías del mismo idioma, y para que se note, más de dos visitantes que lo hablen. Son 2 + 3 = 5.

- **No puede faltar:** las dos condiciones, un idioma repetido en la lista de guías y más de dos visitantes que lo hablen, con su motivo.

**4 · Escribir o corregir.** Cada guía tiene que sumar lugares:

```python
def con_guia(guias, visitas):
    lugares = {}
    for idioma in guias:
        if idioma in lugares:
            lugares[idioma] = lugares[idioma] + 2
        else:
            lugares[idioma] = 2
    cuenta = 0
    for idioma in visitas:
        if idioma in lugares and lugares[idioma] > 0:
            cuenta = cuenta + 1
            lugares[idioma] = lugares[idioma] - 1
    return cuenta
```

Otra que también cumple, con la cantidad más chica de cada idioma:

```python
def cuantos(lista, buscado):
    veces = 0
    for idioma in lista:
        if idioma == buscado:
            veces = veces + 1
    return veces
def con_guia(guias, visitas):
    vistos = []
    cuenta = 0
    for idioma in visitas:
        if idioma not in vistos:
            vistos.append(idioma)
            hay = cuantos(guias, idioma) * 2
            piden = cuantos(visitas, idioma)
            if hay < piden:
                cuenta = cuenta + hay
            else:
                cuenta = cuenta + piden
    return cuenta
```

La tuya tiene que dar esto en todas:

| Guías | Visitas | Esperado |
|---|---|---|
| `[]` | `[]` | 0 |
| `["francés"]` | `["inglés", "francés"]` | 1 |
| `["francés", "inglés"]` | `["inglés"]` | 1 |
| `["francés", "inglés"]` | tres veces `"francés"` | 2 |
| `["francés", "inglés"]` | `["francés", "francés", "francés", "inglés"]` | 3 |
| `["francés", "francés"]` | tres veces `"francés"` | 3 |
| tres veces `"francés"` | siete veces `"francés"` | 6 |

- **Un arreglo que parece bueno y falla:** sumar 1 en lugar de 2 cuando el idioma ya estaba. Con dos guías y tres visitantes de francés da 3, que está bien, y con tres guías y siete visitantes da 4 en lugar de 6.

**5 · Defender y predecir.** Una defensa para la primera función: al terminar el primer bucle, `lugares` tiene 2 por cada guía de ese idioma. Después de cada vuelta del segundo, `cuenta` es la cantidad de personas ya ubicadas y `lugares` dice cuántos quedan libres. En cada vuelta, si queda uno, esa persona lo ocupa y se descuenta. Si no queda, nadie más puede llevarla. Un lugar solo sirve para su idioma, así que ocuparlo no le quita nada a los otros, y por eso es el máximo.

- **No puede faltar:** por qué ningún lugar se ocupa dos veces y por qué no queda nadie afuera habiendo lugar en su idioma.

El cambio da 4 y no 3. Los lugares de francés pasan por 2, 1 y 0. Con `>= 0`, en 0 todavía acepta a una persona más y quedan en −1. La cuarta encuentra −1 y no entra. Son 3 de francés y 1 de alemán. Quien predijo 5 supuso que ya nadie quedaba afuera, y quien predijo 3, que el 0 no contaba. Equivocarse no baja el criterio si explicás dónde.

- **Para destacado:** decir qué no muestra esa corrida. En alemán el cambio no se nota, porque ahí no se llenaron los lugares. Con pocas personas la función cambiada parece andar bien.
