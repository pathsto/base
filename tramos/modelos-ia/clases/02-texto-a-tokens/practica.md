# Un tokenizer hecho a mano

**Ayuda permitida: documentación.** Las tres lecturas y el tutorial de Python, secciones [3.1](https://docs.python.org/es/3.14/tutorial/introduction.html) y [5.5](https://docs.python.org/es/3.14/tutorial/datastructures.html#dictionaries). Las predicciones y las uniones a mano van sin ayuda. Los textos son inventados.

**Dónde se corre.** Elegí una:

- **En tu máquina, con Python 3.** Guardá el programa de la parte 2 en un archivo `tokens.py` y correlo desde una terminal con `python3 tokens.py`. En Windows suele ser `py tokens.py`. No hace falta internet. Python se baja gratis de [python.org/downloads](https://www.python.org/downloads/).
- **En la consola de [python.org/shell](https://www.python.org/shell/)**, gratis y sin cuenta. Pegá una función por vez y apretá *Enter* en un renglón vacío después de cada una. Si corregís una, volvé a pegar solo esa. Si recargás la página, se borra todo.
- **Si no podés usar ninguna**, seguí cada llamada en papel y compará con la solución, que trae las salidas. En la parte 4, hacé a mano solo las dos primeras uniones de cada muestra y usá la tabla de la solución para sacar la conclusión. Anotá que no lo corriste.

**Si aparece `NameError: name '____' is not defined`**, quedó un hueco sin completar. **Si aparece un `IndentationError`**, contá los espacios de la línea que marca y de la de arriba. **Si un programa no termina**, apretá Ctrl+C y mirá qué línea tendría que hacer avanzar a `i`.

**Antes de comprobar** escribí qué esperás. **Al comparar**, pará en la primera diferencia y no borres tu predicción.

**Podés hacer la clase en dos sesiones.** Cortá al terminar la parte 2.

## 1. Cuatro uniones a mano (30 min)

El texto es `error terror horror`. Son tres palabras que se escriben igual en castellano y en inglés. Escribí el espacio como `_`.

1. Partilo en caracteres y numeralos. ¿Cuántos hay?
2. Contá todos los pares de vecinos. Comprobá que la suma sea la cantidad de pedazos menos uno. Si no da, volvé a contar antes de seguir.
3. Hacé cuatro uniones con las reglas de la primera lectura. **Si hay empate, gana el par que aparece primero en el texto.** Copiá la tabla y agregá filas:

| Unión | Par elegido | Su cuenta | ¿Hubo empate? ¿Con quién? | Cómo queda | Pedazos |
| --- | --- | --- | --- | --- | --- |
| 1 | ____ | ____ | ____ | ____ | ____ |

4. Pegá los pedazos de la última fila. ¿Volvió el texto?
5. Escribí la lista de las cuatro uniones, en orden. Con esa lista, y **sin contar nada**, tokenizá `territorial`. ¿Qué uniones no se usaron?
6. Sin hacerlas, decidí cuántas uniones más admite el texto hasta que ningún par se repita. Después comprobalo.

**Si te trabás** en una cuenta, escribí el texto en una tira y marcá con un arco cada aparición de un solo par. Pasá al siguiente par recién cuando termines con ese.

**Para retomar:** guardá la tabla y la lista de uniones. Las vas a comparar con el programa.

## 2. Tres huecos (45 min)

Este programa hace lo mismo que vos. Le faltan **tres** partes, marcadas con `____`. Lo demás está completo y bien.

```python
def partir(texto):
    partes = []
    for letra in texto:
        partes.append(letra)
    return partes

def contar_pares(partes):
    cuentas = {}
    i = 0
    while i + 1 < len(partes):
        actual = partes[i]
        siguiente = partes[i + 1]
        if actual not in cuentas:
            cuentas[actual] = {}
        if siguiente not in cuentas[actual]:
            cuentas[actual][siguiente] = 0
        cuentas[actual][siguiente] = ____   # hueco 1
        i = i + 1
    return cuentas

def elegir_par(partes, cuentas):
    elegido = []
    mayor = 1
    i = 0
    while i + 1 < len(partes):
        cuenta = cuentas[partes[i]][partes[i + 1]]
        if ____:   # hueco 2
            mayor = cuenta
            elegido = [partes[i], partes[i + 1]]
        i = i + 1
    return elegido

def unir(partes, par):
    nuevas = []
    i = 0
    while i < len(partes):
        if i + 1 < len(partes) and partes[i] == par[0] and partes[i + 1] == par[1]:
            nuevas.append(partes[i] + partes[i + 1])
            i = ____   # hueco 3
        else:
            nuevas.append(partes[i])
            i = i + 1
    return nuevas

def juntar(partes):
    texto = ""
    for parte in partes:
        texto = texto + parte
    return texto

def aprender(texto, cantidad):
    partes = partir(texto)
    uniones = []
    while len(uniones) < cantidad:
        par = elegir_par(partes, contar_pares(partes))
        if par == []:
            return uniones
        partes = unir(partes, par)
        uniones.append(par)
    return uniones

def tokenizar(texto, uniones):
    partes = partir(texto)
    for par in uniones:
        partes = unir(partes, par)
    return partes
```

Tres cosas para leerlo:

- Lo que sigue a `#` es un comentario: Python no lo lee.
- Un par se guarda como una lista de dos pedazos. `par[0]` es el de la izquierda y `par[1]`, el de la derecha.
- En `unir`, si `i + 1 < len(partes)` es falso, Python ya no mira el resto del `and`. Por eso no pide una posición que no existe.

**Completá un hueco por vez, en orden.** Después de cada uno, corré solo su comprobación. Cada `print` muestra primero lo que da tu función y después lo que tiene que dar.

**Hueco 1.** Tiene que sumar 1 a la cuenta de ese par.

```python
print(contar_pares(partir("aaab")), {'a': {'a': 2, 'b': 1}})
```

**Hueco 2.** Tiene que quedarse con la cuenta más alta y, si hay empate, con el par que aparece primero. `mayor` empieza en 1 para que nunca se elija un par que aparece una sola vez.

```python
for texto in ["banana bandana", "cacao cocoa", "mar"]:
    partes = partir(texto)
    print(texto, elegir_par(partes, contar_pares(partes)))

```

Tienen que salir `['a', 'n']`, `['c', 'a']` y `[]`.

**Hueco 3.** Tiene que avanzar hasta el primer pedazo que todavía no se usó.

```python
print(unir(["a", "a", "a", "b"], ["a", "a"]), ['aa', 'a', 'b'])
print(unir(["x", "a", "b"], ["a", "b"]), ['x', 'ab'])
```

**Si una comprobación no da,** no toques las otras funciones. Hacé la tabla de esa llamada, con una fila por vuelta y el valor de `i`, y buscá la primera fila que no coincide.

**Todo junto.**

1. Corré `print(aprender("error terror horror", 4))` y compará con tu lista. Si no coinciden, buscá la primera unión distinta y decidí quién se equivocó.
2. Predecí `aprender("error terror horror", 50)`. ¿Van a ser 50 uniones?
3. Corré `print(tokenizar("territorial", aprender("error terror horror", 4)))`.
4. **Escribí una función nueva**, `mostrar_repetidos(cuentas)`, que recorra la tabla y muestre solo los pares con 2 o más, uno por renglón, con su cuenta. Probala con `contar_pares(partir("error terror horror"))`. ¿Cuántos renglones esperás?

**Para retomar:** guardá el programa completo. **Este es un buen lugar para cortar.**

## 3. Ida y vuelta (20 min)

1. Escribí `vuelve(texto, uniones)`: tiene que devolver `True` si al tokenizar y juntar sale el mismo texto, y `False` si no.
2. Usá `uniones = aprender("error terror horror", 4)`. Predecí el resultado para estos cuatro textos y corré:
   - `"error terror horror"`
   - `"¿Qué? ¡Ñandú!  20 °C"`, con **dos** espacios antes del 20
   - `"Terror, error..."`
   - `""`, el texto vacío
3. Escribí por qué tiene que volver **cualquier** texto, no solo esos. Ayudate con esta frase: «al terminar cada vuelta de `unir`, si pego los pedazos de `nuevas` obtengo ____».
4. Ahora rompelo a propósito: en `unir`, cambiá el hueco 3 por `i + 1`. Predecí cuáles de los cuatro textos dejan de volver y corré. ¿Qué textos **no** servían para encontrar esta falla? ¿Por qué?
5. Dejá el programa como estaba y repetí las comprobaciones de la parte 2.

**Para retomar:** guardá la tabla de los cuatro textos, con el programa sano y con el roto.

## 4. La misma frase en dos idiomas (25 min)

Vas a aprender uniones con dos muestras que dicen lo mismo. Copialas con cuidado, sin mayúsculas:

```python
muestra_es = "la gata mira la luna y la luna mira la gata. el perro mira la puerta y la puerta no mira al perro."
muestra_en = "the cat looks at the moon and the moon looks at the cat. the dog looks at the door and the door does not look at the dog."
frases = ["el perro y la puerta", "the dog and the door"]
```

Las dos frases dicen lo mismo y tienen **20 caracteres** cada una.

1. Antes de correr, completá la tabla con lo que esperás: ¿más, menos o igual? Usá 20 uniones en cada caso.

| Uniones aprendidas con | `el perro y la puerta` | `the dog and the door` |
| --- | --- | --- |
| ninguna | 20 | 20 |
| `muestra_es` | ____ | ____ |
| `muestra_en` | ____ | ____ |

2. Corré esto y completá con los números. Después cambiá `muestra_es` por `muestra_en` y volvé a correr.

```python
uniones = aprender(muestra_es, 20)
for frase in frases:
    print(len(tokenizar(frase, uniones)), tokenizar(frase, uniones))

```

Si tus números no coinciden entre dos corridas, fijate con qué muestra quedó `uniones`. Para revisar que copiaste bien, `len(muestra_es)` tiene que dar 98 y `len(muestra_en)`, 121.

3. Con las uniones de `muestra_es`, tokenizá `"un barco sale temprano"`, que tiene 22 caracteres. Predecí antes. ¿Qué te dice el resultado sobre «las uniones en castellano sirven para el castellano»? Volvé a tu decisión sobre la receta y el partido: ¿la sostenés?
4. Aprendé 20 uniones con las dos muestras juntas: `muestra_es + " " + muestra_en`. ¿Las dos frases mejoran tanto como con su propia muestra? ¿Por qué?
5. Escribí tu conclusión en dos oraciones: qué causó la diferencia entre las dos frases y qué **no** muestran estos números.

**Para retomar:** guardá la tabla y tus dos oraciones. Usá una hoja limpia para el último encargo.

## 5. Un token menos (15 min)

Caso ficticio. Un negocio va a tokenizar lo que le mandan sus clientes: mensajes y también programas de Python. Para gastar menos, alguien propone reemplazar `partir` por esta función:

```python
def partir_b(texto):
    partes = []
    anterior = ""
    for letra in texto:
        if letra != " " or anterior != " ":
            partes.append(letra)
        anterior = letra
    return partes
```

El informe dice: «`té  verde`, con dos espacios, pasa de 9 pedazos a 8. No toqué `unir` ni `juntar`, así que el texto sigue volviendo. Lo comprobé con tres mensajes: `hola, vecina`, `¿hay pan?` y `son 3 cajas`. Los tres volvieron iguales. Queda aprobada para todo lo que nos manden».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

**Para retomar:** guardá el dictamen antes de abrir la solución. Escribí qué parte te parece más floja.

Los programas, los textos y los encargos son propios.
