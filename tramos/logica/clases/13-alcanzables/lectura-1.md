# Hasta dónde se llega

En el video, el problema de alcanzabilidad pregunta qué nodos se alcanzan desde un origen siguiendo aristas dirigidas, y el nodo rojo, que no es el origen y tiene todas sus aristas hacia afuera, no se alcanza. Este bloque define alcanzar con las palabras de Lógica 12 y muestra cómo se justifica un sí y cómo se justifica un no.

## Alcanzar

Un nodo z es **alcanzable** desde u si hay un recorrido de u a z. Por el teorema de Lógica 12, si u y z son distintos, eso es lo mismo que decir que hay un camino de u a z: el recorrido más corto lo es. Y todo nodo es alcanzable desde sí mismo, por el camino de largo 0. Por eso, en esta clase, **la lista de alcanzables desde u incluye a u**.

El libro de Erickson, que usa la práctica, también incluye al origen. No todos los textos lo aclaran: antes de comparar una cantidad con la de otra fuente, fijate si cuenta el origen.

## Cómo se justifica un sí

Para afirmar que z es alcanzable desde u alcanza con mostrar un camino de u a z, con cada paso en `aristas.csv`. Es una prueba corta y cualquiera la revisa con `camino.py`.

## Cómo se justifica un no

Para afirmar que z **no** es alcanzable desde u, una secuencia que falla no sirve: en Lógica 12 viste que puede haber otra. Lo que sirve es un conjunto de nodos R con dos propiedades:

1. u está en R;
2. **de R no sale ninguna arista**: toda arista que empieza en un nodo de R termina en un nodo de R.

Entonces ningún recorrido desde u sale de R: empieza adentro y cada paso sigue una arista, que termina adentro. Si z no está en R, z no es alcanzable desde u.

## Dos casos resueltos

Caso ficticio, sobre los archivos de Lógica 11.

**Desde diego.** De diego sale una arista, a admins-dominio; de admins-dominio, una, a dc-01; y de dc-01, ninguna. El conjunto R = {diego, admins-dominio, dc-01} tiene a diego y de él no sale ninguna arista. Desde diego se alcanzan esos 3 nodos, contando a diego. Por eso diego no llega a srv-archivos, y la prueba no es haber probado secuencias, sino que R no tiene salida.

**Desde soporte.** Se arma R de a un paso: se empieza con soporte y, mientras alguna arista salga de R, se agrega su destino.

| se agregan | por las aristas |
|---|---|
| soporte | (el origen) |
| pc-02, srv-archivos | soporte → pc-02, soporte → srv-archivos |
| diego, carla | pc-02 → diego, srv-archivos → carla |
| admins-dominio, pc-01 | diego → admins-dominio, carla → pc-01 |
| dc-01, bruno, eli | admins-dominio → dc-01, pc-01 → bruno, pc-01 → eli |
| ventas | bruno → ventas |

La arista carla → soporte, la de bruno → soporte y la de ventas → pc-01 llevan a nodos que ya están, y de dc-01 y de eli no sale nada. Ahora ninguna arista sale de R: desde soporte se alcanzan **11 nodos**. No se alcanza a ana, porque no le llega ninguna arista, ni a pc-viejo, que no tiene ninguna. Y como carla → soporte está en el archivo, se vuelve a soporte por soporte, srv-archivos, carla, soporte.

Fijate en lo que hace cada fila: mira todas las aristas que salen de lo que ya está. El conjunto se termina de armar cuando eso no agrega nada. Como cada fila agrega al menos un nodo y hay 13, no puede haber más de 13 filas.

**Seguí la tabla en el archivo.** Antes del chequeo, con tu copia de `aristas.csv`, poné un tilde en cada renglón cuyo origen esté en R y anotá al lado en qué fila de la tabla entró su destino, o «ya estaba». Después mirá los renglones que quedaron sin tilde: ¿de qué nodo sale cada uno y a cuál llega? Escribí por qué ninguno de ellos es una arista que sale de R.

> **Fuentes.** La definición de nodo alcanzable en un grafo dirigido, con un recorrido y, por lo tanto, un camino, es una adaptación de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.2, y que el conjunto de alcanzables incluye al origen, del mismo libro, [capítulo 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), introducción, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, con las palabras de Lógica 12. El conjunto sin salida y los dos casos son propios. La misma idea de alcanzar, como una secuencia de vértices adyacentes, está en colaboradores de Wikipedia, [Reachability](https://en.wikipedia.org/w/index.php?title=Reachability&oldid=1388564505), introducción, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El dominio, sus nombres y sus datos son ficticios.
