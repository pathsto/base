# Un token de punta a punta

**Ayuda permitida: documentación.** Las tres lecturas, una calculadora y la [referencia de Python](https://docs.python.org/es/3.14/tutorial/datastructures.html). Las predicciones van sin ayuda. Los textos y los casos son ficticios.

**Qué necesitás.** Python 3 en tu máquina, sin instalar bibliotecas. Guardá el programa en un archivo y correlo desde la terminal, parado en esa carpeta: `python3 seguir.py`, o `py seguir.py` en Windows. **Si no podés usar Python,** hacé las partes 1, 2, 4 y 6 con papel y calculadora. En las partes 3 y 5, escribí las predicciones y compará con las salidas de la solución. Anotá que no lo corriste.

**Redondeá a 3 decimales** recién al final de cada cuenta: hasta ahí usá fracciones como 2/3. Una diferencia de 1 en el último vale.

**Antes de cada comprobación,** escribí qué esperás y qué te haría cambiar de idea. No borres la predicción. Cerrá cada parte con algo que tu prueba no demuestra.

**Podés hacer la clase en dos o tres sesiones.** Cortá al terminar la parte 2 y, si hace falta, al terminar la parte 4.

El modelo es el de las lecturas:

| Token | Vector | Fila de salida (A, B) |
| --- | --- | --- |
| `té` | (2, 0) | (1, 0) |
| `pan` | (−1, 0) | (0, 1) |
| `primero` | (0, 1) | (−1, −1) |
| `<fin>` | (0, −1) | (0, 0) |

| | Posición 1 | Posición 2 | Posición 3 |
| --- | --- | --- | --- |
| Vector del lugar | (0, −1) | (0, 1) | (0, 0) |

| | Query | Key | Value |
| --- | --- | --- | --- |
| Fila 1 | (0, 1) | (0, 1) | (3, 0) |
| Fila 2 | (−1, 0) | (1, 0) | (0, 0) |

| Unidad | Pesos | Umbral |
| --- | --- | --- |
| A | 1 y 2 | 1.5 |
| B | −1 y 2 | 1 |

## 1. Al revés, con posición (30 min)

Seguí a `primero` en `pan té primero`.

1. Predecí: ¿qué comida va a quedar más probable? ¿Los pesos 2/3, 1/6 y 1/6 cambian de lugar?
2. Sumá a cada token su posición. Calculá la key y el value de los tres, y la query de `primero`.
3. Hacé las comparaciones y los pesos. Juntá los values y sumá el vector de `primero`.
4. Calculá qué da cada unidad, los cuatro puntajes y las cuatro probabilidades.

**Si algo no cierra,** controlá en este orden: que los pesos sumen 1, que el segundo número de la suma final sea 1 y que las probabilidades sumen 1, salvo el redondeo.

**Para retomar:** guardá la cuenta entera en una hoja.

## 2. Sin posición (25 min)

Ahora cada token entra con su vector solo, sin sumarle nada.

1. Buscá lo que decidiste en la segunda lectura para `té pan primero` y `pan té primero` sin posición. Ahora predecí si `té` y `pan` van a quedar empatados.
2. Hacé las dos cuentas hasta las unidades. ¿En qué paso se ve que van a terminar igual?
3. Calculá las probabilidades. Usá que 2 elevado a 1.7 es 3.249 y a −1.7, 0.308.
4. ¿Cuál de las dos frases queda mal respondida? ¿Por qué justo esa?

**Si las dos cuentas te dan distinto,** fijate que `primero` conserve la misma query en las dos y que cada token lleve su value adonde vaya.

**Para retomar:** guardá las dos cuentas. **Este es un buen lugar para cortar.**

## 3. Con el programa (35 min)

Guardá este programa como `seguir.py`. Faltan tres partes, marcadas con `____`. Cada paso lleva un comentario con el nombre que usaron las lecturas. Algunas cosas que pueden ser nuevas:

- **Una lista se lee por lugar, y se empieza a contar en 0.** `vector[0]` es el primer número. En una lista de listas, `tabla[1][0]` es la segunda fila, primer número. Por eso el lugar 1 del texto es `posiciones[0]`.
- `lista.append(x)` agrega `x` al final. `len(lista)` dice cuántos elementos tiene.
- `range(3)` recorre 0, 1 y 2.
- `texto.split()` parte el texto en palabras, y `2 ** x` es 2 elevado a `x`.
- `pesos, suma, resultados, probabilidades = seguir(...)` toma los cuatro elementos de la lista que devuelve `seguir`, en ese orden.

```python
vectores = {"té": [2, 0], "pan": [-1, 0], "primero": [0, 1], "<fin>": [0, -1]}
posiciones = [[0, -1], [0, 1], [0, 0]]
query = [[0, 1], [-1, 0]]
key = [[0, 1], [1, 0]]
value = [[3, 0], [0, 0]]
unidades = [[1, 2], [-1, 2]]
umbrales = [1.5, 1]
salida = {"té": [1, 0], "pan": [0, 1], "primero": [-1, -1], "<fin>": [0, 0]}

def pasar(vector, tabla):
    uno = vector[0] * tabla[0][0] + vector[1] * tabla[1][0]
    dos = vector[0] * tabla[0][1] + vector[1] * tabla[1][1]
    return [uno, dos]

def comparar(a, b):
    return a[0] * b[0] + a[1] * b[1]

def repartir(puntajes):
    total = 0
    for puntaje in puntajes:
        total = total + 2 ** puntaje
    partes = []
    for puntaje in puntajes:
        partes.append(2 ** puntaje / total)
    return partes

def seguir(texto, con_posicion):
    # 1. Vector de cada token, con o sin su posición
    entradas = []
    lugar = 0
    for token in texto.split():
        entrada = vectores[token]
        if con_posicion:
            entrada = [entrada[0] + posiciones[lugar][0], entrada[1] + ____]
        entradas.append(entrada)
        lugar = lugar + 1
    ultimo = entradas[lugar - 1]
    # 2. Atención: solo el último token hace su query
    pregunta = pasar(ultimo, ____)
    comparaciones = []
    for entrada in entradas:
        comparaciones.append(comparar(pregunta, pasar(entrada, key)))
    pesos = repartir(comparaciones)
    # 3. Suma: su propio vector más los values, cada uno con su peso
    suma = ultimo
    for lugar in range(len(entradas)):
        aporte = pasar(entradas[lugar], ____)
        suma = [suma[0] + pesos[lugar] * aporte[0], suma[1] + pesos[lugar] * aporte[1]]
    # 4. Capa de unidades
    resultados = []
    for numero in range(len(unidades)):
        resultado = comparar(suma, unidades[numero]) - umbrales[numero]
        if resultado < 0:
            resultado = 0
        resultados.append(resultado)
    # 5. Un puntaje por token del vocabulario, y las probabilidades
    puntajes = []
    for token in salida:
        puntaje = 0
        for numero in range(len(unidades)):
            puntaje = puntaje + resultados[numero] * salida[token][numero]
        puntajes.append(puntaje)
    partes = repartir(puntajes)
    probabilidades = {}
    lugar = 0
    for token in salida:
        probabilidades[token] = partes[lugar]
        lugar = lugar + 1
    return [pesos, suma, resultados, probabilidades]

def redondear(numeros):
    cortos = []
    for numero in numeros:
        cortos.append(round(numero, 3))
    return cortos

def mostrar(texto, con_posicion):
    pesos, suma, resultados, probabilidades = seguir(texto, con_posicion)
    print(texto, "| con posición:", con_posicion)
    print("  pesos", redondear(pesos), "suma", redondear(suma), "unidades", redondear(resultados))
    for token in probabilidades:
        print("   ", token, round(probabilidades[token], 3))

mostrar("té pan primero", True)
mostrar("pan té primero", True)
mostrar("té pan primero", False)
mostrar("pan té primero", False)
```

1. Antes de completar, buscá en `seguir` dónde se calculan los pesos 2/3, 1/6 y 1/6 de tu cuenta, dónde se suma el vector de `primero` a lo que da la atención y dónde una unidad que no pasa el umbral queda en 0. Anotá el número de comentario de cada uno.
2. Completá las tres partes. En la primera, el segundo número de la suma; en las otras dos, qué tabla se usa.
3. Escribí qué esperás de las cuatro corridas y corré. Compará con tus cuentas y con la lectura.
4. En las dos corridas sin posición, compará los números de punta a punta. ¿Hay alguno distinto?
5. Buscá lo que decidiste en la segunda lectura para `té primero pan` y `primero té pan`. Agregá al final estas dos líneas y corré:

```python
mostrar("té primero pan", True)
mostrar("primero té pan", True)
```

6. En esas dos, la posición está puesta. Calculá la query de `pan` y explicá lo que ves.

**Si sale `NameError: name '____' is not defined`,** queda una parte sin completar. **Si sale `IndexError`,** el texto tiene más de tres palabras y no hay posición para la cuarta. **Si sale `KeyError`,** usaste una palabra que no está en el vocabulario; fijate también en la tilde de `té`. **Si a los diez minutos no te sale,** abrí las tres líneas en la solución, marcá cuál te faltaba y seguí con las predicciones.

**Para retomar:** guardá `seguir.py` completo y su salida.

## 4. Tabla por tabla (25 min)

1. Contá a mano los parámetros del modelo: una línea por tabla, con filas por columnas, y el total. En la capa de unidades no te olvides de los umbrales.
2. Agregá esto al final de `seguir.py` y comprobá. `vectores.values()` da las filas del diccionario sin los nombres, y `[umbrales]` arma una tabla de una sola fila.

```python
def contar(tabla):
    total = 0
    for fila in tabla:
        total = total + len(fila)
    return total

tablas = [["vectores", vectores.values()], ["posiciones", posiciones], ["query", query],
          ["key", key], ["value", value], ["unidades", unidades], ["umbrales", [umbrales]],
          ["salida", salida.values()]]
todas = 0
for nombre, tabla in tablas:
    print(nombre, contar(tabla))
    todas = todas + contar(tabla)
print("total", todas)
```

3. Los parámetros de la fila `<fin>` en la tabla de vectores no se usaron en ninguna corrida. ¿Los contaste? ¿Corresponde?
4. Otro modelo tiene la misma forma y otro tamaño: 1000 tokens, 50 lugares, vectores de 8 números y 16 unidades. Queries, keys y values también tienen 8 números. Contá sus parámetros.
5. Alguien pasa los vectores, las queries, las keys y los values de 8 a 16 números. Los tokens, los lugares y las unidades siguen siendo los mismos. Predecí por cuánto se multiplica cada tabla y si el total se duplica. Después contá.

**Si tu cuenta no coincide con el programa,** compará línea por línea, no el total: dos errores se pueden compensar.

**Para retomar:** guardá las dos tablas de conteo. **También podés cortar acá.**

## 5. Empujar un vector (15 min)

Si los vectores son parámetros, se ajustan como los demás: probar un poco más y un poco menos, y quedarse con lo que baja la sorpresa promedio. Los ejemplos son dos. Después de `té pan primero` tiene que seguir `té`, y después de `pan té primero`, `pan`.

Agregá esto al final. `log2(p)` dice a qué número hay que elevar 2 para llegar a `p`. Con el signo cambiado, es la sorpresa.

```python
from math import log2

def sorpresa(texto, siguiente):
    return -log2(seguir(texto, True)[3][siguiente])

def probar(token, cambio):
    original = vectores[token][0]
    vectores[token][0] = original + cambio
    una = sorpresa("té pan primero", "té")
    otra = sorpresa("pan té primero", "pan")
    print(token, cambio, round(una, 3), round(otra, 3), "promedio", round((una + otra) / 2, 3))
    vectores[token][0] = original

probar("pan", 0)
probar("pan", 0.1)
probar("pan", -0.1)
probar("<fin>", 0.1)
probar("<fin>", -0.1)
```

`probar` mueve el primer número del vector de un token, muestra la sorpresa en cada ejemplo y el promedio, y deja el número como estaba.

1. Predecí qué hace la sorpresa de cada ejemplo cuando el primer número de `pan` pasa de −1 a −1.1. Corré.
2. ¿Con qué cambio te quedás? ¿Mejora en los dos ejemplos?
3. ¿Qué pasa con `<fin>`? ¿Por qué?

**Si el renglón `pan 0` no da 0.175 y 0.644,** tu modelo no es el de la parte 3: fijate si quedó alguna tabla cambiada.

**Para retomar:** guardá la salida.

## 6. Un cambio que pasa las pruebas (25 min)

El equipo quiere que el modelo responda la **última** de las dos comidas, en vez de la primera. La palabra `primero` queda como está: solo cambia lo que se espera de ella.

Una persona cambia un solo parámetro, el 3 de la tabla de values, por −3. Corre dos pruebas. Con `té pan primero` gana `pan`, y con `pan té primero` gana `té`. Propone darlo por terminado.

¿Lo firmarías? Entregá tu dictamen con la prueba que lo sostiene. Si no lo firmás, proponé otro cambio de **un solo número** y mostrá que resuelve lo que este no. Decí qué queda sin comprobar.

**Para retomar:** guardá el dictamen antes de abrir la solución.

Los textos, el programa, los números del modelo y los casos son propios.
