# ¿Copia o predice?

**Ayuda permitida: documentación.** Las tres lecturas y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/index.html). Las cuentas y las predicciones van sin ayuda. Las notas son ficticias, escritas para esta clase con pocas palabras y frases parecidas, para que el efecto se vea en un texto corto.

**Dónde se corre.** En tu computadora, con Python 3 y sin instalar bibliotecas. Guardá el programa en un archivo `memoria.py`. En una terminal abierta en esa carpeta, corré `python3 memoria.py`, o `py memoria.py` en Windows. Si instalaste Python desde [python.org](https://www.python.org/downloads/), también podés abrir el archivo con IDLE y apretar F5. **Si no podés correrlo**, hacé las partes 1 y 6 en papel y, en las otras, predecí y compará con las salidas de la solución. Anotá que no lo corriste.

**Redondeo.** Dos decimales. Una diferencia en el último vale. El programa usa punto y no escribe los ceros del final: `1.1` es 1,10.

**Podés hacerla en varias sesiones.** Los mejores cortes son al terminar la parte 2 y al terminar la parte 4.

## 1. Una fila por contexto, a mano (30 min)

Entrenamiento:

```text
ana lava la taza
ana lava el plato
leo lava la taza
leo seca la taza
```

No visto: `leo seca el plato` y `ana lava la olla`. Extra: 0,1.

1. Escribí el vocabulario. ¿Cuántos tokens tiene, con `<fin>` y `<desconocido>`?
2. Armá la tabla de cuentas con contexto de una palabra y la de dos. Antes de la primera palabra poné los `<fin>` que hagan falta.
3. Calculá las diez probabilidades de la fila `la`, con una palabra de contexto, y sumalas. Hacé lo mismo con un contexto que nunca viste.
4. Calculá la probabilidad de cada token de las dos notas no vistas, incluido el `<fin>` del final, con una y con dos palabras. Pasalas a sorpresa con esta tabla y promediá cada nota.

| Probabilidad | Sorpresa | Probabilidad | Sorpresa |
| --- | --- | --- | --- |
| 0,70 | 0,51 | 0,37 | 1,45 |
| 0,55 | 0,86 | 0,10 | 3,32 |
| 0,53 | 0,93 | 0,05 | 4,32 |
| 0,42 | 1,25 | 0,03 | 4,91 (de 0,1/3) |
| | | 0,025 | 5,32 |

Si una probabilidad no está en la tabla, revisá el total de esa fila: tiene que ser la suma de sus cuentas más 0,1 × 10.

**Para retomar:** guardá los cuatro promedios. El programa tiene que dar lo mismo.

## 2. Completá el programa (35 min)

Estas son las piezas de Python que usa. Probá las que no recuerdes.

| Pieza | Qué da |
| --- | --- |
| `"leo seca la taza".split()` | la lista `["leo", "seca", "la", "taza"]` |
| `" ".join(["seca", "la"])` | el texto `"seca la"` |
| `tokens[2:4]` | los elementos en las posiciones 2 y 3, sin el 4 |
| `fila.get("olla", 0)` | la cuenta de `olla`, o 0 si no está |
| `"olla" in vocabulario` | `True` o `False`. Con `not in`, al revés |
| `sum(fila.values())` | la suma de las cuentas de la fila |
| `-math.log2(0.25)` | `2.0`, la sorpresa de 1/4 |
| `round(1.4481, 2)` | `1.45` |

Las cuentas van en un diccionario de diccionarios: `cuentas[contexto][siguiente]`. Con dos palabras, el contexto es un texto como `"lava la"`.

Copiá el programa y reemplazá los cuatro `____`. Los dos últimos dicen de qué notas salen el vocabulario y las cuentas.

```python
import math

def armar_vocabulario(lineas, minimo):
    veces = {}
    for linea in lineas:
        for palabra in linea.split():
            veces[palabra] = veces.get(palabra, 0) + 1
    vocabulario = ["<fin>", "<desconocido>"]
    for palabra in veces:
        if veces[palabra] >= minimo:
            vocabulario.append(palabra)
    return vocabulario

def preparar(linea, vocabulario):
    tokens = ["<fin>", "<fin>", "<fin>"]
    for palabra in linea.split():
        if palabra in vocabulario:
            tokens.append(palabra)
        else:
            tokens.append(____)
    tokens.append("<fin>")
    return tokens

def contar(lineas, vocabulario, largo):
    cuentas = {}
    for linea in lineas:
        tokens = preparar(linea, vocabulario)
        for i in range(3, len(tokens)):
            contexto = " ".join(tokens[i - largo:i])
            if contexto not in cuentas:
                cuentas[contexto] = {}
            fila = cuentas[contexto]
            fila[tokens[i]] = fila.get(tokens[i], 0) + 1
    return cuentas

def probabilidad(cuentas, vocabulario, contexto, siguiente, extra):
    fila = cuentas.get(contexto, {})
    total = sum(fila.values())
    return ____

def suma_de_fila(cuentas, vocabulario, contexto, extra):
    suma = 0
    for palabra in vocabulario:
        suma = suma + probabilidad(cuentas, vocabulario, contexto, palabra, extra)
    return round(suma, 6)

def medir(lineas, cuentas, vocabulario, largo, extra):
    medidas = []
    for linea in lineas:
        tokens = preparar(linea, vocabulario)
        for i in range(3, len(tokens)):
            contexto = " ".join(tokens[i - largo:i])
            p = probabilidad(cuentas, vocabulario, contexto, tokens[i], extra)
            medidas.append([contexto, tokens[i], -math.log2(p)])
    return medidas

def promedio(medidas):
    total = 0
    for medida in medidas:
        total = total + medida[2]
    return round(total / len(medidas), 2)

# Prueba chica
CHICO = ["ana lava la taza", "ana lava el plato", "leo lava la taza", "leo seca la taza"]
CHICO_NUEVO = ["leo seca el plato", "ana lava la olla"]
vocabulario = armar_vocabulario(____, 1)
print("palabras posibles:", len(vocabulario))
for largo in [1, 2]:
    cuentas = contar(____, vocabulario, largo)
    print("contexto", largo)
    for linea in CHICO_NUEVO:
        print(linea, promedio(medir([linea], cuentas, vocabulario, largo, 0.1)))
    print("sumas:", suma_de_fila(cuentas, vocabulario, "la", 0.1), suma_de_fila(cuentas, vocabulario, "nunca visto", 0.1))
```

Antes de correrlo:

- ¿Por qué `preparar` pone tres `<fin>` adelante y los `for` empiezan en 3?
- Si `largo` es 2 y el `for` va por la posición 5, ¿qué posiciones forman el contexto?
- ¿Qué tiene que dar cada suma?

Corré y compará con tus cuatro promedios.

- **`NameError` con `____`**: queda un espacio sin completar.
- **`IndentationError`**: revisá que las líneas conserven sus espacios.
- **Una suma no da 1**: revisá la cuenta de `probabilidad`. El extra se suma una vez por cada token del vocabulario.
- **Los promedios difieren en más que el último decimal**: calculá una sola probabilidad a mano y mostrá la misma con `print(probabilidad(cuentas, vocabulario, "leo", "seca", 0.1))` al final.

**Para retomar:** guardá `memoria.py` cuando coincida con tus cuentas. Las partes que siguen se agregan al final de ese archivo.

## 3. La plaza (30 min)

Un club anotó 40 frases en el cuaderno de una plaza. Las 30 primeras son el entrenamiento y las 10 últimas quedan afuera. Agregá esto al final:

```python
ENTRENAMIENTO = [
    "la perra negra duerme bajo el banco verde",
    "el perro blanco duerme junto a la fuente",
    "la gata gris duerme sobre el muro bajo",
    "la perra negra corre junto a la fuente",
    "el perro blanco corre detrás de la pelota roja",
    "la nena corre detrás de la pelota",
    "el nene mira la pelota roja",
    "la nena mira la fuente desde el banco verde",
    "el jardinero riega las flores junto a la fuente",
    "el jardinero barre las hojas bajo el árbol viejo",
    "la gata gris mira las hojas desde el árbol viejo",
    "el viento mueve las hojas bajo el banco",
    "el viento mueve las flores junto al muro",
    "el nene deja la pelota roja sobre el banco",
    "la nena deja las flores sobre el muro bajo",
    "la perra negra mira la pelota desde el banco verde",
    "el perro blanco toma agua en la fuente",
    "la gata gris toma agua junto a la fuente",
    "el jardinero deja la pala junto al árbol viejo",
    "el nene toma agua en la fuente",
    "la nena riega las flores con el jardinero",
    "el viento mueve la rama del árbol viejo",
    "la gata gris sube al árbol viejo",
    "el nene sube al muro bajo",
    "el jardinero mira la rama desde el banco",
    "la perra negra toma agua con el perro blanco",
    "el nene corre detrás de la gata gris",
    "la nena barre las hojas con la pala",
    "el perro blanco mira la gata gris desde el muro",
    "la pelota roja duerme bajo el árbol viejo",
]

NO_VISTO = [
    "la gata gris duerme bajo el árbol viejo",
    "el nene mira las flores desde el muro",
    "la perra negra corre detrás del perro blanco",
    "el jardinero riega el árbol viejo con agua",
    "la nena toma agua en la fuente",
    "el viento mueve la pelota roja junto al muro",
    "el perro blanco duerme sobre las hojas",
    "la nena sube al banco verde con la gata",
    "el nene barre las flores junto a la fuente",
    "la paloma toma agua sobre el muro bajo",
]
```

Antes de medir, escribí en tu hoja un acta corta con lo que ya está decidido: qué notas quedan afuera, de dónde sale el vocabulario, qué pasa con una palabra nueva, el extra (0,01, más chico que el 0,1 de las cuentas a mano) y qué contextos se comparan (1, 2 y 3). Comprobá que ninguna de las 10 esté también entre las 30. Esa acta no se cambia después de ver los números.

Predecí: al pasar de una palabra a tres, ¿qué hace la sorpresa en cada parte? ¿Qué resultado te haría cambiar de idea?

Ahora agregá esto y corré:

```python
# La plaza
def tabla(prueba, extra, minimo):
    vocabulario = armar_vocabulario(ENTRENAMIENTO, minimo)
    print("extra:", extra, "palabras posibles:", len(vocabulario))
    for largo in [1, 2, 3]:
        cuentas = contar(ENTRENAMIENTO, vocabulario, largo)
        visto = medir(ENTRENAMIENTO, cuentas, vocabulario, largo, extra)
        no_visto = medir(prueba, cuentas, vocabulario, largo, extra)
        print(largo, promedio(visto), promedio(no_visto))

def filas(prueba, largo):
    vocabulario = armar_vocabulario(ENTRENAMIENTO, 1)
    cuentas = contar(ENTRENAMIENTO, vocabulario, largo)
    un_siguiente = 0
    bien = 0
    for contexto in cuentas:
        if len(cuentas[contexto]) == 1:
            un_siguiente = un_siguiente + 1
        if suma_de_fila(cuentas, vocabulario, contexto, 0.01) == 1:
            bien = bien + 1
    nuevos = 0
    medidas = medir(prueba, cuentas, vocabulario, largo, 0.01)
    for medida in medidas:
        if medida[0] not in cuentas:
            nuevos = nuevos + 1
    print(largo, "filas:", len(cuentas), "suman 1:", bien, "un solo siguiente:", un_siguiente)
    print("  contextos nuevos:", nuevos, "de", len(medidas))

tabla(NO_VISTO, 0.01, 1)
for largo in [1, 2, 3]:
    filas(NO_VISTO, largo)

vocabulario = armar_vocabulario(ENTRENAMIENTO, 1)
cuentas = contar(ENTRENAMIENTO, vocabulario, 1)
print("nunca visto:", suma_de_fila(cuentas, vocabulario, "nunca visto", 0.01))
```

La primera tabla muestra el contexto, la sorpresa en entrenamiento y la sorpresa en lo no visto.

- Marcá desde qué contexto alargar ayuda solo en lo ya visto.
- ¿Cuántas filas suman 1? ¿Qué contextos entraron en esa cuenta y qué comprueba la última línea de la salida?
- Con tres palabras, ¿qué parte de las filas tiene un solo siguiente? ¿Qué tiene que ver con tu marca?
- Elegí un contexto. Escribí un límite de esa elección.

**Para retomar:** guardá el acta, la predicción y la salida.

## 4. Sumar 1 (10 min)

Predecí qué pasa con la columna de entrenamiento si el extra es 1. Después agregá:

```python
tabla(NO_VISTO, 1, 1)
```

- ¿Cambiaron las cuentas guardadas en la tabla? ¿Qué cambió?
- Si solo tuvieras esta salida, ¿qué dirías de la memorización? ¿Qué perderías?

## 5. Palabras desconocidas y otro tema (30 min)

Agregá este texto, que habla de una cocina, y una función que separa las desconocidas del resto. Mide siempre con una palabra de contexto.

```python
OTRO_TEMA = [
    "el horno calienta la cocina",
    "la masa descansa sobre la mesa",
    "el panadero corta la masa con el cuchillo",
    "la harina cae sobre la mesa",
    "el pan sale dorado del horno",
    "el panadero deja el pan junto a la ventana",
]

def desconocidas(prueba, minimo):
    vocabulario = armar_vocabulario(ENTRENAMIENTO, minimo)
    cuentas = contar(ENTRENAMIENTO, vocabulario, 1)
    son = []
    no_son = []
    for medida in medir(prueba, cuentas, vocabulario, 1, 0.01):
        if medida[1] == "<desconocido>":
            son.append(medida)
        else:
            no_son.append(medida)
    print("desconocidas:", len(son), "de", len(son) + len(no_son))
    print("sorpresa:", promedio(son), "las otras:", promedio(no_son))
```

**Primero, la regla.** El segundo número de `tabla` manda a `<desconocido>` las palabras que aparecen menos veces que ese mínimo en el entrenamiento. Hasta acá era 1: ninguna. Predecí qué pasa con la sorpresa en lo no visto si el mínimo es 3 u 8. Corré:

```python
for minimo in [1, 3, 8]:
    tabla(NO_VISTO, 0.01, minimo)
    desconocidas(NO_VISTO, minimo)
```

- ¿Cuántas desconocidas hay con cada mínimo?
- Alguien propone usar 8 porque da la sorpresa más baja. ¿Qué le contestás?

**Después, el tema.** Predecí si la cocina va a dar más o menos sorpresa que la plaza y si alargar el contexto la va a empeorar. Corré:

```python
tabla(OTRO_TEMA, 0.01, 1)
desconocidas(OTRO_TEMA, 1)
print("reparto parejo:", round(math.log2(48), 2))
```

- Alguien dice: «El modelo falla en la cocina porque memorizó la plaza». Buscá en las salidas dos datos que muestren otra causa.
- Con dos y tres palabras, la sorpresa se acerca al reparto parejo. ¿Quiere decir que el modelo mejoró?

**Para retomar:** guardá las salidas y tus respuestas antes de abrir el caso que sigue.

## 6. Una tanda nueva (15 min)

El club manda 9 frases y un informe: «Medimos el modelo de la plaza, con el mismo vocabulario y el mismo extra, en frases que quedaron fuera de las 30. La sorpresa más baja es la de dos palabras. Recomendamos usar dos».

```python
TANDA = [
    "el perro blanco corre detrás de la pelota roja",
    "el perro blanco toma agua en la fuente",
    "la nena mira la gata gris desde el banco",
    "el viento mueve la rama del árbol viejo",
    "el jardinero riega las flores junto a la fuente",
    "el perro blanco corre bajo el árbol viejo",
    "la nena barre las hojas con la pala",
    "el jardinero deja las hojas junto al muro",
    "el viento mueve las flores junto al muro",
]
tabla(TANDA, 0.01, 1)
```

La salida es:

```text
extra: 0.01 palabras posibles: 48
1 1.42 1.56
2 1.1 1.5
3 0.97 1.65
```

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

Las notas, el programa y los casos son propios.
