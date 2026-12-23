# Qué cuenta cada fila

Textos ficticios. Las salidas son de Python 3.14.3. Con 3.13.12, 3.12.8, 3.11.11 y 3.9.6 salió lo mismo.

## 1. La tabla a mano

Van a ser 12 pares: cada palabra tiene un token detrás. Son `el gato`, `gato come`, `come y`, `y el`, `el gato`, `gato duerme`, `duerme y`, `y el`, `el perro`, `perro come`, `come solo` y `solo <fin>`.

| Actual | Cuentas | Total | Proporciones |
| --- | --- | --- | --- |
| `el` | `gato` 2, `perro` 1 | 3 | 2/3 ≈ 0,67 y 1/3 ≈ 0,33 |
| `gato` | `come` 1, `duerme` 1 | 2 | 1/2 = 0,5 cada una |
| `come` | `y` 1, `solo` 1 | 2 | 1/2 = 0,5 cada una |
| `y` | `el` 2 | 2 | 1 |
| `duerme` | `y` 1 | 1 | 1 |
| `perro` | `come` 1 | 1 | 1 |
| `solo` | `<fin>` 1 | 1 | 1 |
| `<fin>` | ninguna | 0 | no hay |

El orden de las filas puede ser otro. Los totales suman 12.

**`come` y `duerme`.** `come` repartió sus dos cuentas entre dos continuaciones. `duerme` tuvo una sola, y se la llevó entera. Las dos suman 1 porque cada una reparte **su** total, sea 2 o 1.

**La fila de `<fin>`.** Pasar a proporciones es repartir un total. Ningún par empieza con `<fin>`, así que el total es 0 y no hay nada que repartir. «0 de 0» no tiene respuesta.

**`perro come` y `gato come`.** La tabla contesta lo mismo: `y` con 0,5 y `solo` con 0,5. Solo mira el último token, y en los dos casos es `come`. En el texto, a `gato come` le siguió `y` y a `perro come` le siguió `solo`. Esa diferencia está en el texto y no en la tabla.

No demuestra: que en otro texto pase lo mismo. Son doce palabras inventadas.

## 2. El texto, desde un archivo

```text
['el', 'gato', 'come', 'y', 'el', 'gato', 'duerme', 'y', 'el', 'perro', 'come', 'solo', '<fin>']
```

**Con tres renglones y espacios de más,** la lista no cambia. `split` corta en los espacios y en los saltos de línea, y varios seguidos cuentan como un corte. Por eso un archivo de 40 palabras da 41 elementos, contando `<fin>`, esté como esté dividido.

**Con `cafe.txt`** salen cinco tokens las dos veces:

```text
['el', 'café', 'abre', 'hoy', '<fin>']
['el', 'cafÃ©', 'abre', 'hoy', '<fin>']
```

Cambió uno, el que tiene tilde, y Python no avisó nada. Que la cantidad de tokens sea la esperada no prueba que se haya leído bien.

**Con el archivo vacío** sale `['<fin>']`.

No demuestra: que cualquier otra codificación falle así. Otra combinación puede dar otras letras o detenerse con un error.

## 3. Una fila por token

Los cuatro lugares son `"<fin>"`, `{}`, `actual` y `siguiente`. Salen:

```text
el {'gato': 2, 'perro': 1}
gato {'come': 1, 'duerme': 1}
come {'y': 1, 'solo': 1}
y {'el': 2}
duerme {'y': 1}
perro {'come': 1}
solo {'<fin>': 1}
<fin> {}
```

**El control del total.** Una manera, para agregar al final:

```python
todas = 0
for token in cuentas:
    fila = cuentas[token]
    for siguiente in fila:
        todas = todas + fila[siguiente]
print("Cuentas:", todas)
```

Sale `Cuentas: 12`, uno menos que los tokens de la lista.

**Con `actual = siguiente` adentro del `if`,** todas las filas salen vacías y el total es 0. `actual` empieza en `""`, así que la condición es falsa en la primera vuelta. Como lo único que podría cambiarlo está adentro, sigue siendo falsa siempre. No hay ningún error en pantalla.

No demuestra: que el programa cuente bien cualquier texto. Muestra que coincide con una tabla hecha a mano que tiene un token repetido con continuaciones distintas. Eso descubre varias fallas que un texto sin repeticiones no mostraría.

## 4. Dividir, controlar y preguntar

Una versión, para agregar a `pares.py`:

```python
def suma_de(fila):
    suma = 0
    for siguiente in fila:
        suma = suma + fila[siguiente]
    return suma

def proporciones(fila):
    total = suma_de(fila)
    resultado = {}
    for siguiente in fila:
        resultado[siguiente] = fila[siguiente] / total
    return resultado

for token in cuentas:
    if suma_de(cuentas[token]) == 0:
        print(token, "sin cuentas")
    else:
        partes = proporciones(cuentas[token])
        mostrar = {}
        for siguiente in partes:
            mostrar[siguiente] = round(partes[siguiente], 2)
        suma = suma_de(partes)
        print(token, mostrar)
        print("   suma", suma, suma == 1, 0.999999 < suma and suma < 1.000001)
```

Comparar con `== 0` está bien para las cuentas, porque son números enteros y se guardan justos. Para las proporciones va la tolerancia.

**Con `gato.txt`** las proporciones son las de la parte 1. Python las muestra con punto, y a los enteros les agrega `.0`. Las siete filas suman `1.0` y pasan los dos controles. `<fin>` sale `sin cuentas`.

**Con `luna.txt`** hay 17 cuentas y las filas de los tokens que se repiten son:

| Actual | Cuentas | Proporciones |
| --- | --- | --- |
| `la` | `nena` 2, `puerta` 2, `nieve` 1, `luna` 1 | 0,33, 0,33, 0,17 y 0,17 |
| `nena` | `abre` 1, `ve` 1 | 0,5 cada una |
| `puerta` | `y` 1, `<fin>` 1 | 0,5 cada una |
| `y` | `la` 2 | 1 |

`abre`, `ve` y `cuida` van a `la`; `nieve` va a `y`, y `luna` a `cuida`, todas con proporción 1. La fila de `<fin>` queda sin proporciones.

**La fila que falla con `==` es la de `la`:**

```text
la {'nena': 0.33, 'puerta': 0.33, 'nieve': 0.17, 'luna': 0.17}
   suma 0.9999999999999999 False True
```

Se aleja de 1 en la decimosexta cifra. Si se salteara una cuenta al dividir y el total siguiera siendo 6, se alejaría en 1/6, cerca de 0,17. La tolerancia de una millonésima separa bien ese caso del redondeo. Si la cuenta se perdió al contar, el total pasa a ser 5 y la suma vuelve a dar 1, salvo el redondeo: eso se descubre con el total de cuentas, que tiene que ser 17, o con la fila hecha a mano.

Si redondeaste antes de sumar, acá te dio 1: 0,33 + 0,33 + 0,17 + 0,17. Es casualidad: con 1, 4 y 1 da 1,01. Si sumaste en otro orden o con otra función de Python, puede salir `1.0`: por eso el control no puede depender de `==`.

**La división por cero.** Por ejemplo, con `print(1 / suma_de(cuentas["<fin>"]))`, termina con `ZeroDivisionError: division by zero`. `proporciones(cuentas["<fin>"])` no sirve para verlo: devuelve `{}`, porque no llega a dividir. Tampoco `cuentas["<fin>"]["la"]`, que se detiene antes, con un `KeyError`.

**Tu texto está bien resuelto si:**

- el total de cuentas es la cantidad de palabras;
- la fila que contaste a mano coincide con la del programa, continuación por continuación;
- cada fila con cuentas pasa el control con tolerancia, y `<fin>` queda sin cuentas;
- anotaste la primera diferencia que encontraste, si hubo, y de dónde salió. Una mayúscula o una coma pegada es lo más común.

No demuestra: que las proporciones sirvan para textos de otra persona o de otro tema.

## 5. El aviso del río

La rechazaría para predecir qué sigue. Con esa función sale:

```text
cuando {}
llueve {'cuando': 1}
el {'llueve': 1, 'y': 2}
río {'el': 2}
crece {'río': 1}
y {'crece': 1, 'cierra': 1}
puente {'el': 1}
cierra {'puente': 1}
baja {'río': 1}
<fin> {'baja': 1}
```

La fila de `el` dice que después vino `llueve` una vez e `y` dos. En el texto, después de `el` vino `río` dos veces y `puente` una. La tabla guarda lo que vino **antes** de cada token. En la función, la fila se elige con `siguiente` y adentro se suma `actual`: están cambiados.

Los números del informe son ciertos. Hay 13 cuentas, las filas con cuentas suman 1 y hay una sola fila vacía. Lo falso es lo que concluye: que la fila vacía es la que tenía que ser y que la tabla está lista.

Los controles no lo descubren. Al dar vuelta los pares no cambia cuántos son, y cualquier fila de cuentas dividida por su total suma 1. La fila vacía, en cambio, estaba a la vista: es la de `cuando`, la primera palabra, y la que tiene que estar vacía es la de `<fin>`.

Se puede firmar cualquiera de estas, u otra que diga lo mismo:

- «Rechazada para predecir qué sigue. La fila de `<fin>` tiene una cuenta, y después del final no viene nada».
- «Rechazada. En el texto, después de `el` viene `río` dos veces y `puente` una, y la tabla no lo dice».
- «Se aprueba cuando la función use `fila = cuentas[actual]` y sume en `fila[siguiente]`, y la fila de `el` coincida con una contada a mano». Con ese cambio, la fila queda `{'río': 2, 'puente': 1}`.

También es cierto que 13 palabras son muy pocas para predecir los avisos de un pueblo. Es una buena objeción, pero sola no encuentra la falla: con mil avisos, la tabla seguiría guardando lo que vino antes. Y decir que sirve para «qué suele venir antes» es correcto, aunque no es lo que se pidió.

No demuestra: que, corregida, acierte con avisos nuevos.

Los programas, tablas y dictámenes son propios.
