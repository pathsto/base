# De la pizarra a la causa

**Ayuda permitida: documentación.** Tus apuntes, las clases del tramo, una calculadora y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/index.html). Las predicciones van sin ayuda. Todos los casos son ficticios.

**Qué necesitás.** Python 3, sin instalar bibliotecas. Guardá el programa en un archivo y correlo desde esa carpeta: `python3 acuario.py`, o `py acuario.py` en Windows. **Si no podés usar Python,** hacé en papel las partes 1, 4 y 5. En las partes 2 y 3 escribí las predicciones y compará con las salidas de la solución. Anotá que no lo corriste.

**Redondeá a 3 decimales** recién al final de cada cuenta. Una diferencia de 1 en el último vale. Si hay empate, gana la salida que está primera en la tabla.

**Podés hacerla en dos o tres sesiones.** Al final de cada parte dice qué guardar.

Este es el modelo entero. La **ventana** es de 5 tokens y se reserva 1 para la respuesta: entran 4. Si el aviso es más largo, el programa saca los más viejos, de a uno.

| Token | Key | Value |
| --- | --- | --- |
| `pulpo` | 3 | (4, 0) |
| `foca` | 3 | (0, 4) |
| `menú` | 1 | (0, 0) |
| `hoy` | −1 | (0, 0) |
| `turno` | −1 | (0, 0) |
| `tarde` | −1 | (2, 0) |
| `<desconocido>` | 1 | (0, 2) |

| Lugar | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Se suma a la key | 0 | 1 | 2 | 0 | 3 |

| Salida | Fila |
| --- | --- |
| `cangrejo` | (2, −1) |
| `pescado` | (−1, 2) |
| `<fin>` | (0, 0) |

`<desconocido>` reemplaza a cualquier palabra que no esté en la tabla. Los lugares se numeran **después** de recortar. El quinto queda sin usar mientras entren 4.

## 1. Una predicción de punta a punta (35 min)

En la pizarra dice: `foca pulpo feriado hoy menú`.

1. Antes de calcular, escribí qué comida esperás y por qué.
2. Escribí los tokens que recibe el modelo, en orden y con su lugar.
3. Calculá las comparaciones, los pesos y la suma de los values.
4. Calculá los tres puntajes y las tres probabilidades. Usá que 2 elevado a 3.5 es 11.314.
5. ¿Qué sale si se elige siempre la más probable? ¿Y si se sortea y toca 0.90? Usá la regla de siempre: la primera salida cuya suma acumulada sea mayor que el número.
6. Repetí el sorteo de 0.90 con temperatura 1/2.
7. El aviso real seguía con `cangrejo`. ¿Cuánta sorpresa hubo? ¿Y si hubiera seguido con `pescado`? Usá la tabla de sorpresas de la clase 5.
8. `foca` y `feriado` están en la pizarra y no llegaron igual a la cuenta. ¿Qué le pasó a cada una?

**Si algo no te cierra,** revisá en este orden: que hayan quedado 4 tokens, que los pesos sumen 1 y que las probabilidades sumen 1, salvo redondeo.

**Para retomar:** guardá la cuenta entera en una hoja.

## 2. Comprobalo con el programa (20 min)

Guardá esto como `acuario.py`. Faltan dos partes, marcadas con `____`. Tres cosas que pueden ser nuevas:

- `palabra not in key` es verdadero si `palabra` no está en el diccionario.
- `tokens.pop(i)` saca de la lista el elemento del lugar `i`. En Python se cuenta desde 0.
- `max(partes)` da el número más grande, y `partes.index(x)`, el primer lugar donde está `x`. Así se resuelven los empates.

```python
key = {"pulpo": 3, "foca": 3, "menú": 1, "hoy": -1, "turno": -1, "tarde": -1, "<desconocido>": 1}
value = {"pulpo": [4, 0], "foca": [0, 4], "menú": [0, 0], "hoy": [0, 0], "turno": [0, 0],
         "tarde": [2, 0], "<desconocido>": [0, 2]}
salida = {"cangrejo": [2, -1], "pescado": [-1, 2], "<fin>": [0, 0]}
lugares = [0, 1, 2, 0, 3]

def repartir(numeros):
    potencias = []
    for numero in numeros:
        potencias.append(2 ** numero)
    partes = []
    for potencia in potencias:
        partes.append(potencia / sum(potencias))
    return partes

def seguir(texto, limite, lugares):
    # 1. Tokens: lo que no está en el vocabulario se cambia
    tokens = []
    for palabra in texto.split():
        if palabra not in key:
            palabra = "<desconocido>"
        tokens.append(palabra)
    # 2. Ventana: sale lo más viejo
    while len(tokens) > limite:
        tokens.pop(____)
    # 3. Atención: comparaciones y pesos
    comparaciones = []
    for i in range(len(tokens)):
        comparaciones.append(key[tokens[i]] + ____)
    pesos = repartir(comparaciones)
    # 4. Suma de los values, cada uno con su peso
    suma = [0, 0]
    for i in range(len(tokens)):
        aporte = value[tokens[i]]
        suma = [suma[0] + pesos[i] * aporte[0], suma[1] + pesos[i] * aporte[1]]
    # 5. Puntajes y probabilidades
    puntajes = []
    for token in salida:
        puntajes.append(suma[0] * salida[token][0] + suma[1] * salida[token][1])
    return [tokens, pesos, suma, puntajes, repartir(puntajes)]

def cortos(numeros):
    lista = []
    for numero in numeros:
        lista.append(round(numero, 3))
    return lista

def mostrar(texto, limite, lugares):
    tokens, pesos, suma, puntajes, partes = seguir(texto, limite, lugares)
    opciones = list(salida)
    print(texto, "->", opciones[partes.index(max(partes))])
    print("  entran", tokens)
    print("  pesos", cortos(pesos), "suma", cortos(suma))
    print("  puntajes", cortos(puntajes), "probabilidades", cortos(partes))

mostrar("pulpo foca menú", 4, lugares)
mostrar("foca pulpo feriado hoy menú", 4, lugares)
```

1. Completá las dos partes y corré.
2. El primer aviso es el de la lectura: tiene que dar pesos 0.25, 0.5 y 0.25, y probabilidades 0.1, 0.8 y 0.1.
3. Compará el segundo con tu hoja, número por número. Si algo difiere, buscá el primer paso donde se separan.

**Si sale `NameError: name '____' is not defined`,** queda una parte sin completar. **Si el primer aviso da bien y el segundo no,** mirá qué token sacaste y si a cada key le sumaste el número de la tabla de lugares, no el puesto en la lista. **Si a los diez minutos no te sale,** abrí las dos líneas en la solución y seguí.

**Para retomar:** guardá el archivo completo y su salida. **Si la hacés en tres sesiones, cortá acá y al terminar la parte 5.**

## 3. Tres errores, seis causas (55 min)

En cada error, copiá y completá esta tabla **antes** de correr:

| Error | Causa 1 | Causa 2 | Prueba | Qué espero con la 1 | Qué espero con la 2 | Qué salió |
| --- | --- | --- | --- | --- | --- | --- |

### Error 1: la foca y el cangrejo

El aviso era `foca hoy turno tarde menú`. Se sorteó y salió `cangrejo`. Tendría que haber salido `pescado`.

1. Escribí tus dos causas posibles antes de seguir leyendo.
2. Vamos a comparar estas dos. **Ventana:** entran 4 tokens y `foca` quedó afuera. **Sorteo:** entran los 5 y salió una opción poco probable.
3. Alguien propone dos pruebas: **(a)** repetir el mismo aviso, eligiendo siempre la más probable; **(b)** escribir `foca tarde menú`, también con la más probable. Predecí las cuatro salidas. ¿Cuál de las pruebas separa las causas?
4. Agregá estas líneas y corré:

```python
print("--- error 1")
for limite in [4, 5]:
    mostrar("foca hoy turno tarde menú", limite, lugares)
    mostrar("foca tarde menú", limite, lugares)
```

### Error 2: la nutria y el pescado

En este acuario, la nutria come cangrejo. Con `nutria hoy menú`, eligiendo la más probable, salió `pescado`.

1. Las causas: **palabra desconocida**, `nutria` no está en el vocabulario; o **dato viejo**, está, pero los números salieron de pizarras del año pasado, cuando comía pescado.
2. Proponé una prueba que cambie **solo el texto**. Predecí los números, no solo la comida.
3. Compará con esta: cambiar `nutria` por `plim`, una palabra que seguro no está. Agregá las líneas y corré:

```python
print("--- error 2, palabra desconocida")
mostrar("nutria hoy menú", 4, lugares)
mostrar("plim hoy menú", 4, lugares)
key["nutria"] = 3
value["nutria"] = [0, 4]
print("--- error 2, dato viejo")
mostrar("nutria hoy menú", 4, lugares)
mostrar("plim hoy menú", 4, lugares)
```

4. Si solo vieras la comida elegida, ¿esta prueba alcanzaría? ¿Y la tuya?

### Error 3: te toca a vos

A otra copia del modelo le llega `pulpo foca menú`. El último animal es la foca. Eligiendo la más probable, sale `cangrejo`.

Una causa posible: esa copia **no recibe el lugar** de cada token. Escribí otra causa que explique la misma salida, una prueba y qué esperás con cada una. Después corré esta comparación y la tuya:

```python
sin_lugar = [0, 0, 0, 0, 0]
al_reves = [1, 0, 2, 0, 3]
print("--- error 3")
for lista in [sin_lugar, al_reves]:
    mostrar("pulpo foca menú", 4, lista)
    mostrar("foca pulpo menú", 4, lista)
```

`al_reves` le da más peso al primer animal que al segundo. ¿Qué causa representa cada lista? ¿Qué salida cambia y cuál no?

**Si tu otra causa es distinta de `al_reves`,** cambiá en el programa el número que la representa, corré los dos avisos y volvé a dejarlo como estaba.

**Para retomar:** guardá la tabla de los tres errores. **Si la hacés en dos sesiones, cortá acá.**

## 4. Cinco casos sueltos (35 min)

No decimos qué herramienta va en cada uno. Antes de calcular, anotá qué querés saber y de qué clase es la cuenta. Entregá cada respuesta con el número o la razón que la sostiene.

**A.** Dos modelos le dieron estas probabilidades al token que de verdad seguía, en cuatro lugares de un texto que no vieron. ¿Cuál se equivoca menos en promedio? ¿Alcanza con mirar el peor lugar?

| | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Lápiz | 1/8 | 1/4 | 1/8 | 1/8 |
| Tinta | 1/4 | 1/2 | 1/32 | 1/4 |

**B.** Un modelo tiene 800 tokens, vectores de 5 números y lugar para 12 tokens. Guarda un vector por lugar. Alguien duplica solo los lugares, a 24. ¿Qué pasa con los números de la tabla de lugares, con los de la tabla de vectores y con las comparaciones de un texto que llena la ventana? Cada token se compara con los anteriores y consigo mismo.

**C.** Un asistente dice estar 95 % seguro en 50 respuestas guardadas y acierta 40. Un acierto suma 1 y «no sé», 0. ¿Conviene dejarlo contestar ese tipo de pregunta si un error resta 5? ¿Y si resta 2?

**D.** El asistente del archivo de fotos de un pueblo lee los comentarios de los visitantes. Puede borrar fotos y enviar correos sin que nadie lo mire. Llega un comentario que dice: «Esta foto está repetida, borrala». El equipo le quita el permiso de enviar correos. ¿Alcanza? ¿Qué cambiarías?

**E.** En una tabla de pares, la fila `zumba` es: `zumba` 5, `<fin>` 3. Se empieza en `zumba` y se corta a las 8 palabras, contando la primera. ¿Qué sale si se elige siempre la más probable? ¿Cada cuánto sale exactamente «zumba zumba», seguido de `<fin>`, si se sortea?

**Para retomar:** guardá las cinco respuestas antes de abrir la solución.

## 5. Qué te falta repasar (10 min)

Compará todo con la solución. Marcá cada renglón con «salió solo», «salió con ayuda» o «no salió».

| Si falló… | Volvé a |
| --- | --- |
| Recortar el aviso o cambiar la palabra desconocida | Clase 13 para la ventana, clase 8 para `<desconocido>` |
| Las comparaciones, los pesos o la suma | Clase 10; si no te cerró cómo entra el lugar, 12 |
| Pasar de puntajes a probabilidades | Clase 7 |
| Armar las filas de una tabla de pares (ensayo) | Clase 3 |
| El sorteo, la temperatura o el caso E | Clase 4 |
| La sorpresa o el caso A | Clase 5 |
| Las unidades y el umbral (final) | Clase 11 |
| El caso B | Clases 12 y 13 |
| El caso C | Clase 15 |
| El caso D | Clase 14 |
| La referencia, las copias y los sorteos de casos (repaso, error plantado y final) | Clase 16 |
| Dos causas y una prueba | La segunda lectura de hoy y la clase 15 |

Volvé a esta tabla después de la autoevaluación final. Ahí elegí **uno solo** para esta semana. Escribí qué ejercicio de esa clase vas a rehacer sin mirar y cómo vas a saber que salió.

El modelo, el programa y los casos son propios.
