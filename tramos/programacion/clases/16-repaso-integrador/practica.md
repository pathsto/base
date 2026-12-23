# Los cascos del club

**Ayuda permitida: sin ayuda.** Lápiz, papel y las lecturas de esta clase. Todo se puede hacer en papel. Todos los casos son ficticios.

**Si querés correr los programas,** usá [Python Tutor](https://pythontutor.com/visualize.html): es gratis, no pide cuenta y no se instala nada. Está en inglés. Dejá Python 3.11, pegá la función y agregá al final una línea por prueba, con la llamada y lo esperado: `print(abrir([4, -6, 3]), 2)`. Apretá *Visualize Execution* y después *Last*. Tu programa se envía a su servidor, así que no escribas datos personales. Si no abre, probá con la consola de [python.org/shell](https://www.python.org/shell/): pegá la función, apretá *Enter* en un renglón vacío y escribí las pruebas de a una. Si ninguna anda, seguí cada llamada con lápiz y anotá que no lo corriste.

**Siempre en este orden:** lo esperado, que sale del pedido; tu predicción, que sale de leer el código; y recién después, comprobar. No borres nada.

**Dónde cortar:** al final de la parte 2.

## 1. El plan, sin código (35 min)

Un club presta cascos de bici. Como hay cascos prestados de días anteriores, durante el día algunas personas se llevan y otras devuelven. El club pide:

> **«Recibís los movimientos del día, en orden. Un número negativo son cascos que alguien se lleva y uno positivo, cascos que alguien devuelve. Decime con cuántos cascos hay que abrir, como mínimo, para que ningún retiro se quede corto».**

Los movimientos son números enteros. Lo que se devuelve se puede volver a prestar enseguida.

1. **Entender (5 min).** Escribí el pedido con tus palabras: qué entra, qué sale y qué no importa. ¿Importa el orden? Mostralo con dos listas que tengan los mismos números.
2. **Casos chicos (10 min).** Resolvé a mano `[-2]`, `[2, -2]`, `[4, -6, 3]`, `[-3, 2, -4, 5, -2]` y `[]`. Para cada una mostrá las dos mitades: que con tu número alcanza y qué retiro se queda corto con uno menos. Si tu número es 0, decí por qué no hace falta mirar uno menos.
3. **Tres atajos (10 min).** Alguien propone tres maneras rápidas. Para cada una buscá una lista en la que falle y decí si pide cascos de más o de menos.
   - Atajo 1: sumá todos los movimientos. Si da negativo, abrí con lo que falta. Si no, con 0.
   - Atajo 2: abrí con el retiro más grande.
   - Atajo 3: abrí con la suma de todos los retiros.
4. **Tu plan (10 min).** Escribí los pasos para resolver cualquier lista recorriéndola **una sola vez**. Decí qué número o números llevás anotados. Después inventá **cinco listas que intenten romper tu plan**, cada una por una razón distinta. Al lado de cada una, lo esperado.

Si después de quince minutos no te sale un plan, dibujá los cascos que hay en el armario como una línea que sube y baja, suponiendo que abrís con 0 y que se puede deber. Mirá qué punto del dibujo te contesta la pregunta. Si sigue sin salir, anotá hasta dónde llegaste y pasá a la parte 2.

**Para retomar:** guardá los casos chicos, el plan y las cinco listas con lo esperado. No los cambies después de ver código.

## 2. El programa de otra persona (20 min)

Alguien del club manda esta función y explica la idea: «Abro con cero. Cada vez que un retiro se queda corto, sumo los que faltan. Al final devuelvo todos los que sumé». Numerá las líneas, desde el 1.

```python
def abrir(movimientos):
    hay = 0
    sumados = 0
    for m in movimientos:
        hay = hay + m
        if hay < 0:
            sumados = sumados - hay
    return sumados
```

En la línea 7, `hay` es negativo, así que restarlo suma: si `sumados` es 0 y `hay` es −4, queda en 4.

1. Trazala con `[6, -2, -5, 4, -3]`. Primero escribí lo esperado, a mano y sin mirar el código. Después completá una fila por vuelta.

| Vuelta | `m` | `hay` después de la línea 5 | ¿Entra en el `if`? | `sumados` al terminar |
| --- | --- | --- | --- | --- |
| 1 | 6 | ____ | ____ | ____ |
| ____ | ____ | ____ | ____ | ____ |

2. En el armario no puede haber −1 cascos. ¿Qué quiere decir que `hay` valga −1?
3. ¿Qué parte de la lista no cambió `sumados`? ¿Por qué?
4. Quien la escribió agrega: «La probé con `[4, -6, 3]`, con `[-2, 2]` y con `[]`. Las tres dan bien». Comprobalo siguiendo las tres llamadas. ¿Qué firmarías hasta acá? Escribilo en una oración.

**Para retomar:** guardá la tabla y tu oración. **Este es un buen lugar para cortar.**

## 3. Encontrar, corregir y defender (35 min)

1. **Probar (8 min).** Escribí tu predicción para tus cinco listas y para los casos chicos de la parte 1. Después comprobá. Si alguna no coincide con lo esperado, primero releé el pedido. Cuando tengas un contraejemplo, buscá el más corto que puedas y decí por qué no hay uno más corto.
2. **Informar (3 min).** Entrada, lo esperado con la frase del pedido y lo que devuelve.
3. **Ubicar (6 min).** Hacé la tabla de tu contraejemplo. ¿En qué vuelta la función deja de hacer lo que cuenta su autor? Decí qué valor miraste. Escribí en una oración **con qué listas falla**, no solo con cuál.
4. **Tres propuestas (8 min).** Antes de comprobar, predecí para cada una qué devuelve con tu contraejemplo y con `[-3, 2, -4, 5, -2]`. Volvé a la función original entre una y otra.
   - Propuesta A: que la línea 7 diga `sumados = -hay`.
   - Propuesta B: agregar `hay = 0` después de la línea 7, adentro del `if`.
   - Propuesta C: que la línea 6 diga `if -hay > sumados:` y la 7, `sumados = -hay`.
5. **Defender (10 min).** Elegí una que corrija la función, escribila entera y volvé a hacer **todas** las pruebas. Después defendela para cualquier lista: qué frase vale al terminar cada vuelta, por qué empieza, por qué sigue y por qué termina. Cerrá con las dos mitades: por qué con lo que devuelve alcanza y por qué con uno menos no.

**Si te trabás.** Si a los ocho minutos no pudiste acortar el contraejemplo, probá con listas de dos movimientos. Si en cinco minutos no te sale la frase de la defensa, completá esta: «Para los movimientos ya recorridos, `sumados` es ____ y `hay` es ____».

**Para retomar:** guardá el informe, tus predicciones y la defensa.

## 4. Otra versión y otro costo (25 min)

**Primera (17 min).** Otra persona manda esta. Si se parece a tu plan, contestá igual.

```python
def abrir_b(movimientos):
    nivel = 0
    minimo = 0
    for m in movimientos:
        nivel = nivel + m
        if nivel < minimo:
            minimo = nivel
    return -minimo
```

En la última línea, el signo menos cambia el signo: si `minimo` es −4, devuelve 4. Si es 0, devuelve 0.

- Trazala con `[-3, 2, -4, 5, -2]`.
- El club pregunta: «En el armario nunca hay −5 cascos. ¿Podemos usar una función que anota números imposibles?». Autorizá, rechazá o poné una condición, con tus pruebas y una razón.
- Una semana después, el club pide algo más: **«Que en todo momento, también al abrir, haya por lo menos 2 cascos en el armario»**. Hay dos propuestas. **D:** que la última línea diga `return 2 - minimo`. **E:** que la línea 3 diga `minimo = -2`. Predecí qué devuelve cada una con `[-3, 2, -4, 5, -2]` y con `[5, -4]`, y después comprobá. ¿Cuál cumple el pedido nuevo? ¿Por qué?

**Segunda (8 min).** Una tercera persona trabaja en papel. Para saber cuántos cascos hay después de cada movimiento, vuelve a sumar la lista desde el primero hasta ese. Al final elige el más bajo, contando también el 0 del principio, y abre con lo que falta para que ese quede en 0.

- ¿Su respuesta va a ser distinta de la tuya?
- Contá cuántos números lee en total con 4 movimientos. Predecí cuántos con 8 y con 16, y después calculalos. Compará con recorrer la lista una sola vez.
- ¿Se lo dirías al club como un error?

**Para retomar:** guardá todo. Antes de abrir la solución, escribí qué parte de tu defensa te parece más floja. Después compará. Si hay una diferencia, buscá primero la fila o la frase en la que aparece.

> **Fuente:** el caso, los programas y las consignas son propios. De Python Tutor, de Philip Guo, solo se describe el uso.
