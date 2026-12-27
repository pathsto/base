Trae la solución, en el orden de los pasos. Si usás un asistente, también sirve para revisar lo que te conteste.

Leé una parte, compará y corregí antes de pasar a la siguiente: un error en los tokens cambia todo lo demás.

## 1. Los tokens

| Unión | Par | Cuentas | Empate |
| --- | --- | --- | --- |
| 1 | `k`+`a` | 5 | con `m`+`i`, que también tiene 5. `ka` aparece primero, en `kamika` |
| 2 | `m`+`i` | 5 | no |
| 3 | `mi`+`ka` | 4 | no |

| Nombre | Tokens |
| --- | --- |
| `kamika` | `ka mika` |
| `lulu` | `l u l u` |
| `tul` | `t u l` |
| `mikami` | `mika mi` |
| `mika` | `mika` |
| `tumika` | `t u mika` |
| `luk` | `l u k` |

Son 18 tokens. `lukamikat` queda `l u ka mika t`: el `k` se une con la `a` que lo sigue, aunque en `luk` estuviera suelto.

**Objetivo 1 en «logrado»** si coincide todo.

## 2. La tabla

| Actual | Siguientes, con sus cuentas | Total | Proporciones |
| --- | --- | --- | --- |
| `ka` | `mika` 1 | 1 | 1 |
| `mika` | `<fin>` 3, `mi` 1 | 4 | 3/4 y 1/4 |
| `l` | `u` 3, `<fin>` 1 | 4 | 3/4 y 1/4 |
| `u` | `l` 2, `<fin>` 1, `mika` 1, `k` 1 | 5 | 2/5, 1/5, 1/5 y 1/5 |
| `t` | `u` 2 | 2 | 1 |
| `mi` | `<fin>` 1 | 1 | 1 |
| `k` | `<fin>` 1 | 1 | 1 |

Las cuentas suman 18, una por token. `<fin>` no tiene fila con cuentas. Tampoco `m`, `i` ni `a`: quedaron todas adentro de otro token.

**Objetivo 2 en «logrado»** si coinciden las siete filas, con sus cuentas y proporciones. El orden de las filas no importa. El de las opciones adentro de una fila, sí: decide los empates y el sorteo.

## 3. Las predicciones

**Desde `t`, la más probable:** `t` → `u` → `l` → `u` → `l` → `u`. Escribe `tululu` y lo corta el límite de 6 tokens. No termina nunca solo: de `u` va a `l` y de `l` vuelve a `u`.

**Desde `t`, con 0,95 · 0,65 · 0,75 · 0,10**

| Temperatura | Paso | Sumas | Sale |
| --- | --- | --- | --- |
| 1 | `t`, 0,95 | 1 | `u` |
| 1 | `u`, 0,65 | 0,4 · 0,6 · 0,8 · 1 | `mika` |
| 1 | `mika`, 0,75 | 0,75 · 1 | `mi`, por el borde |
| 1 | `mi`, 0,10 | 1 | `<fin>` |
| 1/2 | `t`, 0,95 | 1 | `u` |
| 1/2 | `u`, 0,65 | 0,571 · 0,714 · 0,857 · 1 | `<fin>` |

Con temperatura 1 escribe `tumikami`, que no está en la lista. Con 1/2, `tu`.

**Desde `l`, con 0,74 · 0,39 · 0,75 · 0,90 · 0,50**

| Temperatura | Paso | Sumas | Sale |
| --- | --- | --- | --- |
| 1 | `l`, 0,74 | 0,75 · 1 | `u` |
| 1 | `u`, 0,39 | 0,4 · 0,6 · 0,8 · 1 | `l` |
| 1 | `l`, 0,75 | 0,75 · 1 | `<fin>`, por el borde |
| 1/2 | `l`, 0,74 | 0,9 · 1 | `u` |
| 1/2 | `u`, 0,39 | 0,571 · 0,714 · 0,857 · 1 | `l` |
| 1/2 | `l`, 0,75 | 0,9 · 1 | `u` |
| 1/2 | `u`, 0,90 | 0,571 · 0,714 · 0,857 · 1 | `k` |
| 1/2 | `k`, 0,50 | 1 | `<fin>` |

Con temperatura 1 escribe `lul`. Con 1/2, `luluk`.

**De dónde salen las de temperatura 1/2.** En `u`, los cuadrados son 4/25, 1/25, 1/25 y 1/25. Suman 7/25 y quedan 4/7, 1/7, 1/7 y 1/7. En `l`, 9/16 y 1/16 quedan 9/10 y 1/10.

**Objetivo 3 en «logrado»** si coinciden los cinco nombres y también cada paso, con sus sumas cuando hay sorteo. Vale una diferencia de 1 en el último decimal.

## 4. Tu nombre

Hay muchos que sirven. Comprobá el tuyo así:

1. Contá las letras: hasta 12.
2. Partilo con las tres uniones, en orden.
3. Sumá sus pares a la tabla, con su `<fin>`.
4. En la fila `u`, `mika` tiene que tener **más** cuentas que `l` y que cualquier otra. Con la misma cantidad no alcanza: `l` está primera en la fila y gana el empate.
5. En la fila `mika`, `<fin>` tiene que seguir siendo la más alta. En la fila `t`, `u` también.

Dos que sirven:

| Nombre | Tokens | Fila `u` nueva | Fila `mika` nueva |
| --- | --- | --- | --- |
| `tumikatumika` | `t u mika t u mika` | `l` 2, `<fin>` 1, `mika` 3, `k` 1 | `<fin>` 4, `mi` 1, `t` 1 |
| `umikaumika` | `u mika u mika` | `l` 2, `<fin>` 1, `mika` 3, `k` 1 | `<fin>` 4, `mi` 1, `u` 1 |

Uno que no sirve: `tumika`, repetido. `mika` llega a 2, empata con `l` y el modelo sigue escribiendo `tululu`. Hace falta que `mika` siga a `u` dos veces en el nombre nuevo.

**Objetivo 4 en «logrado»** si tu nombre pasa los cinco puntos y escribiste las filas que cambian.

## 5. Un programa para comprobar, si querés

Es optativo. Hace los cuatro pasos con las funciones de las clases 2, 3 y 4, un poco más cortas. Corre con Python 3 en tu máquina, sin instalar bibliotecas: guardalo como `robots.py` y usá `python3 robots.py`. Cambiá `nuevo` para probar tu nombre.

```python
NOMBRES = ["kamika", "lulu", "tul", "mikami", "mika", "tumika", "luk"]
nuevo = "tumikatumika"

def unir(partes, par):
    nuevas = []
    i = 0
    while i < len(partes):
        if i + 1 < len(partes) and [partes[i], partes[i + 1]] == par:
            nuevas.append(partes[i] + partes[i + 1])
            i = i + 2
        else:
            nuevas.append(partes[i])
            i = i + 1
    return nuevas

def tokenizar(nombre, uniones):
    partes = list(nombre)
    for par in uniones:
        partes = unir(partes, par)
    return partes

def aprender(nombres, cantidad):
    uniones = []
    while len(uniones) < cantidad:
        cuentas = {}
        for nombre in nombres:
            partes = tokenizar(nombre, uniones)
            for i in range(len(partes) - 1):
                par = (partes[i], partes[i + 1])
                cuentas[par] = cuentas.get(par, 0) + 1
        mejor = max(cuentas, key=cuentas.get)
        uniones.append(list(mejor))
    return uniones

def contar(nombres, uniones):
    tabla = {}
    for nombre in nombres:
        tokens = tokenizar(nombre, uniones) + ["<fin>"]
        for i in range(len(tokens) - 1):
            fila = tabla.setdefault(tokens[i], {})
            fila[tokens[i + 1]] = fila.get(tokens[i + 1], 0) + 1
    return tabla

def mas_probable(tabla, primero):
    escrito = [primero]
    while len(escrito) < 6:
        fila = tabla[escrito[-1]]
        siguiente = max(fila, key=fila.get)
        if siguiente == "<fin>":
            return escrito + ["<fin>"]
        escrito.append(siguiente)
    return escrito

uniones = aprender(NOMBRES, 3)
print(uniones, tokenizar("lukamikat", uniones))
tabla = contar(NOMBRES, uniones)
for token in tabla:
    print(token, tabla[token])
print(mas_probable(tabla, "t"))
print(tokenizar(nuevo, uniones), mas_probable(contar(NOMBRES + [nuevo], uniones), "t"))
```

`list("tul")` da `['t', 'u', 'l']`. `max(fila, key=fila.get)` da la clave con el número más alto y, si hay empate, la primera.

## 6. Cómo seguir

- **Todos los objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y hacelo de nuevo otro día, sin mirar.
- **Si usás un asistente y te dice otra cosa,** buscá acá el mismo dato y rehacé esa cuenta. Si te da lo mismo que acá, se equivocó el asistente.

> **Fuente:** los nombres, las tablas y el programa son propios.
