# ¿Quién queda cerca de quién?

**Ayuda permitida: documentación.** Las tres lecturas y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/index.html). Podés usar calculadora. Las cuentas a mano y las predicciones van sin ayuda. Todas las notas son ficticias, escritas para esta clase con frases parecidas, para que el efecto se vea en un texto corto.

**Dónde se corre.** En tu computadora, con Python 3 y sin instalar bibliotecas. Guardá el programa en un archivo `vectores.py`. En una terminal abierta en esa carpeta, corré `python3 vectores.py`, o `py vectores.py` en Windows. Si instalaste Python desde [python.org](https://www.python.org/downloads/), también podés abrir el archivo con IDLE y apretar F5. **Si no podés correrlo**, hacé primero las partes 1 y 6 en papel, escribí tus predicciones de las partes 2 a 5 y guardá todo. Recién entonces abrí la solución y compará con sus salidas. Anotá que no lo corriste.

**Redondeo.** Los largos, con cuatro decimales. El parecido, con dos. Una diferencia en el último vale. El programa no escribe los ceros del final: `1.0` es 1,00.

**Podés hacerla en varias sesiones.** Los mejores cortes son al terminar la parte 2 y al terminar la parte 4.

## 1. Tres pares, a mano (30 min)

```text
alguien abre la puerta
alguien cierra la puerta
alguien abre la caja
la lámpara alumbra
```

Ventana 2. Las columnas van en el orden en que aparecen las palabras: `alguien`, `abre`, `la`, `puerta`, `cierra`, `caja`, `lámpara`, `alumbra`.

1. **Antes de contar**, ordená estos tres pares del más parecido al menos parecido: `abre` y `cierra`, `abre` y `puerta`, `puerta` y `lámpara`. Escribí por qué.
2. Escribí los vectores de `abre`, `cierra`, `puerta` y `lámpara`. Controlá la suma de cada uno contra sus vecinas y revisá que `abre` tenga a `puerta` tantas veces como `puerta` a `abre`. Si una suma no coincide, volvé a esa nota y marcá uno y dos lugares a cada lado, sin pasar el borde.
3. Para cada par, calculá el producto, los dos largos y el parecido.
4. Compará con tu orden. ¿Qué columna explica el parecido de `puerta` y `lámpara`?

**Para retomar:** guardá los cuatro vectores y los tres parecidos. El programa tiene que dar lo mismo.

## 2. Completá el programa (35 min)

Estas son las piezas de Python que usa. Probá las que no recuerdes.

| Pieza | Qué da |
| --- | --- |
| `"la gata duerme".split()` | la lista `["la", "gata", "duerme"]` |
| `max(0, -2)` y `min(4, 6)` | `0`, el mayor, y `4`, el menor |
| `range(2, 5)` | recorre 2, 3 y 4, sin el 5 |
| `fila.get("puerta", 0)` | la cuenta de `puerta`, o 0 si no está |
| `list(cuentas)` | la lista de las palabras que tienen fila |
| `math.sqrt(9)` | `3.0`, la raíz cuadrada |
| `round(0.4472, 2)` | `0.45` |
| `p is None` y `p is not None` | si `p` es «no hay dato», y al revés |

Las cuentas van en un diccionario de diccionarios: `cuentas[palabra][vecina]`. Copiá el programa y reemplazá los cuatro `____`.

```python
import math

def contar_vecinas(frases, ventana):
    cuentas = {}
    for frase in frases:
        palabras = frase.split()
        for i in range(len(palabras)):
            if palabras[i] not in cuentas:
                cuentas[palabras[i]] = {}
            fila = cuentas[palabras[i]]
            desde = max(0, i - ventana)
            hasta = min(len(palabras), i + ventana + 1)
            for j in range(desde, hasta):
                if ____:
                    fila[palabras[j]] = fila.get(palabras[j], 0) + 1
    return cuentas

def vector(cuentas, palabra, columnas):
    numeros = []
    for columna in columnas:
        numeros.append(cuentas[palabra].get(columna, 0))
    return numeros

def producto(a, b):
    suma = 0
    for i in range(len(a)):
        suma = suma + ____
    return suma

def largo(a):
    return ____

def parecido(a, b):
    if largo(a) == 0 or largo(b) == 0:
        return None
    return round(____, 2)

# Pruebas chicas
print("proporciones iguales:", parecido([1, 2], [2, 4]))
print("nada en común:", parecido([1, 0], [0, 1]))
print("sin vecinas:", parecido([0, 0], [1, 2]))

CHICO = ["alguien abre la puerta", "alguien cierra la puerta", "alguien abre la caja", "la lámpara alumbra"]
cuentas = contar_vecinas(CHICO, 2)
columnas = list(cuentas)
print(columnas)
for palabra in ["abre", "cierra", "puerta", "lámpara"]:
    v = vector(cuentas, palabra, columnas)
    print(palabra, v, "largo:", round(largo(v), 4))
for par in [["abre", "cierra"], ["abre", "puerta"], ["puerta", "lámpara"]]:
    print(par[0], par[1], parecido(vector(cuentas, par[0], columnas), vector(cuentas, par[1], columnas)))
```

Antes de correrlo:

- Con ventana 2 y `i` igual a 0, ¿qué valen `desde` y `hasta` en una frase de cuatro palabras? ¿Qué lugares recorre `j`?
- ¿Qué tienen que dar las tres pruebas chicas?
- `largo` puede usar `producto`. ¿Qué dos listas le darías?

Corré y compará con tus vectores y tus parecidos.

- **`NameError` con `____`**: queda un espacio sin completar.
- **`IndentationError`**: revisá que las líneas conserven sus espacios.
- **Una palabra se cuenta de más a sí misma**: revisá el primer espacio.
- **Los vectores coinciden y los parecidos no**: compará el largo de `abre` con el tuyo. Si da 8, usaste `len`.
- **La primera prueba no da 1.0**: calculala a mano y compará cada paso.

**Para retomar:** guardá `vectores.py` cuando coincida con tus cuentas. Las partes que siguen se agregan al final de ese archivo.

## 3. El cuaderno de la cabaña (25 min)

En una cabaña dejaron 32 notas. Agregá esto al final:

```python
CABANA = [
    "la puerta está abierta",
    "la puerta está cerrada",
    "la ventana está abierta durante la tormenta",
    "la ventana está cerrada durante la tormenta",
    "la puerta queda abierta hasta tarde",
    "la ventana queda cerrada hasta tarde",
    "alguien abre la puerta con la llave",
    "alguien cierra la puerta con la llave",
    "alguien abre la ventana",
    "alguien cierra la ventana durante la tormenta",
    "alguien abre la caja con la llave",
    "alguien cierra la caja",
    "la caja está abierta sobre la mesa",
    "la caja está cerrada bajo la mesa",
    "la sopa está caliente",
    "la sopa está fría",
    "la leche está fría",
    "la leche está caliente",
    "hoy la sopa está muy caliente",
    "hoy la leche está muy fría",
    "la leche queda fría hasta tarde",
    "la sopa está helada",
    "hoy la leche está helada",
    "alguien calienta la sopa en la olla",
    "alguien calienta la leche en la olla",
    "alguien enfría la leche con hielo",
    "alguien deja la llave sobre la mesa",
    "alguien deja la olla sobre la mesa",
    "alguien pierde la llave",
    "la lámpara alumbra la mesa",
    "la lámpara alumbra la cocina",
    "silencio",
]

def apariciones(frases, palabra):
    veces = 0
    for frase in frases:
        for otra in frase.split():
            if otra == palabra:
                veces = veces + 1
    return veces

def mas_cercanas(palabra, cuentas, columnas, cuantas):
    buscada = vector(cuentas, palabra, columnas)
    usadas = [palabra]
    print("cerca de", palabra)
    for vuelta in range(cuantas):
        mejor = None
        mejor_parecido = -1
        for otra in cuentas:
            if otra not in usadas:
                p = parecido(buscada, vector(cuentas, otra, columnas))
                if p is not None and p > mejor_parecido:
                    mejor = otra
                    mejor_parecido = p
        if mejor is not None:
            print("  ", mejor, mejor_parecido, "apariciones:", apariciones(CABANA, mejor))
            usadas.append(mejor)
```

`mas_cercanas` recorre todas las palabras, se queda con la de mayor parecido y repite sin las que ya mostró. Si dos empatan en los dos decimales, sale primero la que apareció antes en las notas.

**Predecí** antes de seguir: ¿cuál va a ser la más cercana a `helada`, entre `fría` y `caliente`? ¿Y la más cercana a `abre`? ¿Qué salida te haría cambiar de idea?

```python
cuentas = contar_vecinas(CABANA, 2)
columnas = list(cuentas)
for palabra in ["helada", "abre", "abierta"]:
    mas_cercanas(palabra, cuentas, columnas, 3)
```

Cada vez que corras el archivo se repiten las salidas anteriores: mirá las últimas. Si algo falla, en esta parte o en las que siguen:

- **`KeyError`**: esa palabra no está en las notas. Revisá tildes y letras.
- **`NameError`** con el nombre de una función: falta pegar un bloque o quedó más abajo.
- **Un número no cierra con las notas**: agregá `print(len(CABANA))`. Tiene que dar 32.

Cuando corra:

- Compará con tus predicciones.
- Encontrá dos pares de palabras cercanas que signifiquen lo contrario.
- `helada` y `fría` quieren decir casi lo mismo. ¿Por qué otra queda más cerca? Buscá las notas de cada una antes de contestar.

Ahora mirá de dónde sale un parecido. Esta función muestra cuánto aporta cada columna al producto:

```python
def aportes(a, b, cuentas, columnas):
    print("producto de", a, "y", b)
    for columna in columnas:
        aporte = cuentas[a].get(columna, 0) * cuentas[b].get(columna, 0)
        if aporte > 0:
            print("  ", columna, aporte)

aportes("abre", "cierra", cuentas, columnas)
```

- Escribí una frase con lo que comparten las dos palabras. ¿Hay algo en esos números que diga que una acción deshace a la otra?

## 4. Cambiar la ventana (20 min)

`llave` aparece cinco veces. Predecí qué palabras le van a quedar cerca con ventana 1 y con ventana 4. Mirá sus notas antes.

```python
for ventana in [1, 2, 4]:
    print("ventana", ventana)
    cuentas = contar_vecinas(CABANA, ventana)
    mas_cercanas("llave", cuentas, columnas, 3)

cuentas = contar_vecinas(CABANA, 1)
aportes("llave", "tormenta", cuentas, columnas)
```

- Con ventana 1, ¿por qué `llave` y `tormenta` quedan tan cerca? ¿Qué columna lo explica?
- Con ventana 4, ¿la más cercana es otra cosa o una acción? ¿Por qué entra ahora?
- Alguien pide «la ventana correcta». ¿Qué le contestás?

**Para retomar:** guardá las salidas y tus respuestas.

## 5. Sin la palabra que está en todos lados (15 min)

Se puede comparar dejando afuera una columna. Seguimos con ventana 1. Predecí qué pasa con `llave` y `tormenta` si se saca `la`.

`cuentas` tiene que venir del final de la parte 4, con ventana 1. Si `llave` y `tormenta` no dan 0,98 con `la`, volvé a correr `cuentas = contar_vecinas(CABANA, 1)` antes de este bloque.

```python
sin_la = []
for columna in columnas:
    if columna != "la":
        sin_la.append(columna)

for otra in ["tormenta", "olla", "puerta", "silencio"]:
    con = parecido(vector(cuentas, "llave", columnas), vector(cuentas, otra, columnas))
    sin = parecido(vector(cuentas, "llave", sin_la), vector(cuentas, otra, sin_la))
    print("llave", otra, "con la:", con, "sin la:", sin)
```

- Explicá qué pasó en cada una de las cuatro filas. Para `olla`, corré también `aportes("llave", "olla", cuentas, sin_la)`: ¿en cuántas cuentas se apoya ese número?
- ¿Qué se perdería si el programa escribiera 0 en lugar de `None`?

## 6. Las notas del club (15 min)

Un club de montaña tiene 14 avisos. Quiere que su buscador, cuando alguien busca una palabra, muestre también los avisos que tienen la más cercana. Llega este informe, con ventana 2:

| Par | Parecido |
| --- | --- |
| `compra` y `vende` | 1,00 |
| `linterna` y `brújula` | 1,00 |
| `soga` y `cuerda` | 0,98 |

«Los números coinciden con los del programa. Recomendamos empezar por los dos pares con 1,00 y dejar `soga` y `cuerda` para más adelante».

```text
alguien compra la soga para la carpa
alguien vende la soga para la carpa
alguien compra la cuerda para la carpa
alguien vende la cuerda con la bolsa
alguien compra la carpa
alguien vende la carpa con la bolsa
alguien compra la bolsa
alguien vende la bolsa
alguien presta la soga
alguien presta la cuerda
la soga está nueva
la cuerda está nueva
la linterna falla
la brújula falla
```

Decidí par por par si lo activarías, si lo rechazarías o si pedirías algo antes. Para cada uno escribí el dato que te lleva a esa decisión y qué te haría cambiarla. Guardá tu dictamen antes de abrir la solución.

Todas las notas, los programas y las cuentas son propios.
