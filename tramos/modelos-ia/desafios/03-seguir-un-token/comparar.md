Trae la solución, en el orden de los pasos. Si usás un asistente, también sirve para revisar lo que te conteste.

Leé una parte, compará y corregí antes de pasar a la siguiente: si el texto que entra no es este, todo lo demás cambia.

## 1. Qué entra

- El límite es 7 − 3 = **4**. El pedido completo tiene 2 + 1 + 2 + 1 = 6 tokens y no entra.
- Sale el mensaje más viejo, `granizo helada`, entero. Quedan 4 tokens, que entran justo.
- El modelo recibe `viento` (lugar 1), `seco` (2), `granizo` (3) y `ahora` (4).
- Pares: 4 × 5 / 2 = **10**. Con los seis tokens serían 6 × 7 / 2 = **21**.

Si comparaste 6 con 7, te faltó la reserva.

**Objetivo 1 en «logrado»** si coinciden los cuatro puntos.

## 2. La respuesta

| Lugar | Token | Entrada | Key | Value | Comparación | Potencia | Peso |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `viento` | (0, 2) | (2, 0) | (0, 0) | 2 | 4 | 0,5 |
| 2 | `seco` | (−2, 2) | (0, 0) | (−4, 0) | 0 | 1 | 0,125 |
| 3 | `granizo` | (1, −1) | (0, 0) | (2, 0) | 0 | 1 | 0,125 |
| 4 | `ahora` | (0, 1) | (1, 0) | (0, 0) | 1 | 2 | 0,25 |

- La query de `ahora` es (1, 0). Las potencias suman 8.
- El promedio es 0,125 × (−4, 0) + 0,125 × (2, 0) = (−0,25, 0). Más la entrada de `ahora`, la suma es **(−0,25, 1)**.
- Unidad A: −0,25 + 1 − 2 = −1,25, así que da **0**. Unidad B: 0,25 + 2 − 1 = **1,25**.
- Puntajes: `tapar` 0, `regar` 1,25 y `<fin>` 0.
- Probabilidades: 0,228, **0,543** y 0,228. Contesta **`regar`**.

**Objetivo 2 en «logrado»** si coincide cada paso. Las probabilidades pueden quedar escritas como potencias si se ve cuál es la más alta.

## 3. Los dos cambios

Estos son todos los cambios posibles de una palabra. «Suma» es el primer número de la suma; el segundo es siempre 1.

| Texto | Comparaciones | Pesos | Suma | A y B | Respuesta |
| --- | --- | --- | --- | --- | --- |
| `seco` seco granizo ahora | 0, 0, 0, 1 | 0,2 · 0,2 · 0,2 · 0,4 | −1,2 | 0 y 2,2 | `regar` 0,697 |
| `granizo` seco granizo ahora | 3, 0, 0, 1 | 0,667 · 0,083 · 0,083 · 0,167 | 1,167 | 0,167 y 0 | **`tapar`** 0,359 |
| `helada` seco granizo ahora | 4, 0, 0, 1 | 0,8 · 0,05 · 0,05 · 0,1 | 3,1 | 2,1 y 0 | **`tapar`** 0,682 |
| viento `viento` granizo ahora | 2, 2, 0, 1 | 0,364 · 0,364 · 0,091 · 0,182 | 0,182 | 0 y 0,818 | `regar` 0,469 |
| viento `granizo` granizo ahora | 2, 3, 0, 1 | 0,267 · 0,533 · 0,067 · 0,133 | 1,2 | 0,2 y 0 | **`tapar`** 0,365 |
| viento `helada` granizo ahora | 2, 4, 0, 1 | 0,174 · 0,696 · 0,043 · 0,087 | 2,870 | 1,870 y 0 | **`tapar`** 0,646 |
| viento seco `viento` ahora | 2, 0, −1, 1 | 0,533 · 0,133 · 0,067 · 0,267 | −0,533 | 0 y 1,533 | `regar` 0,591 |
| viento seco `seco` ahora | 2, 0, −3, 1 | 0,561 · 0,140 · 0,018 · 0,281 | −0,632 | 0 y 1,632 | `regar` 0,608 |
| viento seco `helada` ahora | 2, 0, 1, 1 | 0,444 · 0,111 · 0,222 · 0,222 | 0,444 | 0 y 0,556 | `regar` 0,424 |

- **Para el cambio X** sirven los cinco que siguen en `regar`. **Para el Y**, los cuatro que pasan a `tapar`.
- **El lugar cuenta.** `helada` en los lugares 1 o 2 da vuelta la respuesta y en el 3 no. Ahí la posición le resta 1 a la comparación en lugar de sumarle 2, y pesa 0,222 en vez de cerca de 0,7 u 0,8.

**Objetivo 3 en «logrado»** si tus dos cambios están en la tabla, en la fila que corresponde, y tus números coinciden.

## 4. La explicación

No es así en este caso. Una respuesta que alcanza:

> `viento` es la que más pesa, 0,5, pero su value es (0, 0): aporta 0,5 × 0 = 0. `seco` pesa 0,125 y aporta 0,125 × (−4) = −0,5. `granizo` pesa lo mismo y aporta 0,25. La suma queda en −0,25 por `seco`. Eso aleja a la unidad A de su umbral y agranda lo que da la B, que es la de `regar`.

- **Dónde entra lo que pesa `viento`.** No aporta, pero se lleva la mitad del reparto y achica lo que aportan las otras. Con `seco` en su lugar, `regar` sube de 0,543 a 0,697.
- **Lo que no se puede decir.** Que un peso alto nunca importe. En `helada seco granizo ahora`, la que más pesa sí decide. Vale para cada texto, y se comprueba con la cuenta.

**Objetivo 4 en «logrado»** si dijiste que no y diste el peso y el aporte de cada palabra. Si falta `ahora`, vale igual. «El peso no es todo», sin números, no alcanza.

## 5. Un programa para comprobar, si querés

Es optativo. Corre con Python 3 en tu máquina, sin instalar bibliotecas: guardalo como `invernadero.py` y usá `python3 invernadero.py`. Cambiá el texto de la última línea. Sirve para textos de hasta 4 tokens que terminen en `ahora`.

```python
vectores = {"seco": [-2, 0], "helada": [2, 0], "granizo": [1, 0], "viento": [0, 0], "ahora": [0, 1]}
posiciones = [[0, 2], [0, 2], [0, -1], [0, 0]]
query = [[0, 1], [1, 0]]
key = [[1, 0], [1, 0]]
value = [[2, 0], [0, 0]]
unidades = [[1, 1], [-1, 2]]
umbrales = [2, 1]
salida = {"tapar": [1, 0], "regar": [0, 1], "<fin>": [0, 0]}

def pasar(v, tabla):
    return [v[0] * tabla[0][0] + v[1] * tabla[1][0], v[0] * tabla[0][1] + v[1] * tabla[1][1]]

def comparar(a, b):
    return a[0] * b[0] + a[1] * b[1]

def repartir(puntajes):
    total = 0
    for p in puntajes:
        total = total + 2 ** p
    partes = []
    for p in puntajes:
        partes.append(2 ** p / total)
    return partes

def cortos(numeros):
    lista = []
    for n in numeros:
        lista.append(round(n, 3))
    return lista

def seguir(texto):
    entradas = []
    for token in texto.split():
        v = vectores[token]
        lugar = posiciones[len(entradas)]
        entradas.append([v[0] + lugar[0], v[1] + lugar[1]])
    pregunta = pasar(entradas[-1], query)
    comparaciones = []
    for e in entradas:
        comparaciones.append(comparar(pregunta, pasar(e, key)))
    pesos = repartir(comparaciones)
    suma = entradas[-1]
    for i in range(len(entradas)):
        aporte = pasar(entradas[i], value)
        suma = [suma[0] + pesos[i] * aporte[0], suma[1] + pesos[i] * aporte[1]]
    dan = []
    for i in range(2):
        dan.append(max(0, comparar(suma, unidades[i]) - umbrales[i]))
    puntajes = []
    for respuesta in salida:
        puntajes.append(comparar(dan, salida[respuesta]))
    print(texto)
    print("  comparaciones", comparaciones, "pesos", cortos(pesos), "suma", cortos(suma))
    print("  unidades", cortos(dan), "tapar, regar y <fin>:", cortos(repartir(puntajes)))

seguir("viento seco granizo ahora")
```

## 6. Cómo seguir

- **Todos los objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y hacelo de nuevo otro día, sin mirar.
- **Si usás un asistente y te dice otra cosa,** buscá acá el mismo dato y rehacé esa cuenta. Si te da lo mismo que acá, se equivocó el asistente.

> **Fuente:** el modelo, las tablas y el programa son propios.
