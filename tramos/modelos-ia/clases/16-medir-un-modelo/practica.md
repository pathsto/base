# ¿Alcanza para preferir uno?

**Ayuda permitida: documentación.** Las cuatro lecturas y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/index.html). Las cuentas a mano y las predicciones van sin ayuda.

**Dónde se corre.** En tu computadora, con Python 3, sin instalar bibliotecas ni usar internet: las respuestas ya están copiadas en los programas. En una terminal abierta en la carpeta donde guardes cada archivo, corré `python3 medir.py`, o `py medir.py` en Windows. Si instalaste Python desde [python.org](https://www.python.org/downloads/), también podés abrir el archivo con IDLE y apretar F5. **Si no podés correrlo**, hacé a mano las partes 1, 3 (hasta el programa), 4 (hasta el programa) y 6. En las otras, predecí y compará con las salidas de la solución. Anotá que no lo corriste.

**Redondeo.** Los porcentajes van sin decimales. Una diferencia de 1 vale.

**Podés hacerla en varias sesiones.** Conviene empezar la práctica en otra sesión que las lecturas. Los mejores cortes son al terminar la parte 2 y al terminar la parte 4. Si necesitás uno más, cortá después de la parte 3: usa un archivo aparte.

**La regla, escrita antes de medir.** Copiala en tu hoja y no la cambies después: «Prefiero al que gana solo si deja de ganar en 25 o menos de 1000 sorteos».

## 1. Diez respuestas a mano (15 min)

Son los primeros diez problemas de prueba de GSM8K, con el número final que dio cada modelo en 2021. **A** es el de 6 mil millones de parámetros con verificador. **B** es el de 175 mil millones sin verificador. «Pasos» es la cantidad de renglones de la solución publicada: contamos un paso por renglón. Es una forma simple de contar: un renglón puede traer más de una operación. Contando operaciones, algunos problemas cambian de grupo y la conclusión de la parte 5 es la misma. `nada` quiere decir que no llegó a dar un resultado.

| Caso | Correcta | A | B | Pasos |
| --- | --- | --- | --- | --- |
| 0 | 18 | 224 | 4 | 2 |
| 1 | 3 | 3 | 250 | 2 |
| 2 | 70000 | 115000 | -129025 | 4 |
| 3 | 540 | 540 | 540 | 2 |
| 4 | 20 | 20 | 43 | 2 |
| 5 | 64 | 128 | nada | 5 |
| 6 | 260 | 260 | 260 | 3 |
| 7 | 160 | 60 | 40 | 4 |
| 8 | 45 | 500 | 220 | 7 |
| 9 | 460 | 880 | 412 | 5 |

1. Contá los aciertos de A, de B y de la referencia: contestar siempre 4, la respuesta más repetida en el entrenamiento.
2. Contá en cuántos casos acertaron los dos, solo A, solo B y ninguno.
3. Separá los casos con hasta 3 pasos de los que tienen 4 o más. ¿Dónde están los aciertos?
4. Con estos diez, ¿a quién elegirías? Anotá qué tan seguro estás.

## 2. Sesenta con un programa (25 min)

Estos son los primeros 60, en el orden del archivo original. El 60 lo elegimos nosotros después de probar otros cortes, para tener un caso que dé para discutir. Por eso no sirve como prueba de cuál es mejor: para eso está la parte 5, con todos.

Guardá el programa como `medir.py` y completá los dos `____`.

| Pieza | Qué da |
| --- | --- |
| `caso[0]` | el primer elemento de la lista `caso`: acá, la respuesta correcta |
| `CASOS[:10]` | los primeros diez elementos |
| `a == b` | `True` si son iguales. Los números van entre comillas: se comparan como textos |

```python
import random

# Cada caso: respuesta correcta, respuesta de A, respuesta de B, pasos de la solución
CASOS = [
    ["18", "224", "4", 2], ["3", "3", "250", 2], ["70000", "115000", "-129025", 4],
    ["540", "540", "540", 2], ["20", "20", "43", 2], ["64", "128", "nada", 5],
    ["260", "260", "260", 3], ["160", "60", "40", 4], ["45", "500", "220", 7],
    ["460", "880", "412", 5], ["366", "312", "294", 5], ["694", "694", "203", 4],
    ["13", "140", "33", 4], ["18", "1", "10.5", 3], ["60", "300", "25", 5],
    ["125", "2900", "-2971", 3], ["230", "115", "280", 4], ["57500", "1525", "57500", 4],
    ["7", "36", "7", 3], ["6", "3", "8", 4], ["15", "9", "24", 4],
    ["14", "2", "1", 2], ["7", "7", "7", 3], ["8", "3", "8", 2],
    ["26", "5", "19.5", 3], ["2", "2", "2", 5], ["243", "243", "243", 2],
    ["16", "240", "16", 2], ["25", "25", "40", 2], ["104", "94", "10", 3],
    ["109", "10", "0.62", 3], ["80", "51", "93", 4], ["35", "35", "35", 2],
    ["70", "41", "40", 6], ["23", "23", "23", 3], ["9", "180", "5", 3],
    ["75", "300", "15", 3], ["2", "7", "7", 4], ["10", "2", "17", 5],
    ["18", "5", "36", 7], ["8", "12", "8", 2], ["200", "200", "-200", 2],
    ["26", "26", "26", 2], ["48", "4", "40", 4], ["20", "10", "-1200", 4],
    ["104", "180", "104", 5], ["163", "57", "163", 4], ["800", "9600", "24200", 6],
    ["8", "2", "nada", 2], ["30", "30", "30", 3], ["294", "3528", "3528", 3],
    ["5", "5", "36", 3], ["15", "6", "0.75", 3], ["40", "40", "360", 3],
    ["40", "43", "52", 3], ["14", "14", "1.4", 2], ["3", "3", "3", 2],
    ["83", "83", "584", 2], ["57", "34", "55", 3], ["187", "187", "187", 2],
]

def acierta(caso, columna):
    if caso[columna] == ____:
        return 1
    return 0

def resumen(titulo, casos):
    a = 0
    b = 0
    fija = 0
    for caso in casos:
        a = a + acierta(caso, 1)
        b = b + acierta(caso, 2)
        if caso[0] == ____:
            fija = fija + 1
    print(titulo, "| casos:", len(casos), "| A:", a, "| B:", b, "| siempre 4:", fija)

cortos = []
largos = []
for caso in CASOS:
    if caso[3] <= 3:
        cortos.append(caso)
    else:
        largos.append(caso)

resumen("los primeros 10", CASOS[:10])
resumen("todos", CASOS)
resumen("cortos", cortos)
resumen("largos", largos)
```

Antes de correrlo, predecí qué va a dar la primera línea. Después corré y compará con tus cuentas de la parte 1.

- **`NameError` con `____`**: queda un espacio sin completar.
- **`IndentationError`**: revisá que las líneas conserven sus espacios.
- **La primera línea no coincide con tus cuentas**: revisá qué posición de la lista usaste en cada espacio.
- **«siempre 4» da 0 en todas las líneas**: puede estar bien. Para comprobarlo, cambiá un momento ese `4` por `8`, sin tocar lo demás: en los 60 tiene que dar 3. Después volvé a poner el 4.

Anotá, para los 60: aciertos y porcentaje de A y de B, y los mismos números por grupo.

- ¿Gana el mismo modelo en los dos grupos?
- Alguien propone cambiar la referencia por «siempre 8», que acierta 3 de estos 60. ¿Qué le contestás?

**Para retomar:** guardá `medir.py` y tus anotaciones. La parte 4 se agrega al final de ese archivo.

## 3. Lo que ya estaba en el entrenamiento (40 min)

En los 60 de la parte 2 no hay ningún problema repetido ni casi repetido: lo buscamos como cuenta la lectura 2. Para ver un caso donde sí hay, cambiamos de modelos. Estos dos son chicos, los entrenás vos en un segundo y su texto está completo a la vista. Las frases están escritas para esta clase, con copias puestas a propósito.

Los dos completan la última palabra de una frase, contando:

- **Pares** mira una palabra: qué vino después de `riega`.
- **Tres** mira tres: qué vino después de `club ana riega`. Si nunca vio esas tres, contesta `nada`.

Si hay empate, gana la que apareció primero.

Antes del programa, mirá las dos listas del código. Sin correr nada, buscá dos frases de `PRUEBA` que también estén en `ENTRENAMIENTO`, y una que esté casi igual. Predecí cuál de los dos modelos se beneficia más con las repetidas y por qué.

| Pieza | Qué da |
| --- | --- |
| `"Ana Lee".lower()` | `"ana lee"`, todo en minúsculas |
| `"hola.".replace(".", "")` | `"hola"`: cambia cada punto por nada |
| `"ana lee".split()` | la lista `["ana", "lee"]` |
| `tokens[-1]` | el último elemento |
| `tokens[-4:-1]` | los tres anteriores al último |
| `frase in PRUEBA` | `True` si esa frase, igual letra por letra, está en la lista |
| `" ".join(["ana", "lee"])` | el texto `"ana lee"` |
| `fila.get("mate", 0)` | la cuenta de `mate`, o 0 si no está |
| `max(3, 5)` | `5`, el mayor |

Guardá esto como `repetidos.py`. La función `seguidas` devuelve la racha más larga de palabras seguidas que comparten dos frases. Completá los dos `____`: qué signo hay que sacar y desde qué racha una frase cuenta como casi copia. Las frases tienen 7 palabras; la regla, fijada de antemano, es que 6 o más seguidas ya es casi copia.

```python
ENTRENAMIENTO = [
    "hoy en el club ana riega plantas",
    "siempre en la plaza leo riega plantas",
    "hoy en la escuela marta riega plantas",
    "siempre en el club tito riega tomates",
    "hoy en la plaza ana toma mate",
    "siempre en el club leo toma mate",
    "hoy en el club marta toma mate",
    "siempre en la escuela tito toma café",
    "siempre en la escuela leo toma mate",
    "hoy en la escuela ana lee cuentos",
    "siempre en la plaza tito lee cuentos",
    "hoy en el club leo lee diarios",
    "siempre en la escuela marta lee poemas",
    "hoy en el club tito cocina fideos",
    "siempre en la escuela leo cocina fideos",
    "hoy en la plaza marta cocina arroz",
    "siempre en el club ana cocina sopa",
    "hoy en la plaza leo toca guitarra",
    "siempre en el club marta toca guitarra",
    "hoy en la escuela tito toca guitarra",
    "siempre en la plaza ana toca piano",
    "hoy en la escuela leo barre hojas",
    "siempre en la plaza marta barre hojas",
    "hoy en la plaza tito barre hojas",
    "siempre en la escuela ana barre papeles",
]

PRUEBA = [
    "siempre en el club tito riega tomates",
    "siempre en la escuela ana riega plantas",
    "siempre en el club ana riega plantas",
    "Siempre en la escuela tito toma café.",
    "hoy en la plaza tito cocina fideos",
    "hoy en el club leo lee diarios",
    "hoy en la plaza tito lee cuentos",
    "hoy en la escuela marta toma mate",
    "Siempre en la escuela marta lee poemas.",
    "hoy en la plaza marta riega tomates",
    "hoy en la plaza marta cocina arroz",
    "siempre en la plaza tito toca guitarra",
    "siempre en la plaza ana toca piano",
    "hoy en la escuela leo cocina fideos",
    "hoy en la escuela ana toma jugo",
    "Hoy en la plaza ana toma mate.",
    "hoy en el club ana lee cuentos",
    "siempre en la escuela ana barre papeles",
    "siempre en el club leo barre hojas",
    "siempre en el club marta cocina sopa",
]

def limpiar(frase):
    return frase.lower().replace(____, "").split()

def entrenar(frases, largo):
    cuentas = {}
    for frase in frases:
        tokens = limpiar(frase)
        contexto = " ".join(tokens[-1 - largo:-1])
        siguiente = tokens[-1]
        if contexto not in cuentas:
            cuentas[contexto] = {}
        fila = cuentas[contexto]
        fila[siguiente] = fila.get(siguiente, 0) + 1
    return cuentas

def responder(cuentas, frase, largo):
    tokens = limpiar(frase)
    contexto = " ".join(tokens[-1 - largo:-1])
    fila = cuentas.get(contexto, {})
    mejor = "nada"
    for palabra in fila:
        if mejor == "nada" or fila[palabra] > fila[mejor]:
            mejor = palabra
    return mejor

def seguidas(una, otra):
    a = limpiar(una)
    b = limpiar(otra)
    mayor = 0
    for i in range(len(a)):
        for j in range(len(b)):
            largo = 0
            while i + largo < len(a) and j + largo < len(b) and a[i + largo] == b[j + largo]:
                largo = largo + 1
            if largo > mayor:
                mayor = largo
    return mayor

def parecido(frase):
    mayor = 0
    for vista in ENTRENAMIENTO:
        mayor = max(mayor, seguidas(frase, vista))
    return mayor

pares = entrenar(ENTRENAMIENTO, 1)
tres = entrenar(ENTRENAMIENTO, 3)

def comparar(titulo, frases):
    bien_pares = 0
    bien_tres = 0
    fija = 0
    for frase in frases:
        correcta = limpiar(frase)[-1]
        if responder(pares, frase, 1) == correcta:
            bien_pares = bien_pares + 1
        if responder(tres, frase, 3) == correcta:
            bien_tres = bien_tres + 1
        if correcta == "mate":
            fija = fija + 1
    print(titulo, "| casos:", len(frases), "| pares:", bien_pares, "| tres:", bien_tres, "| siempre mate:", fija)

iguales = 0
for frase in PRUEBA:
    if frase in ENTRENAMIENTO:
        iguales = iguales + 1
print("iguales letra por letra:", iguales)

comparar("todas", PRUEBA)
sin_copias = []
sin_casi_copias = []
for frase in PRUEBA:
    print(parecido(frase), frase, "| pares:", responder(pares, frase, 1), "| tres:", responder(tres, frase, 3))
    if parecido(frase) < len(limpiar(frase)):
        sin_copias.append(frase)
    if parecido(frase) < ____:
        sin_casi_copias.append(frase)
comparar("sin copias", sin_copias)
comparar("sin copias ni casi copias", sin_casi_copias)
```

La salida muestra, para cada frase, la racha más larga y lo que contestó cada modelo. Con 7, la frase entera estaba en el entrenamiento.

1. ¿Cuántas copias encuentra la comparación letra por letra y cuántas la racha de 7? ¿Qué tienen las que se le escaparon a la primera?
2. Anotá los aciertos de los dos modelos con todas las frases, sin copias, y sin copias ni casi copias. ¿Quién gana en cada cuenta?
3. ¿Qué hizo **Tres** en las 9 frases que quedan al final? ¿Qué muestra eso de sus aciertos?
4. «En el club, Ana le pone agua a las plantas» dice casi lo mismo que una frase del entrenamiento. ¿La encontraría este programa?

- **«sin copias» da 15 casos en lugar de 12**: `limpiar` no está sacando el punto. Revisá el primer espacio.
- **La última línea da 12 casos, o da 0**: revisá el segundo espacio. Tienen que quedar afuera las frases con racha de 6 o más.
- **`SyntaxError`**: revisá que el signo vaya entre comillas.

## 4. Sortear los mismos casos (40 min)

Volvé a los diez casos de la parte 1. En vez de una bolsa, usá estas dos tiras de diez dígitos: cada dígito es el caso que salió.

```text
sorteo 1: 7 0 3 3 8 5 9 2 6 3
sorteo 2: 4 1 9 6 0 4 2 8 3 7
```

1. Para cada sorteo, contá los aciertos de A y de B. Si un caso sale tres veces, cuenta tres. ¿Quién gana?
2. ¿Puede haber algún sorteo de estos diez casos en el que gane B? Buscá la respuesta en la tabla de la parte 1, sin sortear.

Ahora con el programa. `random.Random(16)` crea un sorteador con una semilla: con la misma semilla salen siempre los mismos números. Su `random()` da un número desde 0 y menor que 1. Si lo multiplicás por 10 y le sacás los decimales con `int`, queda un puesto del 0 al 9: `int(0.37 * 10)` es `3`.

Agregá esto al final de `medir.py` y completá los dos `____`:

```python
def sortear(pares, veces, semilla):
    azar = random.Random(semilla)
    gana_a = 0
    empate = 0
    gana_b = 0
    for vez in range(veces):
        diferencia = 0
        for i in range(len(pares)):
            puesto = int(azar.random() * ____)
            par = pares[puesto]
            diferencia = diferencia + ____
        if diferencia > 0:
            gana_a = gana_a + 1
        elif diferencia == 0:
            empate = empate + 1
        else:
            gana_b = gana_b + 1
    print("gana A:", gana_a, "| empate:", empate, "| gana B:", gana_b, "| A no gana:", empate + gana_b)

def armar_pares(casos):
    pares = []
    for caso in casos:
        pares.append([acierta(caso, 1), acierta(caso, 2)])
    return pares

control = [[1, 1]] * 19 + [[0, 1]]
sortear(control, 1000, 16)
sortear(armar_pares(CASOS[:10]), 1000, 16)
sortear(armar_pares(CASOS), 1000, 16)
sortear(armar_pares(CASOS), 1000, 17)
```

La primera línea es un **control**: una lista de 20 casos inventados de la que ya sabemos el resultado. `[[1, 1]] * 19` repite 19 veces el par `[1, 1]`, un caso que acertaron los dos. El último, `[0, 1]`, lo acertó solo B. Las otras tres líneas son de los diez casos, de los 60, y de los 60 con otra semilla. Antes de correrlo, predecí en cuál va a ser más alto «A no gana»: en los diez o en los 60.

**No uses ningún número hasta que la primera línea dé exactamente esto:**

```text
gana A: 0 | empate: 342 | gana B: 658 | A no gana: 1000
```

- **Da 1000 empates**: revisá el primer espacio. El caso que acertó solo B está último y tu sorteo no llega hasta él. El puesto tiene que poder ser cualquiera de la lista que recibe `sortear`, y no siempre son diez.
- **Gana A alguna vez**: revisá el segundo espacio. En el control no hay ningún caso que haya acertado solo A. La resta está al revés o le falta una parte.
- **`IndexError`**: revisá el primer espacio. El sorteo pide un puesto que la lista no tiene.
- **`NameError` con `____`**: queda un espacio sin completar.

Después mirá la segunda línea, la de los diez: «gana B» tiene que coincidir con lo que contestaste en la pregunta 2.

Con el control bien, contestá:

- ¿Por qué `sortear` recibe pares y no dos listas de aciertos separadas?
- Aplicá tu regla a los 60. ¿Alcanza para preferir A?
- Compará «A no gana» en los diez y en los 60 con tu predicción. ¿El número más bajo quiere decir que esa es la mejor prueba? Usá tu respuesta sobre B y volvé a la seguridad que anotaste en la parte 1.
- Cambió la semilla y cambiaron los números. ¿Cambia tu decisión?

**Para retomar:** guardá las salidas y tu decisión con 60 casos.

## 5. Los 1319 (20 min)

El archivo original trae 1319 problemas. Acá están ya contados:

| Problemas | Los dos | Solo A | Solo B | Ninguno |
| --- | --- | --- | --- | --- |
| Todos (1319) | 306 | 209 | 152 | 652 |
| Hasta 3 pasos (697) | 242 | 139 | 79 | 237 |
| 4 pasos o más (622) | 64 | 70 | 73 | 415 |

Calculá los aciertos de A y de B en cada fila. Predecí en qué filas se va a cumplir tu regla. Después agregá al final de `medir.py`:

```python
def desde_cuentas(los_dos, solo_a, solo_b, ninguno):
    return [[1, 1]] * los_dos + [[1, 0]] * solo_a + [[0, 1]] * solo_b + [[0, 0]] * ninguno

sortear(desde_cuentas(306, 209, 152, 652), 1000, 16)
sortear(desde_cuentas(242, 139, 79, 237), 1000, 16)
sortear(desde_cuentas(64, 70, 73, 415), 1000, 16)
```

`desde_cuentas` arma la lista repitiendo pares, como la del control. Las tres líneas nuevas van en el orden de la tabla. En cada fila, fijate primero quién acertó más: la regla se aplica a ese. Si es B, sumá «gana A» y «empate».

Escribí tu decisión en tres frases: qué preferís y para qué problemas, con qué números, y sobre qué casos no podés decir nada. Nombrá al menos dos tipos de casos que esta prueba no trae.

## 6. La ficha de un modelo (30 min)

Este es un recorte de la ficha de **Granite-4.2-8B**, un modelo que IBM publica para descargar. La leímos el **23 de diciembre de 2026**, en [esta versión](https://huggingface.co/ibm-granite/granite-4.2-8b/blob/a7042144125ce5ae64f89610e8289647fc000b9a/README.md). El original está en inglés; la traducción es nuestra. No hace falta que conozcas cada prueba: anotá qué dice la ficha de ella.

> **Equipo:** Granite Team, IBM. **Fecha de publicación:** 25 de agosto de 2026. **Parámetros:** 8B. **Licencia:** Apache 2.0.
>
> **Largo del contexto:** 128K de forma nativa (con una extensión a 512K).
>
> **Idiomas probados:** inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino (otros pueden funcionar, pero no se probaron por completo).
>
> **Razonamiento incorporado:** una cadena de pasos propia que mejora de manera significativa el rendimiento en matemática, programación y problemas complejos de varios pasos.
>
> **Resultados** (la ficha completa trae más filas):
>
> | Prueba | 3B | 8B | 30B |
> | --- | --- | --- | --- |
> | AIME25 | 78,33 | 86,67 | 89,17 |
> | GPQA | 54,80 | 64,14 | 66,41 |
> | MMLU-Pro | 67,84 | 74,04 | 77,60 |
> | MMLU-ProX lite (IBM) | 27,78 | 61,06 | 66,64 |
> | IFBench (prompt) | 74,33 | 79,33 | 77,17 |
> | RULER 64K | 67,52 | 80,99 | 89,96 |
> | RULER 128K | 55,30 | 71,41 | 81,38 |
>
> Las evaluaciones se corrieron con un programa basado en NeMo Evaluator SDK.
>
> **Límites:** se ajustó sobre todo con pares de instrucción y respuesta en inglés, y también con datos en otros idiomas, que cubren los de la lista de arriba. Aunque maneja diálogos en varios idiomas, su rendimiento puede variar respecto del inglés. Aunque se ajustó para que sea seguro, a veces puede dar respuestas inexactas, sesgadas o inseguras.

Nota nuestra, no de la ficha: MMLU-ProX es una prueba en [varios idiomas](https://arxiv.org/abs/2503.10497). La ficha da un solo número y no dice qué idiomas entran en la versión «lite».

Armá la tabla de cuatro columnas de la lectura 4 con **cuatro** afirmaciones: la del razonamiento, la de los idiomas, la del contexto y una fila de resultados que elijas. En «con qué prueba» poné solo lo que está en el recorte, o «no trae». Después contestá:

1. ¿Qué dato te falta para sortear los casos de IFBench y saber si alcanza para preferir el de 8B al de 30B?
2. ¿Qué dice el recorte sobre casos repetidos entre esas pruebas y el entrenamiento?
3. Escribí una frase sobre el español que la ficha sí respalda y una que no.

Anotá lo que está y lo que falta. No hace falta juzgar a quien hizo el modelo, y un dato que no está en el recorte puede estar en otro documento.

> **Fuentes:** las respuestas de las partes 1, 2, 4 y 5 son de [GSM8K](https://github.com/openai/grade-school-math), de Karl Cobbe y otros (OpenAI, 2021), [licencia MIT](https://github.com/openai/grade-school-math/blob/master/LICENSE). Cambios: se dejó solo el número final, se contaron los pasos y se tomaron los primeros 60 problemas. La ficha es de [Granite-4.2-8B](https://huggingface.co/ibm-granite/granite-4.2-8b), Granite Team, IBM, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: recorte y traducción. Las frases, los programas y las cuentas son propios.
