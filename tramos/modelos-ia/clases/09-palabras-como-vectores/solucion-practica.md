# Cómo leer tus cercanías

## 1. Tres pares, a mano

| | alguien | abre | la | puerta | cierra | caja | lámpara | alumbra | Suma |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `abre` | 2 | 0 | 2 | 1 | 0 | 1 | 0 | 0 | 6 |
| `cierra` | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 3 |
| `puerta` | 0 | 1 | 2 | 0 | 1 | 0 | 0 | 0 | 4 |
| `lámpara` | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 2 |

`puerta` no tiene a `alguien`: está a tres lugares. `abre` tiene a `puerta` 1 vez y `puerta` a `abre` 1 vez.

| Par | Producto | Largos | Parecido |
| --- | --- | --- | --- |
| `abre` y `cierra` | 2 + 2 + 1 = 5 | 3,1623 y 1,7321 | 0,91 |
| `puerta` y `lámpara` | 2 × 1 = 2 | 2,4495 y 1,4142 | 0,58 |
| `abre` y `puerta` | 2 × 2 = 4 | 3,1623 y 2,4495 | 0,52 |

Los largos son las raíces de 10, 3, 6 y 2.

`abre` y `puerta` están juntas y quedan últimas: comparten una sola columna, `la`. Si las pusiste primeras, mediste si aparecen juntas y no si tienen las mismas vecinas. El parecido de `puerta` y `lámpara` también viene entero de `la`, una palabra que acompaña a casi todo. El orden entre 0,58 y 0,52 no dice mucho en un texto de cuatro notas.

## 2. El programa

Los cuatro espacios:

1. `j != i`
2. `a[i] * b[i]`
3. `math.sqrt(producto(a, a))`
4. `producto(a, b) / (largo(a) * largo(b))`

Otra forma que dé lo mismo también vale. Con `i` igual a 0, `desde` es 0 y `hasta` es 3: `j` recorre 0, 1 y 2, y el primer espacio saltea el 0. Multiplicar una lista por sí misma, posición por posición, y sumar es justo lo que pide el largo.

```text
proporciones iguales: 1.0
nada en común: 0.0
sin vecinas: None
['alguien', 'abre', 'la', 'puerta', 'cierra', 'caja', 'lámpara', 'alumbra']
abre [2, 0, 2, 1, 0, 1, 0, 0] largo: 3.1623
cierra [1, 0, 1, 1, 0, 0, 0, 0] largo: 1.7321
puerta [0, 1, 2, 0, 1, 0, 0, 0] largo: 2.4495
lámpara [0, 0, 1, 0, 0, 0, 0, 1] largo: 1.4142
abre cierra 0.91
abre puerta 0.52
puerta lámpara 0.58
```

Las pruebas chicas revisan la cuenta del parecido, no el conteo. El conteo se revisa comparando los vectores con los tuyos.

## 3. El cuaderno de la cabaña

```text
cerca de helada
   caliente 0.94 apariciones: 3
   fría 0.87 apariciones: 4
   muy 0.87 apariciones: 2
cerca de abre
   cierra 1.0 apariciones: 3
   calienta 0.83 apariciones: 2
   deja 0.83 apariciones: 2
cerca de abierta
   cerrada 0.92 apariciones: 4
   sopa 0.64 apariciones: 5
   leche 0.6 apariciones: 7
producto de abre y cierra
   la 9
   puerta 1
   ventana 1
   alguien 9
   caja 1
```

**Pares contrarios.** `abre` y `cierra`, `abierta` y `cerrada`, y también `helada` y `caliente`. Si buscaste otras palabras, valen `calienta` y `enfría`, 0,91, y `fría` y `caliente`, 0,88.

**Por qué `helada` queda más cerca de `caliente` que de `fría`.** Las tres aparecen con `sopa`, `leche` y `está`. `fría` tiene además la nota `la leche queda fría hasta tarde`, que le suma `queda`, `hasta` y `tarde`. Esas columnas alargan su vector y `helada` no las tiene. Lo decide una sola nota: sin ella, las dos quedarían en 0,94. Y si en cambio sacás solo `la sopa está caliente`, el orden se da vuelta: `fría` 0,87 y `caliente` 0,83. Con 2, 3 y 4 apariciones, una nota alcanza para cambiar cuál queda primera. Este orden no dice nada sobre los contrarios en general. Dice que hay pocas notas para ordenar estas dos palabras.

**Qué comparten `abre` y `cierra`.** Las hace siempre `alguien`, sobre `la` puerta, `la` ventana o `la` caja. El 1,00 dice que en estas notas tienen exactamente las mismas cuentas. Nada en esos números muestra que una acción deshace a la otra.

`muy` tampoco significa «helada». Está ahí porque comparte `está`.

## 4. Cambiar la ventana

```text
ventana 1
cerca de llave
   olla 0.99 apariciones: 3
   tormenta 0.98 apariciones: 3
   mesa 0.98 apariciones: 5
ventana 2
cerca de llave
   puerta 0.86 apariciones: 5
   alguien 0.83 apariciones: 12
   caja 0.82 apariciones: 4
ventana 4
cerca de llave
   abre 0.92 apariciones: 3
   cierra 0.9 apariciones: 3
   alguien 0.87 apariciones: 12
producto de llave y tormenta
   la 15
```

**Ventana 1.** Casi todo lo que `llave` tiene al lado es `la`, y a `tormenta` le pasa lo mismo. El producto entero, 15, viene de esa columna. El 0,98 dice que las dos van después de `la`.

**Ventana 4.** Las más cercanas son acciones, `abre` y `cierra`. En `alguien abre la puerta con la llave`, `llave` alcanza a `puerta`, a `con` y a los dos `la`. Las cuatro están también a cuatro lugares o menos de `abre`. No hace falta que `llave` llegue hasta `abre`: comparten lo que hay en el medio.

**La ventana correcta.** No hay una que sirva para todo. Depende de qué cercanía buscás. Se elige, se informa y se prueba con pares que una persona haya revisado. Con otro cuaderno, el resultado puede ser distinto.

## 5. Sin la palabra que está en todos lados

```text
llave tormenta con la: 0.98 sin la: None
llave olla con la: 0.99 sin la: 1.0
llave puerta con la: 0.84 sin la: 0.0
llave silencio con la: None sin la: None
producto de llave y olla
   sobre 1
```

- **`tormenta`**: con ventana 1 su única vecina era `la`. Sin esa columna, su vector es todo 0 y no hay nada que comparar.
- **`olla`**: sube a 1,00. `aportes` muestra una sola columna, `sobre`, con 1. Las dos listas tienen una única cuenta, la misma. Es el número más alto y se apoya en una nota de cada palabra.
- **`puerta`**: las dos tienen vecinas además de `la`, pero ninguna en común. Este 0 sí es una medida.
- **`silencio`**: está sola en su nota. No tuvo vecinas nunca.

Si el programa escribiera 0 en lugar de `None`, `tormenta` y `puerta` se verían iguales. En una se midió y no hubo nada en común; en la otra no se pudo medir.

## 6. Las notas del club

El informe ordena por el número y no mira nada más.

| Par | Apariciones | Decisión | Por qué |
| --- | --- | --- | --- |
| `compra` y `vende` | 4 y 4 | Rechazar | Son acciones contrarias. Quien busca comprar recibiría avisos de venta sin que se le diga |
| `linterna` y `brújula` | 1 y 1 | No activar todavía | El 1,00 sale de una nota cada una, `falla`. Además son objetos distintos |
| `soga` y `cuerda` | 4 y 4 | El mejor candidato, con revisión | Tienen más notas y una persona puede confirmar que en el club las usan para lo mismo |

Más apariciones no arreglan `compra` y `vende`: el problema es lo que mide el parecido. Para un buscador que ponga juntos todos los avisos sobre transacciones, podría servir, si lo dice.

El 0,98 tampoco prueba que `soga` y `cuerda` sean lo mismo: `soga` y `carpa` tienen 0,95. Lo que decide es la revisión de una persona, y el número solo sirvió para proponer el par. También vale pedir más avisos antes de activarlo. Y vale rechazarlo si explicás que en montaña las dos palabras pueden nombrar cosas distintas: eso es lo que la persona tiene que confirmar.

Rechazar `linterna` y `brújula` directamente también vale, si el motivo es que son objetos distintos. Decir que se rechaza porque 1,00 «está mal calculado», no: la cuenta es correcta.

**Qué me haría cambiar.** Para `soga` y `cuerda`, un aviso donde no se puedan intercambiar. Para `linterna` y `brújula`, que el club quiera agrupar equipo en lugar de reemplazar palabras.

Todas las notas, los programas y las cuentas son propios.
