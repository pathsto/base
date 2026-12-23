# La fiesta del salón

**Ayuda permitida: documentación.** Las cuatro lecturas y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/index.html). Las cuentas a mano y las predicciones van sin ayuda. La charla, los programas y los modelos son ficticios.

**Dónde se corre.** En tu computadora, con Python 3 y sin instalar bibliotecas. Guardá el programa en un archivo `ventana.py`. En una terminal abierta en esa carpeta, corré `python3 ventana.py`, o `py ventana.py` en Windows. **Si no podés correrlo**, hacé las partes 1, 2 y 6 en papel; en las partes 3, 4 y 5 predecí, hacé las cuentas con calculadora y compará con las salidas de la solución. Anotá que no lo corriste.

**Redondeo.** Dos decimales en las memorias y tres en las veces. Una diferencia en el último vale. El programa usa punto y puede mostrar menos decimales: `3.98` es 3,980 y `28.0` es 28,00.

**Podés hacerla en varias sesiones.** Los mejores cortes son al terminar la parte 2 y al terminar la parte 4.

## 1. Cinco turnos a mano (20 min)

Cada palabra es un token. El programa de chat manda en cada pedido todos los mensajes anteriores y la pregunta nueva.

| Turno | Pregunta | Respuesta |
| --- | --- | --- |
| 1 | la fiesta es el sábado y somos veinte personas con dos bebés | recordá que el salón cierra a las diez |
| 2 | queremos poner música y comida fría | hay parlantes en el armario y lugar en la heladera |
| 3 | quién se ocupa de abrir la puerta | la llave la tiene marta que vive al lado |
| 4 | podemos usar el patio también | sí pero si llueve hay que entrar las mesas y sillas |
| 5 | armá la lista de compras para todos nosotros | compren comida para treinta personas y jugo para los chicos |

Antes de contar, anotá una estimación: ¿la suma de los cinco pedidos va a ser parecida al último pedido, el doble o más?

1. Contá los tokens de cada mensaje.
2. Calculá los cinco pedidos.
3. Escribí por separado el último pedido, la suma de los cinco y la charla completa con la respuesta 5.
4. Rehacé la suma por el otro camino: en cuántos pedidos va cada mensaje.
5. Compará con tu estimación.

**Si las dos sumas no coinciden**, rehacé los pedidos: cada uno es el anterior más la respuesta que volvió y la pregunta nueva. Si siguen distintas, contá de nuevo las palabras de cada mensaje.

**Para retomar:** guardá la tabla con los tokens de cada mensaje. Se usa en las partes 2 y 3.

## 2. Se llena la ventana (20 min)

Ahora la ventana es de 70 tokens y la reserva para la respuesta, de 12.

1. ¿Cuál es el límite? ¿Qué pedidos entran completos?
2. **Programa A: corta lo viejo.** Saca mensajes enteros, desde el más antiguo, hasta que el pedido entra. ¿Qué mensajes quedan afuera en el turno 5? ¿Cuánto mide el pedido? ¿Y la suma de los cinco?
3. **Programa B: resume.** Cambia los turnos 1 y 2 por este texto: `fiesta el sábado con música y comida fría hasta las diez`. ¿Entra? Nombrá dos datos que ya no están.
4. **Programa C: da error.** ¿Qué recibe el modelo en el turno 5?
5. Con el programa A, la respuesta 5 habla de treinta personas. ¿Qué podés afirmar mirando el pedido? ¿Qué no sabés? Proponé una prueba y comprobá que el pedido entre.

**Si dudás de dónde frenar**, después de sacar cada mensaje compará lo que queda con el límite, no con la ventana.

**Para retomar:** guardá los números del programa A. Python tiene que dar lo mismo.

## 3. La misma cuenta con un programa (30 min)

Estas son las piezas que usa. Probá las que no recuerdes.

| Pieza | Qué da |
| --- | --- |
| `"abrir la puerta".split()` | la lista `["abrir", "la", "puerta"]` |
| `len(["abrir", "la", "puerta"])` | `3` |
| `range(len(["abrir", "la", "puerta"]))` | los números 0, 1 y 2: un lugar de la lista por vuelta |
| `mensajes[2][0]` | quién habla en el tercer mensaje: los lugares se cuentan desde 0 |
| `round(2.3456, 2)` | `2.35`: redondea a dos decimales (se usa en las partes 4 y 5) |
| `mensajes[2:]` | la lista sin los dos primeros |
| `mensajes[:2]` | solo los dos primeros |
| `mensaje[0]` y `mensaje[1]` | quién habla y qué dice |

Copiá el programa y reemplazá los tres `____`.

```python
CHARLA = [
    ["persona", "la fiesta es el sábado y somos veinte personas con dos bebés"],
    ["asistente", "recordá que el salón cierra a las diez"],
    ["persona", "queremos poner música y comida fría"],
    ["asistente", "hay parlantes en el armario y lugar en la heladera"],
    ["persona", "quién se ocupa de abrir la puerta"],
    ["asistente", "la llave la tiene marta que vive al lado"],
    ["persona", "podemos usar el patio también"],
    ["asistente", "sí pero si llueve hay que entrar las mesas y sillas"],
    ["persona", "armá la lista de compras para todos nosotros"],
    ["asistente", "compren comida para treinta personas y jugo para los chicos"],
]

def contar(mensajes):
    total = 0
    for mensaje in mensajes:
        total = total + len(mensaje[1].split())
    return total

def recortar(mensajes, limite):
    while contar(mensajes) > limite:
        mensajes = mensajes[____:]
    return mensajes

def seguir(ventana, reserva):
    print("ventana:", ventana, "reserva:", reserva)
    suma = 0
    for i in range(len(CHARLA)):
        if CHARLA[i][0] == "persona":
            completo = CHARLA[:i + 1]
            pedido = recortar(completo, ____)
            suma = suma + ____
            print("pedido:", contar(pedido), "mensajes afuera:", len(completo) - len(pedido))
    print("suma de los pedidos:", suma)

seguir(1000, 12)
seguir(70, 12)
```

Antes de correrlo:

- ¿Por qué `completo` llega hasta `i + 1` y no hasta `i`?
- ¿Qué cinco pedidos esperás en cada llamada?

Corré y compará con las partes 1 y 2.

- **`NameError` con `____`**: queda un espacio sin completar.
- **No termina**: cortalo con Ctrl+C y mirá `recortar`. Si no saca ningún mensaje, el `while` da vueltas para siempre.
- **En el turno 5 da 64**: comparaste con la ventana, sin la reserva.
- **Otro pedido no coincide con el tuyo**: contá de nuevo los mensajes de ese turno. `print(contar([CHARLA[0]]))` muestra cuántos tokens tiene el primero; cambiá el 0 para ver los demás.

Después agregá una línea al final, `print(recortar(CHARLA[:9], 5))`. Predecí qué muestra. ¿Qué tendría que hacer un programa de chat en ese caso?

**Para retomar:** guardá `ventana.py`. Las partes que siguen se agregan al final.

## 4. Pares de la atención (20 min)

1. Dibujá una grilla de 5 filas por 5 columnas. Cada fila es un token; marcá con cuáles se compara si mira a los anteriores y a sí mismo. ¿Cuántas marcas hay?
2. Sin dibujar, calculá los pares con 10 tokens. ¿Cuántas veces más que con 5?
3. Predecí si, con textos más largos, ese número de veces sube, baja o queda igual.

Agregá esto, completá el espacio y corré:

```python
def pares(n):
    cuenta = 0
    for token in range(1, n + 1):
        cuenta = cuenta + ____
    return cuenta

for n in [5, 10, 100, 200, 400]:
    print(n, pares(n), round(pares(2 * n) / pares(n), 3))
```

- `range(1, n + 1)` recorre los números de 1 a n. ¿Con cuántos se compara el token número 3?
- Compará las primeras dos filas con tu grilla y tu cuenta, y las demás con `n * (n + 1) / 2`.
- Alguien quiere bajar los pares a la mitad y propone mandar la mitad de los tokens. ¿Hace falta sacar tantos? Respondé con los números de 200 y 100.

**Si una fila no coincide**, mirá la primera: si 5 no da 15, revisá el espacio que completaste. Si da 15, rehacé tu cuenta.

**Para retomar:** guardá la salida con tu predicción al lado.

## 5. Memoria para guardar los parámetros (25 min)

Una máquina tiene **12 GiB** libres. Hay dos modelos:

| Modelo | Parámetros |
| --- | --- |
| Norte | 7000 millones |
| Sur | 6200 millones |

1. Calculá con calculadora los GB y los GiB de cada uno con 4, 2 y 1 byte por número. Usá 1 GiB = 1.073.741.824 bytes.
2. Marcá en qué casos entran los parámetros. ¿En cuál cambia la respuesta si comparás los GB del modelo con los 12 GiB de la máquina?

Agregá esto, completá y compará. `2 ** 30` es 2 elevado a 30.

```python
def memoria(millones, bytes_por_numero):
    total = millones * 10 ** 6 * bytes_por_numero
    return [round(total / 10 ** 9, 2), round(total / ____, 2)]

for modelo in [["Norte", 7000], ["Sur", 6200]]:
    for b in [4, 2, 1]:
        print(modelo[0], b, memoria(modelo[1], b))
```

Si un número difiere en más que el último decimal, mirá primero por qué dividiste: 10⁹ para GB y 2³⁰ para GiB.

3. Elegí un modelo y sus bytes por número para probar en esa máquina. ¿Qué falta averiguar antes de decir que sirve?
4. La charla pasa de 76 a 152 tokens en el último pedido. ¿Cuáles de estos números cambian: los parámetros, su memoria, los pares de cada atención?

**Para retomar:** guardá la tabla y tu elección antes de abrir el caso que sigue.

## 6. El reglamento que se perdió (20 min)

Caso ficticio. Una cooperativa armó un asistente para sus socios. El primer mensaje de cada charla es el reglamento: 1800 tokens. Después, cada pregunta tiene 100 tokens y cada respuesta, 400. La ventana es de 4000 y la reserva, de 500. El programa reenvía todo y, si no entra, saca mensajes enteros desde el más antiguo.

Hasta la cuarta pregunta, las respuestas respetan el reglamento. Desde la quinta, dan plazos que no figuran ahí. Llega este informe:

> «Cinco preguntas de 100 tokens son 500: estamos lejísimos de los 4000. No es un problema de ventana. El modelo se cansa del reglamento. Pedimos cambiar a uno con el doble de parámetros».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías: tus cuentas, un cambio concreto, la prueba que lo pondría en duda y su límite.

La charla, los programas y los casos son propios.
