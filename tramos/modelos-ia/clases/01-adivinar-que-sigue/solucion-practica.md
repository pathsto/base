# Compará tu registro y tus cuentas

Las salidas son de Python 3.14.3, y con 3.11.11 fueron las mismas.

## 1. El registro

Tu tabla no puede coincidir con esta, porque el texto es otro. Mirá la forma. Es un registro **inventado**, de diez palabras, sobre un texto también inventado: «El colectivo venía lleno. Una señora subió con **una caja enorme y pidió permiso para pasar. Nadie se** movió. Entonces la caja ladró».

| Nº | 1.ª | 2.ª | 3.ª | Decía | Intentos |
| --- | --- | --- | --- | --- | --- |
| 1 | un | una | su | una | 2 |
| 2 | bolsa | valija | nena | caja | +3 |
| 3 | de | grande | y | enorme | +3 |
| 4 | y | de | en | y | 1 |
| 5 | se | empezó | la | pidió | +3 |
| 6 | permiso | ayuda | un | permiso | 1 |
| 7 | para | y | al | para | 1 |
| 8 | pasar | sentarse | bajar | pasar | 1 |
| 9 | El | La | Un | Nadie | +3 |
| 10 | se | la | le | se | 1 |

Recuento: 1, cinco veces; 2, una; 3, ninguna; +3, cuatro; vista, ninguna. Suma 10.

**Controlá tu tabla:**

- Las cinco cantidades suman las palabras que jugaste: 20, o entre 15 y 19 si cerraste a los 30 minutos.
- En cada fila con 1, 2 o 3, la palabra de «Decía» está justo en esa columna.
- Ninguna fila repite una candidata.
- Las candidatas estaban escritas antes de destapar. Si no te acordás, poné «vista».

Un registro con muchos +3 está bien hecho si cumple esto. **No demuestra** que juegues mal ni que el texto sea raro: son pocas palabras de un solo texto.

## 2. La palabra siguiente

En el ejemplo, la palabra 11 viene después de «Nadie se»: movió 8, corrió 6, levantó 5, quejó 3, sentó 3, la 0. Decía «movió».

- **Si la tuya tenía un puntaje alto,** la tabla no quedó demostrada. **Si tenía uno bajo,** tampoco quedó refutada. Un caso no alcanza para ninguna de las dos cosas.
- **Si no estaba,** tu tabla no le daba ningún puntaje. Un programa con una lista fija de opciones tiene el mismo problema.
- **Mucha duda:** la fila 9. Después de un punto puede empezar casi cualquier oración. **Casi ninguna:** la 7. Después de «pidió permiso», «para» es muy esperable, aunque podía terminar la oración o seguir «y».
- **De dónde salen:** son puntajes decididos por una persona. No hay una cuenta que se pueda repetir con otros ejemplos, aunque te hayas guiado por todo lo que leíste en tu vida.

## 3. El taller, a mano

Hoy es miércoles, así que mañana es jueves.

| Día | De los ejemplos | De la regla | Puntaje |
| --- | --- | --- | --- |
| lunes | 0 | | 0 |
| martes | 3 | | 3 |
| miércoles | 0 | | 0 |
| jueves | 2 | +2 | 4 |
| viernes | 4 | | 4 |
| sábado | 2 | | 2 |
| domingo | 1 | pasa a 0 | 0 |

Suman 12. Jueves y viernes empatan en 4, y sugiere **jueves**, que está antes.

**De quién es cada cosa.** Ejemplos: a y c. Persona: b, d, e y f. Los dos ceros son distintos: a «lunes» no lo dice ningún mensaje; a «domingo» lo dice uno, y la regla lo lleva a 0. En e, el puntaje sale de la cuenta, pero que cada mensaje valga 1 lo decidió alguien.

**Hoy es sábado.** Mañana es domingo. Jueves pierde los 2 y queda en 2. Domingo suma 1 + 2 = 3 y después pasa a 0. Sugiere **viernes**, solo, con 4. Si dijiste que solo cambia el puntaje de jueves, está bien: el de domingo sigue en 0. Lo que cambia en esa fila es la columna de la regla.

**Dos «viernes» por dos «miércoles», otra vez miércoles.** Se mueven viernes, de 4 a 2, y miércoles, de 0 a 2. Los demás ejemplos no cambian. Los +2 de jueves y el 0 de domingo quedan fijos, porque son reglas. Sugiere **jueves**, ahora sin empate: 4 contra 3 de martes.

## 4. El programa del taller

Los huecos son `total = total + 2` y `total = 0`.

```python
ejemplos = ["viernes", "martes", "viernes", "sábado", "jueves", "viernes",
            "martes", "sábado", "viernes", "domingo", "jueves", "martes"]
semana = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
siguiente = "jueves"

def contar(ejemplos, opcion):
    veces = 0
    for e in ejemplos:
        if e == opcion:
            veces = veces + 1
    return veces

def puntaje(ejemplos, siguiente, opcion):
    total = contar(ejemplos, opcion)
    if opcion == siguiente:
        total = total + 2
    if opcion == "domingo":
        total = 0
    return total

tabla = {}
for opcion in semana:
    tabla[opcion] = puntaje(ejemplos, siguiente, opcion)
    print(opcion, tabla[opcion])

mejor = "lunes"
for opcion in semana:
    if tabla[opcion] > tabla[mejor]:
        mejor = opcion

print("Sugiere:", mejor)
```

```text
lunes 0
martes 3
miércoles 0
jueves 4
viernes 4
sábado 2
domingo 0
Sugiere: jueves
```

- **El empate.** Con `>=` sugiere `viernes`. Los siete puntajes son los mismos. Cambió la manera de desempatar, que escribió una persona. La sugerencia no salió solo de los ejemplos.
- **El orden de las reglas.** Con `siguiente = "domingo"`, el original da `domingo 0`. Con los `if` al revés da `domingo 2`: primero pasa a 0 y después suma 2. El original cumple el pedido. Las dos versiones sugieren `viernes`, así que mirando solo la última línea no se nota la falla.
- **La prueba.** «Jueves» pasa de 4 a 5. Los ejemplos pasan de 2 a 3 y el +2 queda fijo: la línea agregada pasa de `2 4` a `3 5`. Ahora sugiere `jueves` sin empate.

**No demuestra** que el jueves la bici vaya a estar lista. El programa no sabe nada de la bici: cuenta mensajes y aplica reglas.

## 5. El programa del bar

Salen `mesa 4`, `porción 5` y `silla 3`.

| Opción | De `pedidos` | De `aprendido` | Puntaje |
| --- | --- | --- | --- |
| mesa | 3 | 1 | 4 |
| porción | 2 | 3 | 5 |
| silla | 1 | 2 | 3 |

Los nombres confunden: `regla` cuenta ejemplos y `aprendido` tiene números fijos.

**Un dictamen posible.** No la firmaría. Una parte del puntaje sale de los pedidos, pero «porción» no queda primera por ellos: en los pedidos gana «mesa», 3 contra 2. Queda primera por el 3 que está escrito en `aprendido`. Prueba: vacío la lista, `pedidos = []`. Si «porción» fuera primera por los pedidos, dejaría de serlo. Predigo `mesa 1`, `porción 3` y `silla 2`. Lo corrí y da eso: sigue primera sin ningún pedido. Leyendo este programa no sé de dónde salió ese diccionario. Alguien pudo inventarlo o copiarlo de otra cuenta. Lo que sí sé es que los pedidos no lo cambian.

También vale otro cambio en los datos si predijiste un número, separaste las dos partes y dijiste qué resultado te haría firmar la frase. Agregar dos «silla», por ejemplo, muestra que los pedidos cuentan, pero no explica por qué «porción» está primera. No alcanza con decir que «es una regla porque está escrito»: también está escrita la lista de pedidos.

> **Fuente:** el registro, los casos y los programas son propios.
