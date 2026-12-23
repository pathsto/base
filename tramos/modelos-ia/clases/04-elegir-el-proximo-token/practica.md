# De la tabla a la frase

**Ayuda permitida: documentación.** Las tres lecturas, una calculadora con raíz cuadrada y la [página de `random`](https://docs.python.org/es/3.14/library/random.html). Las predicciones van sin ayuda. Los textos y los casos son ficticios.

**Reglas para toda la práctica.** Se usa la tabla de abajo. La frase se corta a las 8 palabras, contando la primera; `<fin>` no se cuenta. Cada elección gasta un número. Si hay empate en la más probable, va la primera de la fila. Las cuentas se redondean a 3 decimales, y una diferencia en el último vale.

| Actual | Siguiente y cuántas veces |
| --- | --- |
| `la` | `gata` 5, `ventana` 3, `lluvia` 2 |
| `gata` | `mira` 3, `duerme` 2 |
| `mira` | `la` 3, `<fin>` 1 |
| `ventana` | `<fin>` 3 |
| `lluvia` | `<fin>` 1, `moja` 1 |
| `duerme` | `<fin>` 1, `y` 1 |
| `y` | `mira` 1 |
| `moja` | `la` 1 |

**Al comparar**, pará en la primera diferencia y no borres tu predicción. Cerrá cada parte con algo que tus pruebas no demuestran.

**Podés hacerla en varias sesiones.** Buenos lugares para cortar: al terminar la parte 3 y al terminar la parte 4.

## 1. Siempre la más probable (15 min)

- Pasá las ocho filas a proporciones. Comprobá que cada una sume 1.
- Escribí la frase que sale con la regla de la más probable si empezás por `la`, por `lluvia` y por `y`.
- Para cada una, anotá si terminó con `<fin>` o la cortó el límite.
- Cambiá **una sola cuenta** de la tabla para que la frase que empieza por `la` termine sola. Escribí la frase nueva.

**Para retomar:** guardá las proporciones. Las usás en las partes 2 y 3.

## 2. Sorteá con una lista (25 min)

Empezá las dos por `la`, con las proporciones sin cambiar.

- **Lista A:** 0,12 · 0,65 · 0,55 · 0,30 · 0,20 · 0,50 · 0,05
- **Lista B:** 0,85 · 0,50 · 0,90 · 0,45 · 0,60 · 0,75 · 0,30

Para cada lista hacé una tabla con cuatro columnas: actual, número, sumas de la fila y qué sale.

- Marcá los pasos donde usaste la regla del borde.
- ¿Cuál terminó con `<fin>` y cuál cortó el límite?
- ¿Alguna de las dos frases está en el texto de la primera lectura? ¿Qué te dice eso?

**Para retomar:** dejá las dos tablas a mano. En la parte 3 volvés a sortear con las mismas listas.

## 3. Cambiá la temperatura (35 min)

1. Calculá la fila `gata` y la fila `mira` con temperatura 1/2 y con temperatura 2. Escribí los cuadrados o las raíces, la suma y el resultado de dividir. La fila `la` ya la tenés de la lectura: con 1/2 da 0,658, 0,237 y 0,105; con 2 da 0,415, 0,322 y 0,263.
2. ¿Qué filas no cambian con ninguna temperatura? Decí por qué sin hacer la cuenta.
3. Escribí las sumas acumuladas de `la`, `gata` y `mira` en cada temperatura.
4. **Predecí antes de sortear:** de las cuatro combinaciones (lista A o B, temperatura 1/2 o 2), ¿cuáles van a dar una frase distinta de la de la parte 2? Escribí por qué en un renglón.
5. Sorteá las cuatro y compará.

**Si una fila no suma 1**, fijate si dividiste por la suma nueva. Puede dar 0,999 o 1,001 por el redondeo.

**Para retomar:** guardá las seis frases: dos de la parte 2 y cuatro de esta. Son la referencia del programa.

## 4. Repetilo con un programa (35 min)

**Dónde se corre.** Si tenés Python 3 en tu máquina, copiá el programa en un archivo de texto, `elegir.py`, y corré `python3 elegir.py` en una terminal parada en esa carpeta. En Windows suele ser `py elegir.py`. No hace falta instalar nada más. **Si no tenés Python**, usá la consola de [python.org/shell](https://www.python.org/shell/): escribí una función por vez y apretá *Enter* en un renglón vacío para cerrarla. **Si no podés usar ninguna**, completá los huecos en papel y compará con la solución, que trae las salidas. Anotá que no lo corriste.

Faltan dos cosas, marcadas con `____`. Completalas antes de correr.

```python
import random
cuentas = {
    "la": {"gata": 5, "ventana": 3, "lluvia": 2},
    "gata": {"mira": 3, "duerme": 2},
    "mira": {"la": 3, "<fin>": 1},
    "ventana": {"<fin>": 3},
    "lluvia": {"<fin>": 1, "moja": 1},
    "duerme": {"<fin>": 1, "y": 1},
    "y": {"mira": 1},
    "moja": {"la": 1},
}
def proporciones(fila):
    total = 0
    for token in fila:
        total = total + fila[token]
    partes = {}
    for token in fila:
        partes[token] = fila[token] / total
    return partes
def cambiar(partes, temperatura):
    nuevas = {}
    for token in partes:
        nuevas[token] = partes[token] ** (1 / temperatura)
    return ____
def sortear(partes, numero):
    acumulado = 0
    for token in partes:
        acumulado = acumulado + partes[token]
        if ____:
            return token
    return token
def generar(tabla, primera, numeros, temperatura):
    frase = [primera]
    actual = primera
    for numero in numeros:
        partes = cambiar(proporciones(tabla[actual]), temperatura)
        actual = sortear(partes, numero)
        frase.append(actual)
        if actual == "<fin>":
            return frase
    return frase
def lista_al_azar(semilla, cantidad):
    azar = random.Random(semilla)
    numeros = []
    while cantidad > 0:
        numeros.append(azar.random())
        cantidad = cantidad - 1
    return numeros
lista_a = [0.12, 0.65, 0.55, 0.30, 0.20, 0.50, 0.05]
lista_b = [0.85, 0.50, 0.90, 0.45, 0.60, 0.75, 0.30]
print(generar(cuentas, "la", lista_a, 1))
print(generar(cuentas, "la", lista_b, 1))
```

El último `return token` de `sortear` está por el redondeo: si las proporciones suman apenas menos de 1 y el número queda justo arriba, devuelve la última opción. Por lo mismo, si probás otra tabla y el número cae justo en un borde, el programa puede dar la opción de al lado: para Python, `0.1 + 0.2` queda apenas arriba de 0.3. Con las listas de esta práctica no pasa.

El límite de 8 palabras es la primera más los 7 números de la lista.

1. **Contra tus cuentas.** Corré las listas A y B con temperaturas 1, 0.5 y 2. Tienen que dar tus seis frases. Si una no coincide, mirá el primer token distinto y rehacé esa fila a mano.
2. **Con semilla.** Agregá esto. Los números de la semilla 5, redondeados, son 0,623 · 0,742 · 0,795 · 0,942 · 0,740 · 0,922 · 0,029. Predecí la frase con temperatura 1 y con 0.5 antes de correrlo. Correlo dos veces.

   ```python
   print(generar(cuentas, "la", lista_al_azar(5, 7), 1))
   print(generar(cuentas, "la", lista_al_azar(5, 7), 0.5))
   ```

3. **Muchos sorteos.** Agregá esta función y contá 1000 sorteos de la fila `la` con las semillas 1 y 2, y temperaturas 1, 0.5 y 2. Antes, escribí cuántas veces esperás `gata` en cada temperatura.

   ```python
   def contar(fila, temperatura, semilla):
       azar = random.Random(semilla)
       partes = cambiar(proporciones(fila), temperatura)
       veces = {}
       for token in partes:
           veces[token] = 0
       tiradas = 0
       while tiradas < 1000:
           token = sortear(partes, azar.random())
           veces[token] = veces[token] + 1
           tiradas = tiradas + 1
       return veces
   print(contar(cuentas["la"], 1, 1))
   ```

4. ¿Alguna de las dos semillas es mejor? Contestá con tus números.

**Si Python marca un error**, revisá en esa línea y en la de arriba los dos puntos, los paréntesis y los espacios. Un `KeyError` quiere decir que ese token no tiene fila en la tabla.

**Para retomar:** guardá el programa. En la parte 5 cambia la tabla, no las funciones.

## 5. El aviso de la biblioteca (20 min)

Una biblioteca de barrio tiene un programa que completa frases con una tabla de pares sacada de sus avisos viejos y nuevos. **Hoy el préstamo dura quince días.**

```python
avisos = {
    "préstamo": {"dura": 9},
    "dura": {"siete": 6, "quince": 3},
    "siete": {"días": 6},
    "quince": {"días": 3},
    "días": {"<fin>": 9},
}
```

El informe dice: «Bajamos la temperatura a 1/2 para que no invente. Lo corrimos 20 veces con la semilla 8 y las 20 respondió *préstamo dura quince días*. Acierta siempre. Queda aprobado para el mostrador».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

**Para retomar:** guardá el dictamen antes de abrir la solución y anotá qué esperás que confirme o contradiga.

Los textos, las tablas, los programas y los casos son propios.
