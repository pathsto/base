# Un token, cuarenta parámetros

Las salidas son de Python 3.14.3. Con 3.13.12, 3.12.8, 3.11.11 y 3.9.6 salió lo mismo. Vale una diferencia de 1 en el último decimal.

## 1. Al revés, con posición

| Lugar | Token | Suma | Key | Value | Comparación | Potencia | Peso |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `pan` | (−1, −1) | (−1, −1) | (−3, 0) | 1 | 2 | 2/3 |
| 2 | `té` | (2, 1) | (1, 2) | (6, 0) | −1 | 0.5 | 1/6 |
| 3 | `primero` | (0, 1) | (1, 0) | (0, 0) | −1 | 0.5 | 1/6 |

La query de `primero` es (−1, 0), igual que en la lectura. Los pesos quedan pegados al **lugar**, no a la palabra: 2/3 es para quien esté primero.

- Atención: 2/3 × (−3) + 1/6 × 6 + 0 = −1. Con el vector de `primero`, queda (−1, 1).
- Unidad A: −1 + 2 − 1.5 = −0.5, así que da 0. Unidad B: 1 + 2 − 1 = 2.
- Puntajes: `té` 0, `pan` 2, `primero` −2 y `<fin>` 0. Potencias: 1, 4, 0.25 y 1. Total: 6.25.
- Probabilidades: `té` 0.160, **`pan` 0.640**, `primero` 0.040 y `<fin>` 0.160.

No demuestra: que el modelo acierte con otras frases. Es una sola.

## 2. Sin posición

Los vectores entran solos: `té` (2, 0), `pan` (−1, 0) y `primero` (0, 1).

| Token | Key | Value | Comparación | Potencia | Peso |
| --- | --- | --- | --- | --- | --- |
| `té` | (0, 2) | (6, 0) | 0 | 1 | 0.4 |
| `pan` | (0, −1) | (−3, 0) | 0 | 1 | 0.4 |
| `primero` | (1, 0) | (0, 0) | −1 | 0.5 | 0.2 |

La tabla sirve para las dos frases. Cada token lleva la misma key, el mismo value y el mismo peso adonde vaya, y una suma no cambia si se cambia el orden. **Ahí se ve que van a terminar igual**, antes de llegar a las unidades.

- Atención: 0.4 × 6 + 0.4 × (−3) = 1.2. Queda (1.2, 1).
- Unidad A: 1.2 + 2 − 1.5 = 1.7. Unidad B: −1.2 + 2 − 1 = −0.2, así que da 0.
- Potencias: 3.249, 1, 0.308 y 1. Total: 5.557.
- Probabilidades: `té` 0.585, `pan` 0.180, `primero` 0.055 y `<fin>` 0.180.

**No hay empate entre `té` y `pan`.** Que las dos frases den lo mismo no quiere decir que las dos comidas queden iguales. `té` gana porque su vector tiene un 2 y el de `pan`, un −1.

Queda mal respondida `pan té primero`: vino primero `pan` y gana `té`. Con otros números podría ser la otra. Sin posición, este modelo no puede acertar las dos.

No demuestra: que pase con cualquier tabla. Eso sale de la razón, que la suma no depende del orden, y vale para un modelo de un solo bloque.

## 3. Con el programa

**Dónde está cada cuenta:** los pesos, en el comentario 2; el vector de `primero`, en el 3, donde `suma` empieza con `ultimo`; la unidad en 0, en el 4.

**Las tres partes:** `posiciones[lugar][1]`, `query` y `value`.

```text
té pan primero | con posición: True
  pesos [0.667, 0.167, 0.167] suma [3.5, 1.0] unidades [4.0, 0]
    té 0.886
    pan 0.055
    primero 0.003
    <fin> 0.055
pan té primero | con posición: True
  pesos [0.667, 0.167, 0.167] suma [-1.0, 1.0] unidades [0, 2.0]
    té 0.16
    pan 0.64
    primero 0.04
    <fin> 0.16
té pan primero | con posición: False
  pesos [0.4, 0.4, 0.2] suma [1.2, 1.0] unidades [1.7, 0]
    té 0.585
    pan 0.18
    primero 0.055
    <fin> 0.18
pan té primero | con posición: False
  pesos [0.4, 0.4, 0.2] suma [1.2, 1.0] unidades [1.7, 0]
    té 0.585
    pan 0.18
    primero 0.055
    <fin> 0.18
```

En las dos corridas sin posición son iguales todos los números que se muestran. Si imprimís más decimales y difiere el último, es por el orden en que la máquina suma números redondeados.

**Las otras dos frases** también dan lo mismo entre sí, y eso con la posición puesta:

```text
té primero pan | con posición: True
  pesos [0.077, 0.308, 0.615] suma [-2.385, 0.0] unidades [0, 1.385]
    té 0.2
    pan 0.523
    primero 0.077
    <fin> 0.2
primero té pan | con posición: True
  pesos [0.308, 0.077, 0.615] suma [-2.385, 0.0] unidades [0, 1.385]
    té 0.2
    pan 0.523
    primero 0.077
    <fin> 0.2
```

`pan` entra como (−1, 0), y su query es −1 × (0, 1) + 0 × (−1, 0) = (0, −1). Multiplica por 0 el primer número de cada key, que es donde quedó el lugar. Solo mira el segundo, que depende de la palabra. Los pesos van con la palabra, y el orden vuelve a no contar.

La posición le da al modelo un dato. Que lo use depende de las tablas, y estas las armé para que lo usara `primero`.

No demuestra: que un modelo real trate así a esas palabras.

## 4. Tabla por tabla

| Tabla | Cuenta | Parámetros |
| --- | --- | --- |
| Vectores | 4 × 2 | 8 |
| Posiciones | 3 × 2 | 6 |
| Query | 2 × 2 | 4 |
| Key | 2 × 2 | 4 |
| Value | 2 × 2 | 4 |
| Unidades | 2 × 2 pesos + 2 umbrales | 6 |
| Salida | 4 × 2 | 8 |
| **Total** | | **40** |

```text
vectores 8
posiciones 6
query 4
key 4
value 4
unidades 4
umbrales 2
salida 8
total 40
```

La fila `<fin>` se cuenta: son 2 números guardados que se pueden ajustar, aunque estas frases no los usen. Lo mismo vale para los ceros.

| Tabla | Con 8 números | Con 16 números | Se multiplica por |
| --- | --- | --- | --- |
| Vectores | 1000 × 8 = 8000 | 16 000 | 2 |
| Posiciones | 50 × 8 = 400 | 800 | 2 |
| Query, key y value | 3 × 8 × 8 = 192 | 768 | 4 |
| Unidades | 16 × 8 + 16 = 144 | 272 | un poco menos de 2 |
| Salida | 1000 × 16 = 16 000 | 16 000 | 1 |
| **Total** | **24 736** | **33 840** | cerca de 1.37 |

Query, key y value crecen por filas y por columnas. Los 16 umbrales no cambian. La tabla de salida depende del vocabulario y de las unidades, no del largo del vector. Acá el total no llega a duplicarse porque esa tabla es la más grande. Con otros tamaños puede ser distinto.

No demuestra: que el modelo más grande prediga mejor. Contar dice cuánto se guarda, no cuánto acierta.

## 5. Empujar un vector

```text
pan 0 0.175 0.644 promedio 0.409
pan 0.1 0.169 0.728 promedio 0.449
pan -0.1 0.181 0.568 promedio 0.375
<fin> 0.1 0.175 0.644 promedio 0.409
<fin> -0.1 0.175 0.644 promedio 0.409
```

Te quedás con **−0.1**: el promedio baja de 0.409 a 0.375. No mejora en los dos. La sorpresa de `pan` baja de 0.644 a 0.568 y la de `té` sube de 0.175 a 0.181. Decide el promedio.

Con `<fin>` no se mueve nada, porque no aparece como entrada en ninguno de los dos ejemplos. Ese vector no se entrena con ellos.

No demuestra: que el modelo quede mejor para textos que no están en los ejemplos.

## 6. Un cambio que pasa las pruebas

**No lo firmaría.** Con −3 el peso más grande sigue siendo el del primer lugar. Lo que cambia es el signo: donde había `té`, el modelo dice «lo contrario de `té`». Como hay solo dos comidas, parece que respondiera la última.

**La prueba que lo muestra** repite la comida: en `té té primero`, la última es `té`. Con el 3 cambiado por −3 gana `pan`, con 0.969, y `pan` ni siquiera está en la frase. También sirve `pan pan primero`, donde gana `té` con 0.790.

**Un cambio de un número que sí sirve:** el −1 de la segunda fila de la query por 1. La query de `primero` pasa a ser (1, 0) y los pesos, 0.111, 0.444 y 0.444: el segundo lugar pesa más que el primero.

| Frase | Con value −3 | Con query 1 |
| --- | --- | --- |
| `té pan primero` | `pan` 0.917 | `pan` 0.578 |
| `pan té primero` | `té` 0.546 | `té` 0.769 |
| `té té primero` | `pan` 0.969, mal | `té` 0.873 |
| `pan pan primero` | `té` 0.790, mal | `pan` 0.746 |

Valen otros: cambiar por −1 el 1 de la segunda fila de la key, o por 3 el −1 del lugar 1. Dan estos mismos resultados. Cualquier otro vale si pasa las cuatro frases.

**Queda sin comprobar** qué hace con textos de otro largo o donde `primero` no está al final. También que nadie más use el modelo para pedir la primera.

Los textos, el programa, los números del modelo y los casos son propios.
