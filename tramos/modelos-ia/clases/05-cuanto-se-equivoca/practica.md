# De una fila a una decisión

Sin la parte optativa, la práctica suma 100 minutos, en las partes 1, 2, 3 y 5. La parte 4 es **optativa** y agrega 45. Lo demás de la clase se hace entero sin ella.

**Ayuda permitida: documentación.** Las tres lecturas, la tabla de sorpresas, una calculadora y, para la parte 4, el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/index.html). Las predicciones van sin ayuda. No hace falta ningún asistente. Todos los casos son ficticios.

**Decimales.** Buscá cada probabilidad como dice la tabla y anotá cada sorpresa con dos decimales. Redondeá el promedio a dos decimales, recién al final. El programa de la parte 4 no redondea la probabilidad, así que puede dar hasta 0,08 más o menos que la tabla. Una diferencia así vale.

**Podés hacer la clase en varias sesiones.** Los mejores lugares para cortar son antes de esta práctica, al terminar la parte 3 y al terminar la parte 5.

## 1. Partir 1 al medio (20 min)

1. **Sin la tabla.** Escribí la sorpresa de 1, 1/2, 1/8 y 1/32.
2. **Entre qué enteros.** Para 0,6, 0,3, 3/8 y 0,07, escribí primero entre qué dos enteros cae la sorpresa y por qué. Después buscala en la tabla.
3. **Justo en el medio.** 3/8 está justo en el medio entre 1/4 y 1/2. ¿Su sorpresa está justo en el medio entre 2 y 1?
4. **Duplicar.** Buscá 0,14 y 0,07. ¿Cuánto cambia la sorpresa? Usá esa regla para calcular la de 0,0035, que no está en la tabla.
5. **Al revés.** Un token tuvo 3,32 bits. ¿Qué probabilidad le daba el modelo?

Si un valor no cae entre tus dos enteros, revisá primero la fila y la columna, y después los enteros.

**Para retomar:** guardá la regla del punto 4 con tus palabras.

## 2. Dos modelos, las mismas frases (30 min)

Dos modelos se armaron contando pares en textos distintos. Cada fila dice cuántas veces siguió cada token. Lo que no figura tiene 0.

| Después de | Modelo A | Modelo B |
| --- | --- | --- |
| el | gato 4, perro 6 | gato 16, perro 4 |
| gato | come 2, duerme 2 | come 12, duerme 4 |
| perro | come 4, duerme 2 | come 4 |
| come | pan 4, pescado 2 | pan 15, pescado 1 |
| duerme | `<fin>` 4 | `<fin>` 4 |
| pan | `<fin>` 4 | `<fin>` 15 |
| pescado | `<fin>` 2 | `<fin>` 1 |

La probabilidad es la cuenta dividida por el total de su fila. En A, después de «el» hay 4 + 6 = 10, así que «gato» tiene 4/10 = 0,40.

Primera frase: **el gato come pescado `<fin>`**. Se miden cuatro tokens, desde «gato».

1. Contá en cuántos de los cuatro el que siguió era el más probable de su fila. Un empate en el primer lugar cuenta como sí. Con eso solo, anotá qué modelo elegirías.
2. Calculá la sorpresa de cada token y el promedio de cada modelo. Usá una tabla con el token, la probabilidad y la sorpresa.
3. Multiplicá las cuatro probabilidades de cada modelo. ¿Qué modelo le daba más probabilidad a la frase? ¿Coincide con el promedio?
4. Explicá en dos renglones por qué el punto 1 y el punto 2 no eligen lo mismo.

Segunda frase: **el gato come pan `<fin>`**.

5. Antes de calcular, anotá cuál esperás que gane. Calculá los dos promedios.
6. Hay que elegir un solo modelo para las dos frases juntas. ¿Sobre cuántos tokens promediás? ¿Cuál elegís?

Si tus puntos 2 y 3 no eligen el mismo modelo, hay un error de cuenta: revisá primero los totales de cada fila.

**Para retomar:** guardá las dos tablas.

## 3. El que casi no leyó (30 min)

Otros dos modelos usan la misma lista de **8 tokens**: el, gato, perro, come, duerme, y, pescado y `<fin>`. Se armaron contando pares en estas frases, cada una terminada en `<fin>`:

1. el gato come pescado
2. el perro duerme
3. el gato duerme y el perro come
4. el perro come y duerme
5. el gato come y duerme
6. el perro duerme y el gato come pescado
7. el perro come pescado y duerme
8. el gato duerme y come pescado

El modelo **corto** contó solo las dos primeras. El modelo **largo** contó las ocho.

| Después de | Corto | Largo |
| --- | --- | --- |
| el | gato 1, perro 1 | gato 5, perro 5 |
| gato | come 1 | come 3, duerme 2 |
| perro | duerme 1 | come 3, duerme 2 |
| come | pescado 1 | pescado 4, y 2, `<fin>` 1 |
| duerme | `<fin>` 1 | `<fin>` 4, y 3 |
| y | ninguna cuenta | duerme 3, el 2, come 1 |
| pescado | `<fin>` 1 | `<fin>` 3, y 1 |

La prueba tiene dos frases que no están en esa lista: **el gato duerme `<fin>`** y **el perro come pescado `<fin>`**. Se miden 3 + 4 = 7 tokens.

1. Calculá la sorpresa de los siete tokens en cada modelo, con las cuentas tal como están. Marcá los que tienen probabilidad 0.
2. Alguien informa: «En el modelo corto promedié los que tenían número. Le gana al largo». Repetí su cuenta. ¿Cuántos tokens midió en cada modelo? ¿Qué está premiando?
3. Sumá 1 a cada cuenta en los dos modelos. Escribí entera la fila de «gato» del modelo corto, con sus 8 casillas, y comprobá que sume 1.
4. Antes de calcular, anotá qué esperás que pase con los dos promedios. Después calculalos sobre los siete tokens.
5. ¿Qué modelo elegís? ¿Cuánto da repartir parejo entre los 8? ¿Dónde queda cada uno?
6. ¿Qué probabilidad tiene cada token después de «y» en el modelo corto, antes y después de sumar 1?

Si una fila no suma 1, fijate si dividiste por el total nuevo, que es el total viejo más 8.

**Para retomar:** guardá los cuatro promedios. Los vas a usar en la entrega.

## 4. Optativa: que lo cuente un programa (45 min)

**Esta parte es optativa.** Si la salteás, no tenés un programa que repita la medición. Las cuentas de la parte 3 ya muestran lo mismo: pasá a la parte 5.

Guardá esto en un archivo `medir.py`. Tiene cuatro huecos, marcados con `____`.

```python
TOKENS = ["el", "gato", "perro", "come", "duerme", "y", "pescado", "<fin>"]

corto = {
    "el": {"gato": 1, "perro": 1},
    "gato": {"come": 1},
    "perro": {"duerme": 1},
    "come": {"pescado": 1},
    "duerme": {"<fin>": 1},
    "y": {},
    "pescado": {"<fin>": 1},
}
largo = {
    "el": {"gato": 5, "perro": 5},
    "gato": {"come": 3, "duerme": 2},
    "perro": {"come": 3, "duerme": 2},
    "come": {"pescado": 4, "y": 2, "<fin>": 1},
    "duerme": {"<fin>": 4, "y": 3},
    "y": {"duerme": 3, "el": 2, "come": 1},
    "pescado": {"<fin>": 3, "y": 1},
}
prueba = [
    ["el", "gato", "duerme", "<fin>"],
    ["el", "perro", "come", "pescado", "<fin>"],
]


def sorpresa(p):
    if p == 0:
        return None
    resto = 1
    cortes = 0
    while resto > p:
        resto = resto * 0.9999306876841536
        cortes = cortes + 1
    return round(cortes / 10000, 2)


def probabilidad(cuentas, actual, siguiente, extra):
    fila = cuentas[actual]
    total = 0
    for token in TOKENS:
        if token in fila:
            total = total + fila[token]
    veces = 0
    if siguiente in fila:
        veces = fila[siguiente]
    return ____


def promedio(cuentas, frases, extra):
    suma = 0
    medidos = 0
    for frase in frases:
        actual = None
        for token in frase:
            if actual != None:
                s = sorpresa(probabilidad(cuentas, actual, token, extra))
                if s == None:
                    return None
                suma = ____
                medidos = ____
            actual = ____
    return round(suma / medidos, 2)


print("sorpresas:", sorpresa(1 / 2), sorpresa(1 / 8), sorpresa(1 / 3), sorpresa(0))
print("sin sumar:", promedio(corto, prueba, 0), promedio(largo, prueba, 0))
print("sumando 1:", promedio(corto, prueba, 1), promedio(largo, prueba, 1))
```

**Lo que puede ser nuevo:**

- `/` divide: `3 / 4` da `0.75`. En Python los decimales van con punto.
- `round(x, 2)` redondea a dos decimales: `round(0.2857, 2)` da `0.29`. No escribe ceros al final: 2,50 sale como `2.5`.
- `len(TOKENS)` da cuántos elementos tiene la lista: `8`.
- `corto` es un **diccionario de diccionarios**: cada token lleva a su fila, y cada fila lleva a sus cuentas. `corto["el"]` es `{"gato": 1, "perro": 1}` y `corto["el"]["gato"]` es `1`.
- `prueba` es una lista de listas: cada elemento es una frase.

**Cómo hace la cuenta `sorpresa`.** Hace lo mismo que la tira, con cortes mucho más chicos. Cada corte multiplica por 0,99993…, un número elegido para que 10 000 cortes seguidos dejen la mitad. El programa cuenta los cortes hasta llegar a `p` y los divide por 10 000: eso da mitades, con decimales.

**Dónde se corre.** En tu computadora, con Python 3 y sin internet: abrí una terminal en la carpeta del archivo y escribí `python3 medir.py`. En Windows puede ser `py medir.py`. Si no tenés Python, sirve la consola de [python.org/shell](https://www.python.org/shell/), pegando una función por vez. **Si no podés correrlo**, completá los huecos en papel, compará con la solución, que trae las salidas, y anotá que no lo corriste.

1. **Completá los cuatro huecos.** En `probabilidad`, `extra` es lo que se le suma a cada cuenta. En `promedio`, seguí con lápiz la primera frase para decidir qué va al final de cada vuelta.
2. **Predecí las tres líneas** que va a mostrar. Usá tus resultados de la parte 3.
3. **Corré y compará.** Si sale `NameError: name '____' is not defined`, quedó un hueco. Si un promedio se aleja más de 0,08 del tuyo, buscá qué token difiere: agregá `print(actual, token, s)` debajo de la línea que calcula `s`.
4. **Una fila entera.** Agregá al final estas líneas. ¿Qué tiene que salir? ¿Y si cambiás `"gato"` por `"y"`?

```python
total = 0
for token in TOKENS:
    total = total + probabilidad(corto, "gato", token, 1)
print(round(total, 6))
```

5. **La versión que saltea.** Copiá `promedio` con otro nombre, `promedio_salteando`. En la copia, reemplazá las cuatro líneas que van desde `if s == None:` hasta la que cambia `medidos` por estas:

```python
                if s != None:
                    suma = suma + s
                    medidos = medidos + 1
```

   Corré `print(promedio_salteando(corto, prueba, 0), promedio_salteando(largo, prueba, 0))` y compará con tu parte 3.

6. **Un modelo terco.** Este espera siempre «y», salvo en dos filas. Predecí qué da con `promedio_salteando` y `extra` en 0, y qué da con `promedio` y `extra` en 1. Corré las dos y explicá cuál le creés.

```python
terco = {
    "el": {"y": 1},
    "gato": {"y": 1},
    "perro": {"y": 1},
    "come": {"y": 1},
    "duerme": {"<fin>": 1},
    "y": {"el": 1},
    "pescado": {"y": 1},
}
print(promedio_salteando(terco, prueba, 0), promedio(terco, prueba, 1))
```

**Para retomar:** guardá `medir.py` y sus salidas.

## 5. El informe que llegó (20 min)

Un equipo tiene que elegir un modelo que **complete mensajes y avise dónde terminan**. Los dos candidatos leyeron «hoy llevo pan al club `<fin>`». Le mandan esta tabla, con la probabilidad que le daban a lo que siguió, y este informe:

| Siguió | Modelo X | Modelo Y |
| --- | --- | --- |
| llevo | 1/2 | 1/4 |
| pan | 1/4 | 1/4 |
| al | 1/2 | 1/4 |
| club | 1/4 | 1/4 |
| `<fin>` | 1/32 | 1/2 |

> Los dos modelos usan la misma lista de tokens. A los dos les sumamos 1 en todas las cuentas antes de medir, así que no quedó ninguna probabilidad en 0. Modelo X: 6 bits en 4 tokens, promedio 1,5. Modelo Y: 9 bits en 5 tokens, promedio 1,8. Las cuentas se revisaron dos veces. Recomendamos el modelo X.

Aprobá, rechazá o poné una condición. Entregá lo que firmarías, con tus cuentas y con lo que esa tabla no permite afirmar.

**Para retomar:** guardá el dictamen antes de abrir la solución.

Los textos, las tablas, los programas y el informe son propios.
