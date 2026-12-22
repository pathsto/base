# Cartas sobre la mesa

**Ayuda permitida: sin ayuda.** Papel, lápiz, los diecisiete papelitos de la apertura y las dos hojas de la clase. Todos los casos son ficticios.

Los mazos se escriben de arriba abajo y las filas, de izquierda a derecha. «Ordenada» quiere decir de menor a mayor, con las iguales juntas. 5a y 5b valen lo mismo.

**Antes de mover una carta** escribí el resultado que esperás, cuántas comparaciones y qué te haría cambiar de idea. **Al comprobar**, anotá una fila cada vez que vayas a leer la línea 1: qué hay en cada lugar, cuántas comparaciones llevás y si el invariante sigue siendo cierto. Una comparación es un par de números que mirás. Mirarlos una vez alcanza para saber si uno es menor, igual o mayor que el otro: cuenta una, aunque la hoja haga dos preguntas sobre ese par.

Si corregís una hoja, guardá la vieja y volvé a probar desde el comienzo. Cerrá cada tramo con algo que tus pruebas no demuestran.

## 1. Buscar (30 min)

La fila tapada es 7, 5a, 12, 5b, 3.

- Seguí la hoja de buscar para la 12, para la 5 y para la 10. Después probala con una fila vacía y con una fila que solo tiene la 5a, buscando la 5 y buscando la 8.
- Escribí otra hoja que anote **todos** los lugares donde está la buscada, o «no está» si no hay ninguno. Escribí su invariante y probala con la 5 y con la 10.
- Escribí una tercera hoja para filas que ya vienen ordenadas. Tiene que decir «no está» sin destapar todo cuando sea posible. Probala con la fila 2, 5a, 5b, 9, 14, buscando la 5, la 7 y la 20.
- Encontrá una búsqueda en la que esa tercera hoja conteste mal, en una fila desordenada. Decí qué parte de la razón se cae.

**Para retomar:** guardá las tres hojas con sus pruebas. Juntá todos los papelitos.

## 2. Ordenar (45 min)

El mazo es 9, 4, 5a, 12, 5b, 1.

- Seguí la hoja de ordenar. Después de cada vuelta copiá la fila, lo que queda en el mazo y las comparaciones de esa carta.
- Probala con un mazo vacío y con uno de una sola carta. ¿Qué líneas se leen en cada caso?
- Cambiá la línea 4: en lugar de «sea mayor que la nueva», escribí «sea mayor o igual que la nueva». Seguí esa versión con el mazo corto 4, 9, 5a, 5b o, si querés comprobarla entera, con el de seis cartas.
- Dos oficinas quieren usar la versión cambiada. La primera pide solamente que la fila quede ordenada. La segunda pide además que las fichas con el mismo número queden en el orden en que salieron del mazo. Emití un dictamen para cada una.
- Escribí la defensa del invariante de la hoja original en tres frases: por qué vale al empezar, por qué cada vuelta lo conserva y qué asegura al terminar.

**Para retomar:** dejá a la vista las dos hojas y tus tres frases. En el tramo que sigue vas a revisar hojas ajenas.

## 3. Qué disminuye (35 min)

Un compañero propone la **hoja del fondo**:

```
1  Mientras queden cartas en el mazo:
2      Tomá la primera del mazo: es la nueva
3      Si la fila está vacía o la última de la fila no es mayor que la nueva:
4          Poné la nueva al final de la fila
5      Si no:
6          Poné la nueva debajo de todo el mazo
7  Fin
```

- Probala con el mazo 3, 6, 8 y con el mazo 6, 3, 8. Decidí si cada viaje termina y mostrá la prueba.
- El compañero dice: «El mazo baja, así que termina». Señalá la vuelta que lo contradice. Después describí todos los mazos con los que la hoja sí termina.

Otra compañera trabaja sobre una fila destapada, con la **hoja de las vecinas**:

```
1  Mientras haya dos cartas vecinas con la izquierda mayor que la derecha:
2      Elegí un par así e intercambiá las dos cartas
3  Fin
```

- Seguila con la fila 4, 2, 5a, 1. Después repetila eligiendo otros pares. Anotá cuántos intercambios hiciste cada vez.
- Para defender que termina, hay dos cantidades propuestas. **Primera:** cuántos pares de **vecinas** están al revés. **Segunda:** cuántos pares de cartas, vecinas **o no**, están al revés. Calculá las dos en cada paso de la fila 3, 1, 2. Decidí cuál sirve y explicá por qué baja en uno cada vez que intercambiás dos vecinas. Pensá qué pasa con ese par y con los pares que forman con el resto de la fila.

**Para retomar:** guardá la cantidad que elegiste. Volvé a la hoja de ordenar para el tramo siguiente.

## 4. Duplicar (40 min)

Copiá la tabla. En la primera pasada completala entera con tus predicciones, en lápiz suave.

| Cartas | Buscar una que no está | Ordenar un mazo ya ordenado | Ordenar un mazo al revés |
| --- | --- | --- | --- |
| 4 | | | |
| 8 | | | |
| 16 | | | |

- Comprobá las filas de 4 y de 8 con los papelitos del 1 al 8, ejecutando las hojas. Usá solo la 5a.
- Calculá la fila de 16 **sin** ejecutar. Escribí la razón de cada número.
- En cada columna, compará cada cuenta con el doble de la anterior y con cuatro veces la anterior. Escribí qué le dirías a alguien que piensa que «el doble de cartas es el doble de trabajo».
- Mezclá los papelitos del 1 al 8 y ordenalos. Antes de empezar, escribí entre qué números tiene que caer la cuenta.
- El mazo 4, 3, 2, 1 cuesta 6. Encontrá otro mazo con esas cuatro cartas que también cueste 6.
- Ordenar por separado dos mazos de 8, los dos al revés, no cuesta lo mismo que ordenar uno de 16 al revés. Explicá de dónde sale la diferencia.

**Para retomar:** marcá la tabla corregida y dejá visible la predicción que falló, si hubo una. Usá una hoja limpia para el último encargo.

## 5. La bandeja de fichas (25 min)

En un consultorio hay una bandeja con las fichas 2, 5a, 9, 14, 11, 16, en ese orden. Llega la ficha 12. Una empleada propone ahorrar trabajo: usa la bandeja como fila, pone solo la 12 en el mazo y sigue la hoja de ordenar. Hace la prueba y muestra el resultado: «La 12 quedó entre la 11 y la 16, y no se perdió ninguna ficha. Queda aprobado para todos los días».

Autorizá, rechazá o poné una condición. Entregá el procedimiento que firmarías, con tu evidencia, su costo en comparaciones y su límite.

**Para retomar:** guardá el dictamen firmado antes de abrir las soluciones. Dejá escrito qué esperás que la solución confirme o contradiga.

Adaptación de colaboradores de Wikipedia, [Ordenamiento por inserción](https://es.wikipedia.org/w/index.php?title=Ordenamiento_por_inserci%C3%B3n&oldid=172584751) y [Algoritmo de búsqueda](https://es.wikipedia.org/w/index.php?title=Algoritmo_de_b%C3%BAsqueda&oldid=168530372), «Búsqueda secuencial». La versión para filas ordenadas adapta [Búsqueda lineal](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_lineal&oldid=158255513), «En una lista ordenada». [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: cartas de papel, hojas, mazos, pruebas y encargos propios.
