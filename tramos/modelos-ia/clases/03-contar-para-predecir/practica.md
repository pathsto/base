# De tu tabla a tu programa

**Ayuda permitida: documentación.** Las cuatro lecturas y las secciones [7.2](https://docs.python.org/es/3.14/tutorial/inputoutput.html#reading-and-writing-files) y [5.5](https://docs.python.org/es/3.14/tutorial/datastructures.html#dictionaries) del tutorial de Python. La parte 1 y todas las predicciones van sin ayuda. Los textos son ficticios.

**Qué necesitás.** Papel, un editor de texto y Python 3 en tu computadora, sin instalar bibliotecas. Creá una carpeta y guardá todo ahí. Abrí la terminal en esa carpeta y corré cada programa con `python3 nombre.py`. En Windows puede ser `py nombre.py`.

**Si algo falla:**

- `FileNotFoundError`: el archivo no está en la carpeta desde la que corrés, o quedó con otro nombre, como `gato.txt.txt`.
- `UnicodeDecodeError`: volvé a guardar el texto eligiendo UTF-8.
- El primer token sale con `\ufeff` adelante: volvé a guardarlo como UTF-8, no como «UTF-8 con BOM».
- `IndentationError` o `SyntaxError`: contá los espacios de la línea que marca y de la de arriba, y revisá los dos puntos.
- Otro error, o no tenés Python: seguí en papel, con las tablas. La solución trae los programas y sus salidas. Anotá qué no corriste.

**Antes de correr** escribí qué esperás ver. **Al comparar**, pará en la primera diferencia y no borres tu predicción. Las proporciones se redondean a dos decimales, y una diferencia de 0,01 vale.

**Podés hacerla en dos sesiones.** Cortá al terminar la parte 2.

## 1. La tabla a mano (35 min)

El texto tiene doce palabras:

> el gato come y el gato duerme y el perro come solo

- Agregá `<fin>`, que queda como token número trece. Antes de escribir los pares, decí cuántos van a ser.
- Escribí todos los pares, en orden, y después la tabla de cuentas con una fila por token distinto. Poné el total de cada fila.
- Hacé la tabla de proporciones, como fracción y con dos decimales. Controlá cada fila con las fracciones.
- `come` aparece dos veces. ¿Qué diferencia hay entre su fila y la de `duerme`? ¿Por qué las dos suman 1?
- ¿Qué fila no se puede pasar a proporciones? Explicá por qué sin decir solo «porque está vacía».
- Alguien ve dos palabras, `perro come`, y quiere saber qué sigue. ¿Qué contesta tu tabla? ¿Y si las dos palabras fueran `gato come`? Explicá la relación entre las dos respuestas.

**Para retomar:** guardá las dos tablas. Son la referencia del resto de la práctica.

## 2. El texto, desde un archivo (20 min)

Guardá el texto de la parte 1 en `gato.txt`, en UTF-8, sin `<fin>` y en un solo renglón. Guardá esto como `leer.py`:

```python
with open("gato.txt", encoding="utf-8") as archivo:
    texto = archivo.read()
tokens = texto.split()
tokens.append("<fin>")
print(tokens)
```

- Predecí la salida y correlo.
- Partí el texto en tres renglones, donde quieras, y agregá dos espacios de más entre dos palabras. Predecí qué cambia en la lista y correlo. Después dejá el archivo como estaba.
- Guardá otro archivo, `cafe.txt`, con `el café abre hoy`. Leelo primero con `encoding="utf-8"` y después con `encoding="cp1252"`. ¿Cuántos tokens hay en cada caso? ¿Cuáles cambiaron? ¿Python avisó algo?
- Vaciá `cafe.txt` y predecí la lista.

**Para retomar:** dejá `gato.txt` como al principio y `leer.py` con `encoding="utf-8"`. Si cortás acá, la próxima sesión empieza con el programa de la parte 3.

## 3. Una fila por token (30 min)

Copiá este programa como `pares.py` y completá los cuatro lugares marcados con `____`.

```python
def leer_tokens(nombre):
    with open(nombre, encoding="utf-8") as archivo:
        texto = archivo.read()
    tokens = texto.split()
    tokens.append(____)
    return tokens

def contar(tokens):
    cuentas = {}
    for token in tokens:
        cuentas[token] = ____
    actual = ""
    for siguiente in tokens:
        if actual != "":
            fila = cuentas[____]
            if siguiente in fila:
                fila[siguiente] = fila[siguiente] + 1
            else:
                fila[siguiente] = 1
        actual = ____
    return cuentas

cuentas = contar(leer_tokens("gato.txt"))
for token in cuentas:
    print(token, cuentas[token])
```

- Predecí los ocho renglones con tu tabla de la parte 1. Corré y compará **renglón por renglón**.
- Agregá al final un control: que sume todas las cuentas de todas las filas y muestre el total. ¿Cuánto tiene que dar?
- Agregale cuatro espacios a la izquierda a la línea `actual = siguiente`, para que quede adentro del `if actual != "":`. Predecí qué sale y por qué, y ejecutá el programa. Después volvé al original.

**Para retomar:** guardá `pares.py` completo, con el control del total.

## 4. Dividir, controlar y preguntar (35 min)

Seguí en `pares.py`. Escribí una función `proporciones(fila)` que devuelva un diccionario nuevo, y otra, `suma_de(fila)`, que devuelva la suma de los valores de una fila.

- Para cada token con cuentas, mostrá su fila de proporciones con `round` a dos decimales. Para el que no tiene, mostrá `sin cuentas`. Compará con tu tabla a mano.
- Mostrá si cada fila con cuentas suma 1, primero con `suma == 1` y después con la tolerancia de la lectura. ¿Hay diferencias con este texto?
- Guardá este texto en `luna.txt` y corré todo con él. Antes, predecí a mano solo la fila de `la`, el total de cuentas y la fila que queda sin proporciones:

> la nena abre la puerta y la nena ve la nieve y la luna cuida la puerta

- ¿Qué fila falla con `==` y pasa con la tolerancia? Escribí la suma que muestra el programa y con cuánto se aleja de 1. ¿Cuánto se alejaría si se salteara una cuenta al dividir y el total siguiera siendo 6? ¿Y si se hubiera perdido al contar?
- Pedile al programa `cuentas["<fin>"]` y calculá una proporción con ella, dividiendo de verdad por el total. ¿Cómo termina?
- **Con un texto tuyo.** Escribí entre 15 y 25 palabras, en minúsculas y sin signos, con una palabra que aparezca por lo menos tres veces y no siempre con la misma detrás. Antes de correr, contá a mano la fila de esa palabra y el total de cuentas. No uses datos personales de nadie.

**Para retomar:** guardá las salidas de los tres textos junto a tus predicciones.

## 5. El aviso del río (20 min)

Una compañera quiere predecir qué palabra sigue en los avisos de un pueblo. Su texto, en `rio.txt`, es:

> cuando llueve el río crece y el puente cierra y el río baja

Usó la función `leer_tokens` de la clase, y contó con esta:

```python
def contar(tokens):
    cuentas = {}
    for token in tokens:
        cuentas[token] = {}
    actual = ""
    for siguiente in tokens:
        if actual != "":
            fila = cuentas[siguiente]
            if actual in fila:
                fila[actual] = fila[actual] + 1
            else:
                fila[actual] = 1
        actual = siguiente
    return cuentas
```

Escribió: «El texto tiene 13 palabras y las cuentas suman 13. Todas las filas con cuentas suman 1, con una tolerancia de una millonésima. Queda una sola fila sin cuentas, como tiene que ser. La tabla está lista para predecir qué sigue».

Aprobá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

**Para retomar:** guardá el dictamen antes de abrir la solución. Dejá escrito qué esperás que confirme o contradiga.

Los textos, los programas y los encargos son propios.
