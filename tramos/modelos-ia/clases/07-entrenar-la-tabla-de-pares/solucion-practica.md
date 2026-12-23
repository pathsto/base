# Qué aprendió cada fila

Las salidas son de Python 3.14.3. Con 3.13.12, 3.12.8, 3.11.11 y 3.9.6 salió lo mismo, salvo los segundos. Vale una diferencia de 1 en el último decimal.

## 1. Puntajes a mano

| Fila | Potencias | Total | pan | leche | té |
| --- | --- | --- | --- | --- | --- |
| A | 8, 2, 1 | 11 | 0.727 | 0.182 | 0.091 |
| B | 1, 0.5, 0.25 | 1.75 | 0.571 | 0.286 | 0.143 |
| C | 2.828, 1.414, 1 | 5.242 | 0.540 | 0.270 | 0.191 |

- En la fila C, con 1.414 redondeado puede salirte 0.539.
- En la fila A, pan es **cuatro** veces más probable que leche: 8 contra 2. Hay dos puntos de diferencia, y cada punto duplica.
- 7, 6, 5 da lo mismo que B. Es la fila B con 7 puntos más en cada lugar.
- Para tener las probabilidades de A con tres negativos, restá lo mismo a los tres. Por ejemplo, −1, −3 y −4. Sirve cualquier fila negativa con esas diferencias.

No demuestra: que una fila de puntajes esté bien. Solo que se pasó bien a probabilidades.

## 2. La temperatura, por dos caminos

| Temperatura | Puntajes divididos | Potencias | pan | leche | té |
| --- | --- | --- | --- | --- | --- |
| 1 | 2, 1, 1 | 4, 2, 2 | 0.500 | 0.250 | 0.250 |
| 1/2 | 4, 2, 2 | 16, 4, 4 | 0.667 | 0.167 | 0.167 |
| 2 | 1, 0.5, 0.5 | 2, 1.414, 1.414 | 0.414 | 0.293 | 0.293 |

**Por las proporciones, con 1/2:** los cuadrados son 0.25, 0.0625 y 0.0625, y suman 0.375. Al dividir, 0.667, 0.167 y 0.167.

**Por las proporciones, con 2:** las raíces son 0.707, 0.5 y 0.5, y suman 1.707. Al dividir, 0.414, 0.293 y 0.293.

```python
def con_temperatura(fila, temperatura):
    nueva = {}
    for token in fila:
        nueva[token] = fila[token] / temperatura
    return nueva
fila = {"pan": 2, "leche": 1, "té": 1}
print(probabilidades(con_temperatura(fila, 0.5)))
print(fila)
```

La última línea muestra la fila original sin cambios. Si tu función escribe en `fila[token]`, cambia el modelo guardado, y la próxima temperatura se aplica sobre la anterior.

**Con temperatura 100** salen 0.335, 0.333 y 0.333. Los puntajes quedan casi iguales, y la fila, casi pareja. El orden se mantiene.

No demuestra: que los dos caminos coincidan siempre. Eso sale de la razón de la segunda lectura, no de estos casos.

## 3. Empujones a mano

**Primera pasada**

| Se prueba | Como está | Un punto más | Un punto menos | Queda |
| --- | --- | --- | --- | --- |
| `pan`, con 0 y 0 | 1.000 | 0.835 | 1.335 | `pan` en 1 |
| `té`, con 1 y 0 | 0.835 | 1.000 | 0.822 | `té` en −1 |

Por ejemplo, con `pan` en 1: (0.585 + 0.585 + 0.585 + 1.585) / 4 = 0.835.

**Segunda pasada**

| Se prueba | Como está | Un punto más | Un punto menos | Queda |
| --- | --- | --- | --- | --- |
| `pan`, con 1 y −1 | 0.822 | 0.920 | 0.835 | `pan` en 1 |
| `té`, con 1 y −1 | 0.822 | 0.835 | 0.920 | `té` en −1 |

No se mueve nada: terminó. Las probabilidades son 4/5 y 1/5, contra 3/4 y 1/4 contadas.

**Por qué no llegó.** Con un paso de 1, la diferencia entre los puntajes solo puede ser un entero. Con 1 da 2/3 y con 2 da 4/5. Para 3/4, `pan` tiene que ser tres veces más probable que `té`, y eso pide una diferencia **entre 1 y 2**: con 1 es el doble y con 2, cuatro veces. Hace falta un paso más chico. Más pasadas no cambian nada, porque ya no se mueve ninguno.

No demuestra: que con cualquier fila alcancen dos pasadas.

## 4. Toda la tabla

**La tabla contada**

| Token | Cuentas | Proporciones |
| --- | --- | --- |
| `la` | gata 3, luna 2 | 0.600 y 0.400 |
| `gata` | mira 1, duerme 1, `<fin>` 1 | 0.333 cada una |
| `mira` | la 2 | 1 |
| `luna` | y 1, mira 1 | 0.500 cada una |
| `y` | la 2 | 1 |
| `duerme` | y 1 | 1 |
| `<fin>` | ninguna | no tiene |

**Las tres partes:** `2 ** fila[token]`, `original - paso` y `original`.

```text
Antes: 2.807
Segundos: 0.19
Después: 0.774
la {'la': 0.0, 'gata': 0.602, 'mira': 0.0, 'luna': 0.397, 'y': 0.0, 'duerme': 0.0, '<fin>': 0.0}
gata {'la': 0.0, 'gata': 0.0, 'mira': 0.333, 'luna': 0.0, 'y': 0.0, 'duerme': 0.333, '<fin>': 0.333}
mira {'la': 1.0, 'gata': 0.0, 'mira': 0.0, 'luna': 0.0, 'y': 0.0, 'duerme': 0.0, '<fin>': 0.0}
luna {'la': 0.0, 'gata': 0.0, 'mira': 0.5, 'luna': 0.0, 'y': 0.5, 'duerme': 0.0, '<fin>': 0.0}
y {'la': 1.0, 'gata': 0.0, 'mira': 0.0, 'luna': 0.0, 'y': 0.0, 'duerme': 0.0, '<fin>': 0.0}
duerme {'la': 0.0, 'gata': 0.0, 'mira': 0.0, 'luna': 0.0, 'y': 1.0, 'duerme': 0.0, '<fin>': 0.0}
<fin> {'la': 0.143, 'gata': 0.143, 'mira': 0.143, 'luna': 0.143, 'y': 0.143, 'duerme': 0.143, '<fin>': 0.143}
```

Los segundos dependen de tu máquina.

1. **La fila que no se mueve** es `<fin>`: ningún par empieza ahí. Muestra 1/7 para cada token, porque los siete puntajes siguen en 0. La tabla contada no tiene esa fila.
2. **La fila `la`** queda en 0.602 y 0.397, contra 0.600 y 0.400. La mayor diferencia es de 0.003. No llega justo porque, con un paso de 0.1, la diferencia entre los dos puntajes es 0.6, y haría falta una apenas menor. La sorpresa que da la tabla contada en este texto es también 0.774, con tres decimales.
3. **`mira` después de `la`** da `3.9405221422046266e-05`, o sea 0.000039. Con 200 pasadas baja a `3.848923752395208e-08`. En la tabla contada es 0 desde el principio. El `0.0` de la salida es un redondeo. Los últimos dígitos pueden variar.
4. **Con `inicio = 5`** las probabilidades impresas son las mismas. Los puntajes no: `gata` pasa de 3.9 a 8.9, `luna` de 3.3 a 8.3 y los nunca vistos, de −10.0 a −5.0. Son 5 puntos más en toda la fila. Quien compare puntajes va a creer que son dos modelos distintos.
5. **No es la misma causa.**
   - Con 10 pasadas, `gata` queda en 0.308 y `Después` es 1.634. Falta entrenar: con más pasadas mejora.
   - Con paso 0.5, `gata` queda en 0.586. Con 200 pasadas sigue en 0.586. El paso es demasiado grande: la diferencia entre puntajes frena en 0.5, y tanto 0 como 1 dan más sorpresa.
   - Con paso 0.5, `Después` da 0.774, igual que con 0.1. Con tres decimales, ese promedio no muestra la diferencia. Hay que mirar las filas.
   - Si imprimiste los puntajes con paso 0.5, los nunca vistos quedan cerca de −46 y no en −50. En las cuentas exactas seguirían bajando. En la máquina, la mejora se vuelve tan chica que Python ya no la distingue. La probabilidad sigue siendo mayor que 0.

No demuestra: que la tabla sirva para otro texto. Todo se midió en el mismo texto con el que se entrenó.

## 5. Tres modelos en una carpeta

| Archivo | pan | leche | té |
| --- | --- | --- | --- |
| uno | 0.666 | 0.333 | 0.001 |
| dos | 0.666 | 0.333 | 0.001 |
| tres | 0.575 | 0.407 | 0.018 |

**El motivo de la primera no sirve.** El dos es el uno con 3 puntos menos en cada lugar, y en esta fila reparten igual. Que los puntajes sean más bajos no muestra que haya aprendido menos. Si aprendió menos en otras filas, con esta sola no se sabe.

**La segunda no está probada.** Los puntajes del tres son los del uno divididos por 2: es lo que queda si alguien guarda el uno con temperatura 2. Eso no demuestra que haya sido así. También pudo salir de otro texto o de otro entrenamiento. La fila sola no permite distinguirlo.

**Lo que se puede firmar:** «En esta fila, uno y dos dan las mismas probabilidades. El tres da otras, que coinciden con las del uno a temperatura 2. No sabemos cómo se hizo».

**Qué pedir:** las otras filas, para ver si también son la mitad, y el registro de cada archivo, con su texto, paso, pasadas, inicio y temperatura. Si en otra fila la relación no se cumple, la explicación de la temperatura cae.

También vale no borrar nada hasta tener las otras filas. No vale elegir por el tamaño de los puntajes.

Los textos, el programa y los casos son propios.
