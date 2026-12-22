# Cómo contrastar tus pruebas

Casos ficticios. Hay otras hojas posibles. Compará qué promete la tuya, qué frase conserva y qué cantidad baja, no solo las palabras.

## 1. Buscar

| Fila | Buscada | Resultado | Comparaciones |
| --- | --- | --- | --- |
| 7, 5a, 12, 5b, 3 | 12 | está, lugar 3 | 3 |
| 7, 5a, 12, 5b, 3 | 5 | está, lugar 2 | 2 |
| 7, 5a, 12, 5b, 3 | 10 | no está | 5 |
| vacía | cualquiera | no está | 0 |
| 5a | 5 | está, lugar 1 | 1 |
| 5a | 8 | no está | 1 |

**Todos los lugares.**

```
1  Mientras queden cartas tapadas:
2      Destapá la primera tapada
3      Si es igual a la buscada:
4          Anotá su lugar
5  Si no anotaste ningún lugar:
6      Escribí «no está»
7  Fin
```

Invariante: «los lugares anotados son exactamente los de las destapadas iguales a la buscada». Con la 5 anota 2 y 4. Con la 10 escribe «no está». Las dos veces hace cinco comparaciones: ya no puede frenar al encontrar la primera.

**Fila ordenada.**

```
 1  Mientras queden cartas tapadas:
 2      Destapá la primera tapada
 3      Si es igual a la buscada:
 4          Escribí «está» y su lugar
 5          Fin
 6      Si es mayor que la buscada:
 7          Escribí «no está»
 8          Fin
 9  Escribí «no está»
10  Fin
```

En 2, 5a, 5b, 9, 14: la 5 está en el lugar 2, con dos comparaciones. Para la 7 se detiene en la 9, con cuatro. Para la 20 destapa las cinco: el atajo no ahorra siempre.

En la fila 7, 5a, 12, 5b, 3, buscando la 5, esa hoja destapa la 7 y escribe «no está». Es falso. Sigue siendo cierto que la buscada no está entre las destapadas. Lo que se cae es la razón para descartar las tapadas: «todas las que siguen son mayores» necesita que la fila esté ordenada. Buscar la 3 muestra lo mismo. Con la 12, en cambio, la hoja contesta bien en esta fila, porque no hay ninguna mayor antes. Ese acierto no la salva.

## 2. Ordenar

| Nueva | Comparaciones | Fila | Quedan en el mazo |
| --- | --- | --- | --- |
| 9 | 0 | 9 | 5 |
| 4 | 1 | 4, 9 | 4 |
| 5a | 2 | 4, 5a, 9 | 3 |
| 12 | 1 | 4, 5a, 9, 12 | 2 |
| 5b | 3 | 4, 5a, 5b, 9, 12 | 1 |
| 1 | 5 | 1, 4, 5a, 5b, 9, 12 | 0 |

Total: 12. Con el mazo vacío se leen las líneas 1 y 7. Con una sola carta se leen 1, 2, 3, 4, 6, 1 y 7. En los dos casos hay cero comparaciones y la fila cumple.

**El mazo corto 4, 9, 5a, 5b.** La hoja original termina en 4, 5a, 5b, 9 con 0 + 1 + 2 + 2 = 5 comparaciones. Con «mayor o igual», la 5b pasa también al otro lado de la 5a y se detiene en la 4: hace tres. La fila queda 4, 5b, 5a, 9 y el total sube a 6. Si probaste la versión cambiada con el mazo de seis, la fila es 1, 4, 5b, 5a, 9, 12 y el total pasa de 12 a 13.

- **Primera oficina: autorizada.** La fila está ordenada y no falta ninguna carta. Da el resultado pedido, aunque puede hacer alguna comparación de más cuando hay iguales.
- **Segunda oficina: rechazada.** La 5a salió antes que la 5b y quedó después. La hoja original sí cumple: el dedo se frena al encontrar una igual.

**Las tres frases.** Al empezar, la fila vacía está ordenada y del mazo no salió nada. En cada vuelta la nueva entra con todas las mayores a su derecha y, si queda alguna a su izquierda, no es mayor: la fila sigue ordenada y suma justo la carta que salió. Al terminar, el mazo está vacío, así que la fila tiene todas las cartas, ordenadas.

## 3. Qué disminuye

**Hoja del fondo.** Con 3, 6, 8 termina: las tres pasan a la fila. Con 6, 3, 8 no termina:

| Al leer la línea 1 | Fila | Mazo |
| --- | --- | --- |
| Salida | vacía | 6, 3, 8 |
| Primera vuelta | 6 | 3, 8 |
| Segunda | 6 | 8, 3 |
| Tercera | 6, 8 | 3 |
| Cuarta | 6, 8 | 3 |

Las dos últimas filas son la misma situación: misma línea, misma fila y mismo mazo. Nada más influye en lo que sigue, así que se repite para siempre. La segunda vuelta contradice al compañero: el mazo tenía dos cartas y sigue teniendo dos. Una cantidad que **a veces** baja no asegura el final.

La hoja termina solamente si el mazo ya venía ordenado, con iguales permitidas, o vacío. Supongamos que una carta tiene antes otra mayor. Si la mayor entra en la fila, la menor ya no puede entrar. Si la mayor no entra, es porque la última de la fila es todavía más grande, y la que no va a poder entrar es ella. En los dos casos una carta vuelve al fondo sin parar y el mazo nunca se vacía. Fijate que «la fila está ordenada» vale todo el tiempo y que no se pierde ninguna carta: cada una está en la fila o en el mazo. Que un invariante sea cierto no prueba que la hoja termine.

**Hoja de las vecinas.** La fila 4, 2, 5a, 1 se ordena siempre con cuatro intercambios, elijas los pares que elijas. Un recorrido es 2, 4, 5a, 1 → 2, 4, 1, 5a → 2, 1, 4, 5a → 1, 2, 4, 5a.

| Fila | Vecinas al revés | Pares al revés, vecinas o no |
| --- | --- | --- |
| 3, 1, 2 | 1 | 2 |
| 1, 3, 2 | 1 | 1 |
| 1, 2, 3 | 0 | 0 |

La primera cantidad no bajó en el primer intercambio. No sirve. La segunda sí: intercambiar dos vecinas cambia solamente el orden entre esas dos. Con las demás, cada una sigue del mismo lado. Ese par estaba al revés y deja de estarlo, así que la cuenta baja **exactamente uno**. No puede bajar de cero, y la hoja termina. Al salir no hay vecinas al revés, por lo que la fila está ordenada.

## 4. Duplicar

| Cartas | Buscar una que no está | Ya ordenado | Al revés |
| --- | --- | --- | --- |
| 4 | 4 | 3 | 6 |
| 8 | 8 | 7 | 28 |
| 16 | 16 | 15 | 120 |

- **Buscar:** una comparación por carta. Se duplica justo.
- **Ya ordenado:** una por carta, salvo la primera. Queda uno por encima del doble: el doble de 3 es 6 y da 7; el doble de 7 es 14 y da 15.
- **Al revés:** 0 + 1 + 2 + … + 15 = 120. Pasa de cuatro veces la anterior: 4 × 6 = 24 y da 28; 4 × 28 = 112 y da 120.

Le diría que depende de la hoja y del mazo. «El doble» sirve para la búsqueda. Con el mazo al revés, duplicar las cartas más que cuadruplica las comparaciones.

Tu mazo mezclado de ocho tiene que caer entre 7 y 28, porque cada carta después de la primera hace al menos una comparación y como mucho una con cada carta de la fila. Una cuenta de 7 o de 28 también es válida.

**Otro mazo que cuesta 6:** por ejemplo, 3, 4, 2, 1. La 4 se compara con la 3, la 2 con las dos y la 1 con las tres. Hay ocho mazos así: cada carta nueva tiene que ser la más chica o la segunda más chica de las que ya salieron. En la segunda más chica, el dedo se frena recién en la última que quedaba.

**Dos mazos de 8.** Cuestan 28 + 28 = 56 y dan dos filas, no una. Faltan 120 − 56 = 64 comparaciones. Son las de cada carta de una mitad con cada carta de la otra: 8 × 8.

## 5. La bandeja de fichas

No la apruebo como está. El resultado es 2, 5a, 9, 14, 11, 12, 16. No está ordenado: la 14 quedó antes que la 11. Las vecinas de la 12 están bien y esa mirada no alcanza.

La hoja comparó la 12 con la 16 y con la 11, y se frenó. No tiene cómo enterarse de la 14, porque confía en que la fila ya estaba ordenada. Esa es la primera parte del invariante y acá **no valía al empezar**. Cada vuelta conserva el orden solo si lo encuentra.

Empezar con una fila que no está vacía no es el problema. Con una bandeja ordenada, la propuesta sirve y hace entre una y seis comparaciones para seis fichas. Pondría una condición: comprobar antes la bandeja.

- **Con control previo.** Comparo cada ficha con su vecina. Son cinco pares y aparece 14 mayor que 11. Si no hubiera ninguno al revés, usaría la bandeja como fila.
- **Si el control falla,** pongo todas en el mazo y empiezo con la fila vacía. Con el mazo 2, 5a, 9, 14, 11, 16, 12 son 0 + 1 + 1 + 1 + 2 + 1 + 3 = 9 comparaciones, además de las del control. Queda 2, 5a, 9, 11, 12, 14, 16.

También es válido pasar siempre todo por la hoja completa, sin control previo: cuesta más cuando la bandeja venía bien y no depende de lo que haya hecho otra persona. Mi firma vale mientras nadie mueva las fichas entre el control y el agregado.

Adaptación de colaboradores de Wikipedia, [Ordenamiento por inserción](https://es.wikipedia.org/w/index.php?title=Ordenamiento_por_inserci%C3%B3n&oldid=172584751), [Algoritmo de búsqueda](https://es.wikipedia.org/w/index.php?title=Algoritmo_de_b%C3%BAsqueda&oldid=168530372) y [Búsqueda lineal](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_lineal&oldid=158255513). Qué mazos llegan a la cuenta más alta sale de [Insertion sort](https://en.wikipedia.org/w/index.php?title=Insertion_sort&oldid=1376135275), «Best, worst, and average cases», en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: traducción, hojas, mazos, pruebas y cuentas propias.
