# De tres puntajes a una tabla entrenada

**Ayuda permitida: documentación.** Las tres lecturas, una calculadora y la [referencia de Python](https://docs.python.org/es/3.14/reference/expressions.html#the-power-operator). Las predicciones van sin ayuda. Los textos y los casos son ficticios.

**Qué necesitás.** Python 3 en tu máquina, sin instalar bibliotecas. Guardá cada programa en un archivo y correlo desde la terminal, parado en esa carpeta: `python3 puntajes.py`, o `py puntajes.py` en Windows. **Si no podés usar Python,** hacé igual las partes 1, 2, 3 y 5, que salen con papel y calculadora. En la parte 4, contá la tabla, escribí las predicciones y compará con las salidas de la solución. Anotá que no lo corriste.

**Redondeá a 3 decimales.** Una diferencia de 1 en el último vale. Por el redondeo, una fila puede sumar 0.999 o 1.001.

**Antes de cada comprobación,** escribí qué esperás y qué te haría cambiar de idea. No borres la predicción. Cerrá cada parte con algo que tu prueba no demuestra.

**Podés hacer la clase en dos sesiones.** Cortá al terminar la parte 3.

## 1. Puntajes a mano (20 min)

Usá `2 ** 0.5` = 1.414.

| Fila | pan | leche | té |
| --- | --- | --- | --- |
| A | 3 | 1 | 0 |
| B | 0 | −1 | −2 |
| C | 1.5 | 0.5 | 0 |

1. Calculá las tres probabilidades de cada fila. Escribí las potencias y el total.
2. En la fila A, alguien dice: «pan tiene 3 y leche tiene 1, así que pan es el triple de probable». ¿Cuántas veces más probable es?
3. Sin hacer la cuenta, ¿qué probabilidades da la fila 7, 6, 5? ¿Con cuál de las tres filas coincide?
4. Inventá una fila con tres puntajes negativos que dé las mismas probabilidades que A.
5. Copiá la función `probabilidades` de la primera lectura en `puntajes.py` y comprobá todo.

**Si un número no coincide,** compará primero las potencias, después el total y recién después la división.

**Para retomar:** guardá `puntajes.py`.

## 2. La temperatura, por dos caminos (25 min)

Una fila tiene los puntajes 2, 1 y 1 para pan, leche y té.

1. Calculá sus probabilidades con temperatura 1.
2. Con temperatura 1/2: hacé la cuenta dividiendo los puntajes y también elevando al cuadrado las probabilidades del punto 1. Las dos tienen que coincidir.
3. Con temperatura 2: hacé la cuenta dividiendo los puntajes y también con la raíz cuadrada de las probabilidades. La raíz de 0.5 es 0.707 y la de 0.25, 0.5.
4. Agregá a `puntajes.py` una función `con_temperatura(fila, temperatura)`. Recibe una fila de puntajes y devuelve **otra** fila, con cada puntaje dividido. Comprobá los puntos 1, 2 y 3 con `probabilidades(con_temperatura(fila, 0.5))` y las otras temperaturas.
5. Predecí qué pasa con las probabilidades si la temperatura es 100. Correlo.

**Si los dos caminos no coinciden,** fijate si volviste a dividir por la suma nueva: los cuadrados y las raíces solos no suman 1.

**Para retomar:** guardá las dos cuentas de cada temperatura.

## 3. Empujones a mano (25 min)

Después de `tengo` siguió `pan` tres veces y `té` una. Los dos puntajes empiezan en 0 y el paso es 1.

| Probabilidad | 8/9 | 4/5 | 2/3 | 1/2 | 1/3 | 1/5 | 1/9 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sorpresa | 0.170 | 0.322 | 0.585 | 1.000 | 1.585 | 2.322 | 3.170 |

1. Hacé la primera pasada: primero `pan`, después `té`, con el puntaje de `pan` ya cambiado. Para cada uno escribí la sorpresa promedio como está, con un punto más y con uno menos. Son cuatro pares: `pan` cuenta tres veces en el promedio.
2. Hacé la segunda pasada. ¿Se mueve algo?
3. Compará las probabilidades finales con las proporciones contadas, 3/4 y 1/4. ¿Por qué el entrenamiento no llegó justo? ¿Qué le cambiarías?
4. ¿Entre qué enteros está la diferencia de puntajes que daría justo 3/4 y 1/4?

**Si en la segunda pasada algo se mueve,** revisá que hayas cambiado un solo puntaje por prueba y que hayas partido del último valor que quedó.

**Para retomar:** guardá las dos pasadas. **Este es un buen lugar para cortar.**

## 4. Toda la tabla (45 min)

El texto es este. `<fin>` es el token que marca el final:

```text
la gata mira la luna y la gata duerme y la luna mira la gata <fin>
```

**Primero contá (10 min).** Armá a mano la tabla de pares: qué sigue a cada token y con qué proporción. Hay 15 pares. Guardala: es tu referencia.

**Después completá (10 min).** Guardá este programa como `entrenar.py`. Faltan tres partes, marcadas con `____`. Algunas líneas que pueden ser nuevas:

- `from math import log2` trae `log2` de `math`, que viene con Python. Va una vez, al principio. Con `perf_counter` pasa lo mismo.
- `log2(p)` calcula a qué número hay que elevar 2 para llegar a `p`. Con 1/4 da −2. Al restarlo se suma la sorpresa, 2.
- `texto.split()` parte el texto en palabras.
- `for actual, siguiente in pares` toma los dos valores de cada par y les pone esos nombres.
- `range(pasadas)` hace que el `for` dé esa cantidad de vueltas.
- `round(x, 3)` redondea a 3 decimales.
- `perf_counter()` lee un reloj, en segundos.
- `entrenar` no tiene `return`: cambia por dentro el diccionario `puntajes` que recibe, y el cambio se ve afuera.
- El bloque que empieza en `pares = []` recorre el texto una vez. `anterior` recuerda la palabra de la vuelta pasada, y así se arma cada par. Después, los dos `for`, uno adentro del otro, ponen el puntaje inicial en cada fila y columna.

```python
from math import log2
from time import perf_counter

texto = "la gata mira la luna y la gata duerme y la luna mira la gata <fin>"
paso = 0.1
pasadas = 100
inicio = 0

def probabilidades(fila):
    potencias = {}
    total = 0
    for token in fila:
        potencias[token] = ____
        total = total + potencias[token]
    resultado = {}
    for token in potencias:
        resultado[token] = potencias[token] / total
    return resultado

def sorpresa(puntajes, pares):
    total = 0
    cantidad = 0
    for actual, siguiente in pares:
        p = probabilidades(puntajes[actual])[siguiente]
        total = total - log2(p)
        cantidad = cantidad + 1
    return total / cantidad

def entrenar(puntajes, pares, paso, pasadas):
    for pasada in range(pasadas):
        for actual in puntajes:
            for siguiente in puntajes[actual]:
                original = puntajes[actual][siguiente]
                ahora = sorpresa(puntajes, pares)
                puntajes[actual][siguiente] = original + paso
                mas = sorpresa(puntajes, pares)
                puntajes[actual][siguiente] = ____
                menos = sorpresa(puntajes, pares)
                if mas < ahora:
                    puntajes[actual][siguiente] = original + paso
                elif menos < ahora:
                    puntajes[actual][siguiente] = original - paso
                else:
                    puntajes[actual][siguiente] = ____

def redondear(fila):
    corta = {}
    for token in fila:
        corta[token] = round(fila[token], 3)
    return corta

pares = []
anterior = ""
puntajes = {}
for token in texto.split():
    puntajes[token] = {}
    if anterior != "":
        pares.append([anterior, token])
    anterior = token
for actual in puntajes:
    for siguiente in puntajes:
        puntajes[actual][siguiente] = inicio

print("Antes:", round(sorpresa(puntajes, pares), 3))
reloj = perf_counter()
entrenar(puntajes, pares, paso, pasadas)
print("Segundos:", round(perf_counter() - reloj, 2))
print("Después:", round(sorpresa(puntajes, pares), 3))
for actual in puntajes:
    print(actual, redondear(probabilidades(puntajes[actual])))
```

**Predecí y corré (25 min).** Escribí todas las predicciones antes de correr.

1. ¿Qué fila no se va a mover? ¿Qué probabilidades va a mostrar?
2. ¿Qué va a salir en la fila `la`? Correlo y compará con tu tabla contada cada fila que tenga cuentas. ¿Cuál es la mayor diferencia?
3. Agregá al final `print(probabilidades(puntajes["la"])["mira"])`, sin redondear. El número después de `e-` dice cuántos lugares correr el punto a la izquierda: `3e-05` es 0.00003. ¿Qué le pasa con 200 pasadas? ¿Y a la probabilidad de ese par en tu tabla contada?
4. Volvé a 100 pasadas. Agregá al final `print(redondear(puntajes["la"]))` y corré con `inicio = 0` y con `inicio = 5`. ¿Qué cambió y qué quedó igual? Compará con lo que decidiste en la tercera lectura.
5. Volvé a `inicio = 0`. Probá con `pasadas = 10`. Después, con 100 pasadas y `paso = 0.5`. En los dos casos, `gata` después de `la` queda más lejos de tu proporción contada que en la corrida del punto 2. ¿Es por la misma causa? Comprobalo cambiando una sola cosa por vez.

**Si sale `NameError: name '____' is not defined`,** queda una parte sin completar. **Con paso 0.1, 100 pasadas e inicio 0, `Después` tiene que dar 0.774.** Si da otro número, aunque sea menor que `Antes`, mirá la segunda y la tercera parte: tienen que usar `original`. **Si a los diez minutos no te sale,** abrí las tres líneas completas en la solución, marcá cuál te faltaba y seguí con las predicciones.

**Para retomar:** guardá las salidas de cada corrida con su paso, sus pasadas y su inicio.

## 5. Tres modelos en una carpeta (15 min)

Un equipo encuentra tres archivos con los puntajes de la misma fila. Nadie anotó cómo se hizo cada uno.

| Archivo | pan | leche | té |
| --- | --- | --- | --- |
| uno | 4 | 3 | −6 |
| dos | 1 | 0 | −9 |
| tres | 2 | 1.5 | −3 |

El informe dice: «El archivo dos aprendió menos que el uno: sus tres puntajes son más bajos. Lo borramos. El tres reparte más parejo entre pan y leche, así que se entrenó con otro texto. Lo guardamos como un modelo aparte».

¿Qué firmarías? Entregá tu dictamen con sus cuentas, qué queda sin saber y qué pedirías para saberlo.

**Para retomar:** guardá el dictamen antes de abrir la solución.

Los textos, el programa y los casos son propios.
