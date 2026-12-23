# Qué se movió y por qué

Las salidas son de Python 3.14.3. Con 3.13.12, 3.12.8, 3.11.11 y 3.9.6 salió lo mismo. Vale una diferencia de 1 en el último decimal.

## 1. Tres resultados a mano

`ana` se compara consigo misma; `abre`, con `ana` y consigo misma; `cartas`, con los tres. Son 1 + 2 + 3 = 6 comparaciones.

| Token | Puntajes | Potencias | Total | Pesos | Resultado |
| --- | --- | --- | --- | --- | --- |
| `ana` | 5 | 32 | 32 | 1 | (1, 2) |
| `abre` | 2, 4 | 4, 16 | 20 | 0.2, 0.8 | (1.8, 0.4) |
| `cartas` | 2, 0, 1 | 4, 1, 2 | 7 | 0.571, 0.143, 0.286 | (0.857, 1.429) |

Por ejemplo, el primer número de `cartas` es (4 × 1 + 1 × 2 + 2 × 0) / 7 = 6/7 = 0.857.

En la fila de `cartas` pesa más `ana`, no ella misma. `cartas` es (0, 1): solo cuenta el segundo número del otro vector. El de `ana` es 2 y el suyo, 1. `abre` tiene puntaje 0 y aun así pesa 0.143.

No demuestra: que `ana` y `cartas` tengan algo que ver. Los vectores son inventados.

## 2. Cambiar el último

Se mueve solo el tercero. Sus puntajes son 1, 2 y 1; las potencias, 2, 4 y 2, sobre 8; los pesos, 0.25, 0.5 y 0.25; el resultado, (1.5, 0.5).

A quien quiere rehacer todo: las filas de `ana` y `abre` no usan el tercer vector en ningún paso. No hay vector que las cambie, así que probar con otros no agrega nada. Rehacerlas serviría para encontrar un error de cuenta, que es otra pregunta.

No demuestra: que el tercer resultado cambie con cualquier reemplazo. Con el mismo vector y otro nombre daría lo mismo.

## 3. El programa

Las tres partes que faltaban:

```python
return a[0] * b[0] + a[1] * b[1]
return actual + 1
suma[0] = suma[0] + reparto[i] * vectores[i][0]
```

Valen otras formas que den lo mismo, como `1 + actual`. Sale:

```text
['ana', 'abre', 'cartas']
1 pesos [1.0] resultado [1.0, 2.0]
2 pesos [0.2, 0.8] resultado [1.8, 0.4]
3 pesos [0.571, 0.143, 0.286] resultado [0.857, 1.429]
```

No demuestra: que el programa ande con vectores de tres números. `puntaje` y `atender` usan solo dos.

## 4. Predecir antes de correr

**Otro final.** Se mueve solo la fila 3, como en la parte 2:

```text
['ana', 'abre', 'puertas']
1 pesos [1.0] resultado [1.0, 2.0]
2 pesos [0.2, 0.8] resultado [1.8, 0.4]
3 pesos [0.25, 0.5, 0.25] resultado [1.5, 0.5]
```

**Otro comienzo.** Se mueven las tres. `luis` está en todas las cuentas:

```text
['luis', 'abre', 'cartas']
1 pesos [1.0] resultado [2.0, 1.0]
2 pesos [0.5, 0.5] resultado [2.0, 0.5]
3 pesos [0.4, 0.2, 0.4] resultado [1.2, 0.8]
```

**Otra frase, y su comienzo cambiado:**

```text
['no', 'hay', 'pan']
1 pesos [1.0] resultado [0.0, 0.0]
2 pesos [0.333, 0.667] resultado [0.667, 0.0]
3 pesos [0.25, 0.25, 0.5] resultado [0.25, 0.5]
['ya', 'hay', 'pan']
1 pesos [1.0] resultado [-2.0, 0.0]
2 pesos [0.111, 0.889] resultado [0.667, 0.0]
3 pesos [0.25, 0.25, 0.5] resultado [-0.25, 0.5]
```

| Fila | Pesos | Resultado |
| --- | --- | --- |
| 1 | igual | cambia |
| 2 | cambian | igual |
| 3 | iguales | cambia |

Lo más probable es haber dicho que se movían los tres, y el segundo no se movió. En la fila 2, el primer número era 0 y ahora es −2, pero también pesa menos: 1/9 × (−2) + 8/9 × 1 = 6/9, lo mismo que 2/3. Los dos caminos se compensaron. Es una coincidencia de números elegidos para eso, no una regla.

A la persona de la tercera lectura: no le creería. El segundo token sí mira al primero, y acá se ve en los pesos, que cambiaron. Le pediría los pesos de esa fila antes y después, o que pruebe con otro vector.

**Sin la regla:**

```text
['ana', 'abre', 'cartas']
1 pesos [0.8, 0.1, 0.1] resultado [1.0, 1.7]
2 pesos [0.19, 0.762, 0.048] resultado [1.714, 0.429]
3 pesos [0.571, 0.143, 0.286] resultado [0.857, 1.429]
['ana', 'abre', 'puertas']
1 pesos [0.842, 0.105, 0.053] resultado [1.105, 1.684]
2 pesos [0.167, 0.667, 0.167] resultado [1.667, 0.333]
3 pesos [0.25, 0.5, 0.25] resultado [1.5, 0.5]
```

Ahora un cambio al final mueve también las filas 1 y 2. Al entrenar, el resultado de `abre` se usa para predecir el tercer token, y ya lleva algo de él adentro. La fila 3 es la misma que con la regla, porque el último token no tiene nada adelante. Por eso, mirar solo la última fila no alcanza para encontrar este error.

No demuestra: cuánto mejoraría un modelo por mirar la respuesta. Muestra que puede hacerlo.

## 5. El mensaje urgente

**No lo firmaría.** El primer número del resultado es 0.727 × 0 + 0.091 × 4 + 0.182 × 0 = 0.364, mayor que 0.3. Todo sale de `gotera`: los otros dos vectores tienen 0 en esa posición, y su peso no puede sumar nada ahí.

La prueba es cambiar una palabra por vez y volver a aplicar la regla:

| Prueba | Pesos en la última fila | Primer número | ¿Urgente? |
| --- | --- | --- | --- |
| Como llegó | 0.727, 0.091, 0.182 | 0.364 | sí |
| `buenas` pasa a (0, 0) | 0.25, 0.25, 0.5 | 1 | sí |
| `gotera` pasa a (0, 0) | 0.727, 0.091, 0.182 | 0 | no |

También vale sacar la palabra en lugar de cambiarla. Sin `buenas`, el primer número es 1.333; sin `gotera`, 0.

`buenas` no sumó nada al primer número. Lo achicó, porque le sacó peso a `gotera`. Si se saca `gotera` de la lista, este mensaje deja de salir urgente. Que los pesos sumen 1 dice que el reparto está bien hecho, no por qué salió urgente.

**Firmaría:** «En este mensaje, `gotera` es la que lo hace urgente, aunque pese 0.091. No recomendamos sacarla. Probamos un solo mensaje: falta probar otros antes de cambiar la lista».

**No se puede asegurar** qué pasa con otros mensajes, ni que en un modelo grande se pueda seguir la cuenta así. Acá hay una sola atención y una regla a la vista.
