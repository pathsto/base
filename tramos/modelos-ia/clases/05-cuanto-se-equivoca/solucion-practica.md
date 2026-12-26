# Qué da cada cuenta

Casos ficticios. Las sorpresas salen de la tabla. Las salidas de programas son de correrlos con Python 3.14.3; con 3.9.6 salió lo mismo. Si tu último decimal difiere en 1 o 2, está bien.

## 1. Partir 1 al medio

1. 0, 1, 3 y 5 bits.
2. Entre qué enteros, y la tabla:

| Probabilidad | Está entre | Sorpresa entre | Tabla |
| --- | --- | --- | --- |
| 0,6 | 1 y 1/2 | 0 y 1 | 0,74 |
| 0,3 | 1/2 y 1/4 | 1 y 2 | 1,74 |
| 3/8 = 0,375 → 0,38 | 1/2 y 1/4 | 1 y 2 | 1,40 |
| 0,07 | 1/8 y 1/16 | 3 y 4 | 3,84 |

3. **No.** Da 1,40, menos que 1,5. Con más decimales es 1,42. La sorpresa cuenta mitades, y la mitad del camino entre dos probabilidades no es media mitad.
4. 0,14 da 2,84 y 0,07 da 3,84: **1 bit más**, porque es la mitad. Para 0,0035: 0,0035 → 0,007 → 0,014. La tabla da 6,16 para 0,014. Con dos duplicaciones, 6,16 + 2 = **8,16**.
5. Cerca de **0,10**. En la tabla, 0,10 da 3,32. Entre 3 y 4 bits, tenía que estar entre 1/8 y 1/16.

No demuestra: nada sobre un modelo. Hasta acá es solo la cuenta.

## 2. Dos modelos, las mismas frases

**El gato come pescado `<fin>`:**

| Siguió | A: probabilidad | A: sorpresa | B: probabilidad | B: sorpresa |
| --- | --- | --- | --- | --- |
| gato | 4/10 = 0,40 | 1,32 | 16/20 = 0,80 | 0,32 |
| come | 2/4 = 1/2 | 1 | 12/16 = 0,75 | 0,42 |
| pescado | 2/6 = 0,33 | 1,60 | 1/16 | 4 |
| `<fin>` | 1 | 0 | 1 | 0 |
| **Suma** | | **3,92** | | **4,74** |
| **Promedio** | | **0,98** | | **1,19** |

1. En A, dos de cuatro: «come», que empata, y `<fin>`. En B, tres de cuatro. Contando aciertos ganaría B.
2. Por sorpresa promedio gana **A**.
3. A: 0,40 × 0,5 × 0,333 × 1 = 0,067. B: 0,80 × 0,75 × 0,0625 × 1 = 0,0375. A le daba más probabilidad a la frase entera. Coincide con el promedio.
4. Una explicación posible: «B le dio más que A a los dos primeros tokens, pero a “pescado” le daba 1/16. Esos 4 bits pesan más que lo que ganó antes. Contar aciertos no distingue entre fallar por poco y fallar por mucho».

**El gato come pan `<fin>`:** cambia un solo token. En A, «pan» tiene 4/6 = 0,67: 0,58 bits. En B, 15/16 = 0,94: 0,09.

5. A: 1,32 + 1 + 0,58 + 0 = 2,90, promedio **0,73**. B: 0,32 + 0,42 + 0,09 + 0 = 0,83, promedio **0,21**. Gana B.
6. Sobre los **ocho** tokens. A: 3,92 + 2,90 = 6,82, promedio **0,85**. B: 4,74 + 0,83 = 5,57, promedio **0,70**. Elegiría **B** para las dos frases juntas. La diferencia es de 0,16 antes de redondear los promedios: alcanza para decidir con la tabla.

Con la primera frase sola se elegía A. Son cuatro tokens: alcanza uno raro para dar vuelta el resultado.

No demuestra: cuál es mejor con otras frases, ni si estas dos estaban en los textos que contó cada modelo.

## 3. El que casi no leyó

**Con las cuentas tal como están:**

| Siguió | Corto | Sorpresa | Largo | Sorpresa |
| --- | --- | --- | --- | --- |
| gato | 1/2 | 1 | 5/10 = 1/2 | 1 |
| duerme | **0** | no hay | 2/5 = 0,40 | 1,32 |
| `<fin>` | 1 | 0 | 4/7 = 0,57 | 0,81 |
| perro | 1/2 | 1 | 5/10 = 1/2 | 1 |
| come | **0** | no hay | 3/5 = 0,60 | 0,74 |
| pescado | 1 | 0 | 4/7 = 0,57 | 0,81 |
| `<fin>` | 1 | 0 | 3/4 = 0,75 | 0,42 |

1. El corto tiene dos tokens con probabilidad 0: «duerme» después de «gato» y «come» después de «perro». El largo, ninguno.
2. Su cuenta: el corto, 2 bits en **5** tokens, **0,40**. El largo, 6,10 en **7**, **0,87**. Premia al que declaró imposible lo que después pasó: esos dos tokens desaparecen de la cuenta.
3. La fila de «gato» del corto, con el total en 1 + 8 = 9:

| el | gato | perro | come | duerme | y | pescado | `<fin>` | Suma |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1/9 | 1/9 | 1/9 | 2/9 | 1/9 | 1/9 | 1/9 | 1/9 | 9/9 = 1 |

4. **Sumando 1 en los dos:**

| Siguió | Corto | Sorpresa | Largo | Sorpresa |
| --- | --- | --- | --- | --- |
| gato | 2/10 = 0,20 | 2,32 | 6/18 = 0,33 | 1,60 |
| duerme | 1/9 = 0,11 | 3,18 | 3/13 = 0,23 | 2,12 |
| `<fin>` | 2/9 = 0,22 | 2,18 | 5/15 = 0,33 | 1,60 |
| perro | 2/10 = 0,20 | 2,32 | 6/18 = 0,33 | 1,60 |
| come | 1/9 = 0,11 | 3,18 | 4/13 = 0,31 | 1,69 |
| pescado | 2/9 = 0,22 | 2,18 | 5/15 = 0,33 | 1,60 |
| `<fin>` | 2/9 = 0,22 | 2,18 | 4/12 = 0,33 | 1,60 |
| **Suma** | | **17,54** | | **11,81** |
| **Promedio** | | **2,51** | | **1,69** |

5. Elegiría el **largo**. Repartir parejo entre 8 da 3 bits siempre. Los dos quedan debajo, y el corto no por mucho. El orden es el contrario al del informe.

Los promedios de los dos subieron. Esperable: lo que se les da a los pares nunca vistos sale de los conocidos. El largo también paga, aunque no tenía ningún 0.

6. Antes, ninguna: la fila tiene total 0 y no se puede dividir por 0. Después, **1/8** cada uno. Es lo que corresponde a un modelo que ahí no contó nada.

No demuestra: que 1 sea la mejor cantidad para sumar, ni que el largo gane con cualquier texto. Son siete tokens.

## 4. Que lo cuente un programa (optativa)

1. Los huecos, en orden:

```python
    return (veces + extra) / (total + extra * len(TOKENS))
```
```python
                suma = suma + s
                medidos = medidos + 1
```
```python
            actual = token
```

También vale escribir `8` en lugar de `len(TOKENS)`. El último hueco hace que el token de esta vuelta sea el anterior de la próxima.

2 y 3. Sale:

```text
sorpresas: 1.0 3.0 1.58 None
sin sumar: None 0.87
sumando 1: 2.5 1.67
```

- La tabla da 1,60 para 1/3 porque redondea a 0,33. Con todos los decimales es 1,58. Por eso el programa da 2,50 y 1,67, y a mano salió 2,51 y 1,69.
- `None` avisa que no hay promedio: hay un token con probabilidad 0. No es un 0.

4. Sale `1.0` con `"gato"` y `1.0` con `"y"`. Si no diera 1, el total de la división no contaría los 8 tokens.
5. Sale `0.4 0.87`: los números del informe de la parte 3.
6. Sale `0.0 3.03`. Con la versión que saltea, el terco tiene un promedio **perfecto**: de los siete tokens midió uno, `<fin>` después de «duerme», y lo daba por seguro. Con los siete da 3,03, peor que repartir parejo. Le creo a la segunda.

Con `extra` en 0, si la prueba tuviera algo después de «y», el modelo corto se detendría con `ZeroDivisionError: division by zero`.

No demuestra: que el programa sirva con palabras fuera de la lista. Una palabra que no está en `corto` detiene el programa con un `KeyError` cuando le toca ser `actual`.

## 5. El informe que llegó

**Lo rechazaría.** Los promedios están bien calculados, no hay ceros y los dos modelos sumaron 1. La falla está en otro lado: X se midió en **4** tokens e Y en **5**. A X le falta `<fin>`, justo el token donde le fue peor.

| Siguió | X | Y |
| --- | --- | --- |
| llevo | 1 | 2 |
| pan | 2 | 2 |
| al | 1 | 2 |
| club | 2 | 2 |
| `<fin>` | 5 | 1 |
| **Suma** | **11** | **9** |
| **Promedio en 5 tokens** | **2,2** | **1,8** |

Un dictamen posible:

> No apruebo la recomendación de X. Su 1,5 sale de cuatro tokens y el 1,8 de Y, de cinco. El pedido incluye avisar dónde termina el mensaje, así que `<fin>` se mide en los dos. Con los cinco tokens, X promedia 2,2 e Y, 1,8: en este mensaje predijo mejor Y. Es un solo mensaje; antes de elegir pediría repetir la medición con más.

También vale aprobar con la condición de medir los cinco tokens en los dos: esa cuenta ya se puede hacer con la tabla y da vuelta el resultado.

Si el pedido fuera solo completar palabras, se podría sacar `<fin>`, pero de **los dos**: X tendría 1,5 e Y, 8/4 = 2. Lo que nunca vale es sacarlo de uno.

La tabla no permite afirmar cuál predice mejor en otros mensajes, ni si lo que completan es cierto o útil.

Los textos, las tablas y los programas son propios.
