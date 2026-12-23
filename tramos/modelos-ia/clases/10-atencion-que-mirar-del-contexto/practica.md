# De tres vectores a tres resultados

**Ayuda permitida: documentación.** Las tres lecturas, una calculadora y [el tutorial de Python](https://docs.python.org/es/3.14/tutorial/introduction.html#lists). Las predicciones van sin ayuda. Las frases, los vectores y los casos son ficticios.

**Qué necesitás.** Python 3 en tu máquina, sin instalar bibliotecas. Corré el programa desde la terminal, parado en su carpeta: `python3 atencion.py`, o `py atencion.py` en Windows. **Si no podés usar Python,** hacé igual las partes 1, 2 y 5, que salen con papel y calculadora. En las partes 3 y 4, escribí las líneas que faltan y las predicciones, y compará con las salidas de la solución. Anotá que no lo corriste.

**Redondeá a 3 decimales** al final de cada cuenta. Una diferencia de 1 en el último vale.

**Antes de cada comprobación,** escribí qué esperás y qué te haría cambiar de idea. No borres la predicción. Cerrá cada parte con algo que tu prueba no demuestra.

**Podés hacer la clase en dos sesiones.** Cortá al terminar la parte 2.

## 1. Tres resultados a mano (30 min)

| Lugar | Token | Vector |
| --- | --- | --- |
| 1 | `ana` | (1, 2) |
| 2 | `abre` | (2, 0) |
| 3 | `cartas` | (0, 1) |

1. Para cada token, escribí con cuáles se compara. ¿Cuántas comparaciones son en total?
2. Calculá los tres resultados. Para cada uno mostrá los puntajes, las potencias de 2, el total, los pesos y el promedio.
3. En la fila de `cartas`, ¿qué token pesa más? Explicalo con los puntajes.

**Si un resultado no te cierra,** revisá en este orden: con quiénes se compara, los puntajes, que los pesos sumen 1 y, al final, el promedio. Los dos números del resultado se calculan por separado, con los mismos pesos.

**Para retomar:** guardá la tabla de los tres resultados. Es tu referencia para el programa.

## 2. Cambiar el último (15 min)

`cartas` se reemplaza por `puertas`, con el vector (1, 0).

1. Sin hacer cuentas, anotá qué resultados se mueven y cuáles no.
2. Calculá solo lo que haga falta.
3. Alguien propone rehacer las tres filas «por las dudas, porque quizá con otro vector sí cambien». ¿Qué le contestás?

**Para retomar:** guardá la predicción y la cuenta. **Este es un buen lugar para cortar.**

## 3. El programa (30 min)

Estas partes de Python pueden ser nuevas. Leé el ejemplo antes de completar:

```python
vector = [5, 8]
print(vector[0], vector[1])
for i in range(3):
    print(i, 2 ** i)
partes = []
partes.append(7)
print(partes, len(vector))
```

- `vector[0]` es el primer elemento de la lista y `vector[1]`, el segundo. Python cuenta los lugares desde 0. Sale `5 8`.
- `range(3)` hace que el `for` pase por 0, 1 y 2. El 3 no entra.
- `2 ** i` es 2 elevado a `i`. Salen `0 1`, `1 2` y `2 4`. Con un exponente negativo también anda: `2 ** -1` es 0.5.
- `partes.append(7)` agrega un elemento al final, y `len` dice cuántos hay. Sale `[7] 2`.

Guardá este programa como `atencion.py`. `actual` es el lugar del token que se está calculando, contado desde 0. Faltan tres partes, marcadas con `____`.

```python
frase = ["ana", "abre", "cartas"]
vectores = [[1, 2], [2, 0], [0, 1]]

def puntaje(a, b):
    return ____

def hasta(actual, cantidad):
    # cuántos tokens mira, contando desde el primero
    return ____

def pesos(vectores, actual):
    potencias = []
    total = 0
    for i in range(hasta(actual, len(vectores))):
        potencia = 2 ** puntaje(vectores[actual], vectores[i])
        potencias.append(potencia)
        total = total + potencia
    reparto = []
    for potencia in potencias:
        reparto.append(potencia / total)
    return reparto

def atender(vectores, actual):
    reparto = pesos(vectores, actual)
    suma = [0, 0]
    for i in range(len(reparto)):
        suma[0] = suma[0] + ____
        suma[1] = suma[1] + reparto[i] * vectores[i][1]
    return suma

def redondear(lista):
    corta = []
    for numero in lista:
        corta.append(round(numero, 3))
    return corta

def mostrar(frase, vectores):
    print(frase)
    for actual in range(len(vectores)):
        reparto = redondear(pesos(vectores, actual))
        resultado = redondear(atender(vectores, actual))
        print(actual + 1, "pesos", reparto, "resultado", resultado)

mostrar(frase, vectores)
```

1. Escribí qué tiene que salir, con tu tabla de la parte 1 a la vista. Después corré.
2. Compará las tres filas, número por número.

**Si sale `NameError: name '____' is not defined`,** queda una parte sin completar. **Si la fila 1 sale vacía,** o si la fila 2 tiene un solo peso, revisá `hasta`: `actual` empieza en 0 y cada token también se mira a sí mismo. **Si la fila 1 tiene tres pesos,** está mirando hacia adelante. **Si los pesos coinciden y el resultado no,** revisá el promedio. **Si a los diez minutos no te sale,** abrí las tres líneas completas en la solución, marcá cuál te faltaba y seguí.

**Para retomar:** guardá `atencion.py` y la primera salida.

## 4. Predecir antes de correr (30 min)

Para cada punto, anotá primero **qué resultados se mueven y cuáles no**. Después agregá al final la línea que se pide, corré y compará. En cada llamada, el segundo dato son los vectores.

1. **Otro final.** `mostrar(["ana", "abre", "puertas"], [[1, 2], [2, 0], [1, 0]])`. Compará también con tu cuenta de la parte 2.
2. **Otro comienzo.** `mostrar(["luis", "abre", "cartas"], [[2, 1], [2, 0], [0, 1]])`. Comparalo con la primera salida.
3. **Otra frase, y su comienzo cambiado.** Corré las dos y compará una con la otra:
   - `mostrar(["no", "hay", "pan"], [[0, 0], [1, 0], [0, 1]])`
   - `mostrar(["ya", "hay", "pan"], [[-2, 0], [1, 0], [0, 1]])`

   Mirá los pesos y los resultados por separado, fila por fila. ¿Qué le contestarías ahora a la persona de la tercera lectura?
4. **Sin la regla.** Cambiá `hasta` para que devuelva `cantidad`: cada token mira la frase entera. Corré de nuevo la frase original y la del punto 1. ¿Qué resultados cambian entre una y otra? ¿Qué problema traería al entrenar? Al terminar, dejá `hasta` como estaba y comprobá que vuelve la primera salida.

**Si una predicción falla,** no la corrijas: escribí al lado qué token entró en esa cuenta y por cuál de los dos caminos, el peso o el promedio.

**Para retomar:** guardá las cuatro predicciones con sus salidas.

## 5. El mensaje urgente (15 min)

Un consorcio usa un programa de juguete para marcar mensajes. Calcula la atención de tres tokens, toma el resultado del último y aplica una regla: si el primer número es mayor que 0.3, el mensaje es **urgente**.

El mensaje `buenas gotera ayuda` salió urgente:

| Token | Vector | Peso en la fila de `ayuda` |
| --- | --- | --- |
| `buenas` | (0, 3) | 0.727 |
| `gotera` | (4, 0) | 0.091 |
| `ayuda` | (0, 1) | 0.182 |

El informe dice: «Salió urgente por `buenas`, que se lleva casi tres cuartos de la atención. `gotera` pesa menos de un décimo: no cambia nada. Proponemos sacarla de la lista de palabras del programa. Los pesos suman 1, así que la explicación está comprobada».

¿Qué firmarías? Entregá tu dictamen con sus cuentas, la prueba que lo apoya y lo que todavía no se puede asegurar.

**Para retomar:** guardá el dictamen antes de abrir la solución.

Las frases, el programa y los casos son propios.
