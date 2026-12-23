# De una unidad a dos capas

**Ayuda permitida: documentación.** Las tres lecturas y la [documentación de Python](https://docs.python.org/es/3.14/). Las predicciones van sin ayuda. Los casos son ficticios.

**Qué necesitás.** Papel y Python 3 en tu máquina, sin instalar bibliotecas. Vas a usar un solo archivo, `capas.py`. Correlo desde la terminal, parado en esa carpeta: `python3 capas.py`, o `py capas.py` en Windows. **Si no podés usar Python,** hacé igual las partes 1, 2, 4 y 5 en papel. En la 3, escribí las predicciones y, después de guardar la práctica, compará con las salidas de la solución. Anotá que no lo corriste.

**La regla no cambia:** una unidad se enciende si la suma es **mayor** que el umbral. Usá números enteros.

**Antes de cada comprobación,** escribí qué esperás y qué te haría cambiar de idea. No borres la predicción. Cerrá cada parte con algo que tu prueba no demuestra.

**Podés hacer la clase en dos sesiones.** Cortá al terminar la parte 3.

## 1. Unidades a mano (20 min)

| Unidad | Peso de A | Peso de B | Umbral |
| --- | --- | --- | --- |
| U | 2 | 3 | 3 |
| V | 2 | 3 | 2 |
| W | −1 | −1 | −2 |

1. Para cada una, calculá las cuatro sumas y las cuatro salidas. Escribí con palabras cuándo se enciende.
2. En V, A tiene peso 2. ¿Cambia la salida en alguna fila cuando A pasa de 0 a 1? Explicá por qué.
3. Elegí pesos y umbral para «A o B», sin repetir los de la lectura. Hacé lo mismo para «B y no A».
4. Copiá en `capas.py` el programa de la primera lectura. Cambiá los pesos y el umbral de la última línea para comprobar tus cinco unidades.

**Si una fila no coincide,** compará primero la suma. Si la suma es igual al umbral, la salida es 0.

**Para retomar:** guardá las cinco tablas y `capas.py`.

## 2. ¿Se puede con una sola? (20 min)

Alguien pide dos tablas, cada una con una sola unidad. Una se puede hacer y la otra no.

| A | B | «si A, entonces B» | «las dos o ninguna» |
| --- | --- | --- | --- |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |

1. Escribí las cuatro condiciones de cada tabla, con a, b y L.
2. Para la que se puede, da pesos y umbral, y comprobá las cuatro filas.
3. Para la que no, mostrá que las condiciones chocan, sin elegir ningún número.

**Si no encontrás por dónde empezar,** mirá la fila 0, 0. ¿Qué signo tiene que tener L?

**Para retomar:** guardá las ocho condiciones.

## 3. Buscar con un programa (30 min)

El programa va a probar todos los pesos y umbrales enteros de −3 a 3, y contar cuántas unidades hacen cada tabla. Agregá esto al final de `capas.py`. Faltan dos partes, marcadas con `____`.

- `range(-3, 4)` recorre de −3 a 3: el último número no entra.
- Los tres `for`, uno adentro del otro, prueban cada combinación de a, b y umbral.
- `==` entre dos listas da `True` si tienen los mismos valores en el mismo orden.

```python
def tabla(pesos, umbral):
    salidas = []
    for caso in casos:
        salidas.append(____)
    return salidas

def contar(pedida, desde, hasta):
    cantidad = 0
    for a in range(desde, hasta + 1):
        for b in range(desde, hasta + 1):
            for umbral in range(desde, hasta + 1):
                if ____:
                    cantidad = cantidad + 1
    return cantidad

pedidas = {
    "A y B": [0, 0, 0, 1],
    "A o B": [0, 1, 1, 1],
    "si A, entonces B": [1, 1, 0, 1],
    "una o la otra": [0, 1, 1, 0],
    "las dos o ninguna": [1, 0, 0, 1],
}
for nombre in pedidas:
    print(nombre, contar(pedidas[nombre], -3, 3))
```

Escribí las predicciones antes de correr.

1. ¿Cuántas combinaciones prueba por tabla? ¿Qué tablas van a dar 0?
2. Correlo. «A y B» da más de una. ¿Qué te dice eso sobre comparar tus pesos con los de otra persona?
3. Cambiá `-3, 3` por `0, 3` en la última línea. ¿Qué tabla pasa a dar 0? ¿Quiere decir que una unidad no puede hacerla?
4. Dos tablas dan 0 en las dos corridas. ¿Qué sabés por el programa y qué sabés por las condiciones?

**Si sale `NameError: name '____' is not defined`,** queda una parte sin completar. **Si sale `NameError: name 'pesos' is not defined`,** mirá la segunda parte: adentro de `contar` los pesos se llaman `a` y `b`, y `tabla` los espera juntos en una lista. Si Python te sugiere otro nombre, no lo uses. **Con `-3, 3`, «A y B» tiene que dar 10.** Si da otro número, revisá que la primera parte llame a `unidad` con `caso`, `pesos` y `umbral`. **Si a los diez minutos no te sale,** anotá qué hueco te faltó, borrá de `capas.py` lo que agregaste en esta parte y seguí con la 4. Cuando guardes la práctica, compará con las dos líneas de la solución.

**Para retomar:** guardá las dos salidas. **Este es un buen lugar para cortar.**

## 4. Dos capas y un cambio (35 min)

Esta es la red de la tercera lectura. Agregala al final de `capas.py`:

```python
def red(entradas):
    p = unidad(entradas, [1, 1], 0)
    q = unidad(entradas, [1, 1], 1)
    salida = unidad([p, q], [1, -1], 0)
    return [p, q, salida]

for caso in casos:
    print(caso, red(caso))
```

**Cuatro cambios (20 min).** Cada uno parte de la red **original** y toca un solo número. Primero completá a mano una tabla con P, Q y la salida. Marcá qué filas cambian en el medio y cuáles en la salida. Recién después corré los cuatro.

1. El peso de Q en la salida pasa de −1 a −2.
2. El peso de P en la salida pasa de 1 a 2.
3. El peso de B en P pasa de 1 a −1.
4. El peso de B en Q pasa de 1 a 2.

¿En cuál cambió el medio en más filas que la salida? ¿Por qué no llegó todo?

**Otra solución (15 min).** Armá otra red de dos capas que haga «una o la otra, pero no las dos». Al menos una unidad del medio tiene que hacer una tabla distinta de «al menos una» y de «las dos». Hacé la tabla a mano y comprobala con el programa.

**Si tu red falla en una fila,** no cambies todo. Mirá qué le llega a la salida en esa fila y si el medio hace lo que esperabas.

**Para retomar:** guardá las cuatro predicciones, las salidas y tu red.

## 5. El informe de las palabras que invierten (20 min)

Caso ficticio. Un programa lee frases cortas y decide si tiene que invertir el sentido de cada palabra, como en «no malo» o «nunca malo». Mira solo **la palabra anterior**. A vale 1 si esa palabra es «no». B vale 1 si esa palabra es «nunca». Hoy usa una sola unidad, con peso 1 para A, peso 3 para B y umbral 0.

El informe dice: «El peso de "nunca" es 3 y el de "no" es 1, así que "nunca" influye el triple en la decisión. Además, hay que invertir cuando aparece una o la otra, pero nunca se dan las dos. Es la tabla que una sola unidad no puede hacer. Recomendamos pasar a dos capas».

¿Qué firmarías? Entregá tu dictamen con sus cuentas, qué queda sin saber y qué cambio en el programa te haría revisar la decisión.

**Para retomar:** guardá el dictamen antes de abrir la solución.

Los casos y los programas son propios.
