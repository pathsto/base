# Una resolución de los cascos

Tu plan y tus listas pueden ser otros. Lo que tiene que coincidir son los números esperados y las razones.

## 1. El plan

**Entender.** Entran movimientos en orden. Sale una cantidad de cascos, de 0 en adelante. No importa quién se los lleva. El orden sí importa: `[2, -2]` necesita 0 y `[-2, 2]` necesita 2, con los mismos números.

**Casos chicos.** «Niveles» es cuántos cascos habría después de cada movimiento si se abriera con 0 y se pudiera deber.

| Lista | Niveles | Mínimo | Con uno menos |
| --- | --- | --- | --- |
| `[-2]` | −2 | 2 | Con 1, el retiro de 2 se queda corto |
| `[2, -2]` | 2, 0 | 0 | No hay menos que 0 |
| `[4, -6, 3]` | 4, −2, 1 | 2 | Con 1 hay 5 para un retiro de 6 |
| `[-3, 2, -4, 5, -2]` | −3, −1, −5, 0, −2 | 5 | Con 4 quedan 3 para el retiro de 4 |
| `[]` | ninguno | 0 | No hay menos que 0 |

Con la lista vacía, el pedido alcanza para decidir: no hay retiros, así que con 0 ninguno se queda corto.

**Los tres atajos.**

| Atajo | Lista que lo descarta | Da | Se espera | Cómo falla |
| --- | --- | --- | --- | --- |
| Sumar todo | `[-2, 2]` | 0 | 2 | De menos: el final esconde lo que pasó en el medio. Nunca pide de más |
| El retiro más grande | `[-1, -1]` | 1 | 2 | De menos: dos retiros seguidos se juntan |
| El retiro más grande | `[5, -4]` | 4 | 0 | De más: no ve la devolución de antes |
| Sumar los retiros | `[2, -2]` | 2 | 0 | De más: no ve la devolución. Nunca pide de menos |

**Un plan.** Suponé que abrís con 0 y que podés deber. Llevá dos números: cuántos cascos hay ahora y cuál fue la cantidad más baja, contando el 0 del principio. Con cada movimiento actualizá el primero y después el segundo. Al final, abrí con lo que falta para que el punto más bajo quede en 0. Hay otro igual de bueno: abrí con 0 y, cada vez que un retiro se quede corto, agregá los que faltan y seguí desde 0. Al final, abrí con todos los que agregaste.

**Cinco listas posibles:** `[-1]`, la más corta con un retiro; `[-3, 2, -4, 5, -2]`, con el punto más bajo en el medio; `[3, -1, -4]`, con el punto más bajo al final; `[5, -4]`, que nunca baja de 0; y `[-1, -1]`, con retiros seguidos. Se espera 1, 5, 2, 0 y 2.

## 2. El programa ajeno

Con `[6, -2, -5, 4, -3]` los niveles son 6, 4, −1, 3 y 0. Se espera 1.

| Vuelta | `m` | `hay` después de la línea 5 | ¿Entra en el `if`? | `sumados` al terminar |
| --- | --- | --- | --- | --- |
| 1 | 6 | 6 | no | 0 |
| 2 | −2 | 4 | no | 0 |
| 3 | −5 | −1 | sí | 1 |
| 4 | 4 | 3 | no | 1 |
| 5 | −3 | 0 | no | 1 |

Devuelve 1.

Que `hay` valga −1 quiere decir que falta un casco: se quisieron llevar uno más de los que había. Solo la vuelta 3 cambió `sumados`. En las otras cuatro alcanzaba con lo que había, también en la última, que deja el armario justo en 0.

Las tres pruebas del mensaje son ciertas: devuelve 2, 2 y 0. Se puede firmar: «Con `[4, -6, 3]`, `[-2, 2]`, `[]` y `[6, -2, -5, 4, -3]` devuelve lo pedido. No probé otras».

## 3. La falla

**Informe.** Entrada: `[-1, -1]`. Se espera 2, «para que ningún retiro se quede corto»: con 1 casco, el segundo retiro no tiene de dónde sacar. Devuelve 3. No hay un contraejemplo más corto: la lista vacía da bien, y con un solo movimiento se devuelve 0 o lo que se retiró.

| Vuelta | `m` | `hay` después de la línea 5 | ¿Entra en el `if`? | `sumados` al terminar |
| --- | --- | --- | --- | --- |
| 1 | −1 | −1 | sí | 1 |
| 2 | −1 | −2 | sí | 3 |

En la vuelta 1 falta un casco y se suma: bien. Con ese casco agregado, el armario queda en 0, y en la vuelta 2 falta **uno** más. La función nunca anotó en `hay` el que agregó. Ve −2 y suma dos: cobra otra vez una deuda que ya estaba paga.

Si contestaste la vuelta 1, también vale: ahí `hay` queda en −1 y, con el casco agregado, tendría que quedar en 0. La vuelta 2 es la primera en la que `sumados` da mal. Con otra lista, son la primera y la segunda vuelta con un nivel negativo.

**Con qué listas falla.** Con las que tienen dos o más niveles negativos, contando desde 0. No hace falta que sean dos retiros: con `[-2, 1]` los niveles son −2 y −1, se espera 2 y devuelve 3. Tampoco alcanza con tener dos retiros: `[6, -2, -5, 4, -3]` tiene tres y da bien, porque un solo nivel es negativo. Las tres pruebas del mensaje tenían un nivel negativo o ninguno. Cuando falla, pide de más.

Con `[-3, 2, -4, 5, -2]` se espera 5 y devuelve 11: `sumados` pasa por 3, 4, 9, 9 y 11.

**Las propuestas.**

| Propuesta | `[-1, -1]` | `[-2, 1]` | `[-3, 2, -4, 5, -2]` | Qué pasa |
| --- | --- | --- | --- | --- |
| A | 2 | 1 | 2 | No corrige. Se queda con la última deuda, no con la más grande |
| B | 2 | 2 | 5 | Corrige. Después de sumar los que faltan, el armario queda en 0 |
| C | 2 | 2 | 5 | Corrige. Se queda con la deuda más grande |

A arregla `[-1, -1]`, donde la última deuda es también la más grande. Quien prueba solo su contraejemplo la acepta. Por eso se vuelven a hacer todas las pruebas.

B y C valen las dos. B hace lo que contaba el autor. Esta es B:

```python
def abrir(movimientos):
    hay = 0
    sumados = 0
    for m in movimientos:
        hay = hay + m
        if hay < 0:
            sumados = sumados - hay
            hay = 0
    return sumados
print(abrir([-1, -1]), 2)
print(abrir([-2, 1]), 2)
print(abrir([-3, 2, -4, 5, -2]), 5)
print(abrir([3, -1, -4]), 2)
print(abrir([5, -4]), 0)
print(abrir([-1]), 1)
print(abrir([4, -6, 3]), 2)
print(abrir([-2, 2]), 2)
print(abrir([]), 0)
print(abrir([6, -2, -5, 4, -3]), 1)
```

Salen `2 2`, `2 2`, `5 5`, `2 2`, `0 0`, `1 1`, `2 2`, `2 2`, `0 0` y `1 1`.

**La defensa de B.** La frase es: «Para los movimientos ya recorridos, `sumados` es el mínimo con el que hay que abrir, y `hay` es lo que quedaría en el armario abriendo con esa cantidad».

- **Empieza.** Sin movimientos, el mínimo es 0 y quedan 0.
- **Sigue, si el retiro nuevo alcanza o es una devolución.** Lo que servía sigue sirviendo, y con menos ya se quedaba corto un retiro anterior. `hay` queda al día.
- **Sigue, si se queda corto.** Faltan algunos cascos. Abrir con esos de más sube todos los momentos por igual: los anteriores siguen bien y este queda justo en 0. Con uno menos, este retiro se queda corto. `sumados` es el mínimo nuevo y `hay` es 0.
- **Termina.** La lista tiene una cantidad fija de movimientos y cada vuelta usa uno.
- **Entonces.** Al salir, la frase vale para el día entero.

**Las dos mitades** están adentro de la frase. Alcanza, porque ningún momento queda por debajo de 0. Con uno menos no, porque la última vez que se sumó, el armario quedó en 0 justo: con uno menos habría faltado uno. Si nunca se sumó, devuelve 0 y no hay menos que 0.

Si elegiste C, la frase cambia: «`hay` es el nivel contando desde 0 y `sumados` es la deuda más grande que hubo». Empieza: sin movimientos, las dos son 0. Sigue: si el nivel nuevo es la deuda más grande, se guarda. Si no, la anterior sigue siendo la más grande. Las dos mitades son las de `abrir_b`, en la parte 4: es el mismo plan.

**Qué queda sin probar.** Que el club anote los movimientos en el orden en que pasaron. Si la lista está mal anotada, la función contesta bien otra pregunta.

## 4. La otra versión y el costo

| Vuelta | `m` | `nivel` después de la línea 5 | `minimo` al terminar |
| --- | --- | --- | --- |
| 1 | −3 | −3 | −3 |
| 2 | 2 | −1 | −3 |
| 3 | −4 | −5 | −5 |
| 4 | 5 | 0 | −5 |
| 5 | −2 | −2 | −5 |

Devuelve 5. **Se autoriza,** y la razón contesta la duda del club. `nivel` no dice cuántos cascos hay. Dice cuántos hay por encima o por debajo de los que había al abrir. Abrir con más cascos sube todos los niveles por igual:

- **Alcanza.** Abriendo con 5, el momento más bajo queda en 0 y los demás, en 0 o más.
- **Con uno menos no.** Ese momento quedaría en −1.

Da lo mismo que la función corregida con todas las listas de esta página. La razón es la que permite decir «con cualquiera».

**El pedido nuevo.**

| Propuesta | `[-3, 2, -4, 5, -2]` | `[5, -4]` |
| --- | --- | --- |
| Lo esperado | 7 | 2 |
| D | 7 | 2 |
| E | 5 | 2 |

**Cumple D.** Dos cascos más al abrir son dos más en cada momento: el más bajo pasa de 0 a 2. Con uno menos quedaría en 1. **E no cumple.** Solo hace que nunca se abra con menos de 2. Con la primera lista abre con 5 y en la vuelta 3 el armario queda en 0. Con `[5, -4]` no se nota, porque ese día se podía abrir con 0.

**La tercera persona** llega a la misma respuesta: mira los mismos niveles. Lo que cambia es el trabajo.

| Movimientos | Una sola vez | Volviendo al principio |
| --- | --- | --- |
| 4 | 4 | 1 + 2 + 3 + 4 = 10 |
| 8 | 8 | 36 |
| 16 | 16 | 136 |

Es el pasillo de la segunda lectura con otra ropa. No es un error: el pedido no dice nada del trabajo. Se lo comentaría al club como una mejora. En papel, con 16 movimientos, se nota.

Los programas, las tablas y las razones son propios.
