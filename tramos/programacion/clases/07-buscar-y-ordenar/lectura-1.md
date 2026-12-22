# Qué te permite decir «no está»

Caso ficticio. Hay cuatro cartas tapadas en fila: 8, 3, 11 y 6. No están en orden y quien busca no lo sabe. Alguien pide la 11 y después la 5.

```
1  Mientras queden cartas tapadas:
2      Destapá la primera tapada
3      Si es igual a la buscada:
4          Escribí «está» y su lugar
5          Fin
6  Escribí «no está»
7  Fin
```

Esta es la **hoja de buscar**. Usa las tres formas que ya conocés: secuencia, decisión y repetición. Tiene dos renglones con Fin y el viaje acaba en el primero que lee.

Cada vez que comparás el número de una carta con otro número, contás **una comparación**. Preguntar si quedan cartas no cuenta.

## La sigo con la 5

Predigo «no está», con cuatro comparaciones. Anoto una fila cada vez que voy a leer la línea 1.

| Cartas destapadas | Cartas tapadas | Comparaciones |
| --- | --- | --- |
| ninguna | 4 | 0 |
| 8 | 3 | 1 |
| 8, 3 | 2 | 2 |
| 8, 3, 11 | 1 | 3 |
| 8, 3, 11, 6 | 0 | 4 |

En la última fila la respuesta de la línea 1 es no. Sigo en la línea 6: «no está». Con la 11 el viaje es más corto: la encuentro en el lugar 3, con tres comparaciones, y termino en la línea 5.

## Dos cosas para mirar en la tabla

**Qué sigue siendo cierto.** En las cinco filas vale esta frase: «la buscada no está entre las destapadas». Al empezar vale porque no hay ninguna destapada. Después se conserva, porque solo vuelvo a la línea 1 si la carta nueva era distinta. Una frase que vale cada vez que se va a leer la pregunta de una repetición se llama **invariante** (*loop invariant*). Las cartas cambian de estado en cada vuelta. La frase sigue siendo cierta.

**Qué disminuye.** Las cartas tapadas bajan de a una en cada vuelta y no pueden ser menos de cero. Con cuatro cartas hay, como mucho, cuatro vueltas. La hoja termina.

Cada una hace una parte. Lo que disminuye asegura que la hoja llega a un Fin. Si llego a la línea 6, la línea 1 contestó no: no queda ninguna tapada. El invariante agrega que la buscada no está entre las destapadas. Entonces no está en la fila. Sin el invariante no podría firmar. Sin algo que disminuya, no sabría si voy a llegar.

## Los casos chicos

- **Fila vacía.** La primera respuesta es no. Escribo «no está», con cero comparaciones.
- **Una sola carta.** Hago una comparación, sea o no la buscada.
- **Repetidas.** En la fila 4, 7, 7, si busco la 7, la hoja escribe el lugar 2 y termina. No dice si hay otra.

La búsqueda carta por carta y la razón para afirmar que algo no está son una adaptación de colaboradores de Wikipedia, [Algoritmo de búsqueda](https://es.wikipedia.org/w/index.php?title=Algoritmo_de_b%C3%BAsqueda&oldid=168530372), «Búsqueda secuencial». La definición de invariante adapta [Loop invariant](https://en.wikipedia.org/w/index.php?title=Loop_invariant&oldid=1374771716), introducción, en inglés. La cantidad que disminuye adapta [Loop variant](https://en.wikipedia.org/w/index.php?title=Loop_variant&oldid=1348317423), introducción, en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: traducción, resumen, cartas en lugar de un vector, hoja y ejemplos propios.
