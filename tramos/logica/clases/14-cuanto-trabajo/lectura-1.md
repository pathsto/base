# Qué cuenta una búsqueda

En Lógica 13 la búsqueda en profundidad contestó a dónde se llega. Esta clase pregunta otra cosa: cuánto trabajo le cuesta llegar. No se mide en segundos, que dependen de la computadora, sino contando los pasos que da. Este bloque fija qué se cuenta y lo cuenta en un caso resuelto.

## Qué se cuenta

La búsqueda de Lógica 13 guarda el grafo como una **lista de adyacencia** (*adjacency list*), igual que en Lógica 11: para cada nodo, la lista de los destinos de sus aristas, en el orden de los renglones de `aristas.csv`. El largo de la lista de un nodo es su grado de salida.

```text
buscar(v):
    marcar v
    para cada arista v → w, en el orden de los renglones de aristas.csv:
        si w no está marcado:
            padre(w) ← v
            buscar(w)
```

Se cuentan dos cosas:

- **Llamadas**: cuántas veces empieza `buscar`.
- **Aristas miradas**: cuántas veces la línea «para cada arista» toma una arista y pregunta si su destino está marcado. Se cuenta también cuando el destino ya estaba marcado y la arista se salta: mirarla fue trabajo.

## Por qué cada arista se mira una sola vez

`buscar(v)` se llama solo si v no estaba marcado, y lo primero que hace es marcarlo. Entonces cada nodo alcanzable tiene **una llamada**, y los que no se alcanzan, ninguna. La lista de v se recorre una vez, entera, dentro de esa única llamada. Por eso:

- llamadas = cantidad de alcanzables desde el origen, contándolo;
- aristas miradas = suma de los grados de salida de los alcanzables.

Las aristas que salen de nodos no alcanzados no se miran nunca. El costo de buscar desde un origen depende de **lo que se alcanza**, no del tamaño del grafo entero.

## Un caso resuelto: desde ana

Caso ficticio, sobre los archivos de Lógica 11. Desde ana se alcanzan 12 nodos, todos menos pc-viejo. Esta es la lista de cada uno, en el orden en que la búsqueda los marca:

| orden | nodo | su lista | aristas miradas |
|---|---|---|---|
| 1 | ana | ventas | 1 |
| 2 | ventas | pc-01 | 1 |
| 3 | pc-01 | bruno, eli | 2 |
| 4 | bruno | ventas, soporte | 2 |
| 5 | soporte | pc-02, srv-archivos | 2 |
| 6 | pc-02 | diego | 1 |
| 7 | diego | admins-dominio | 1 |
| 8 | admins-dominio | dc-01 | 1 |
| 9 | dc-01 | (vacía) | 0 |
| 10 | srv-archivos | carla | 1 |
| 11 | carla | soporte, pc-01 | 2 |
| 12 | eli | (vacía) | 0 |

Son **12 llamadas** y **14 aristas miradas**. De las 14, 11 descubren un nodo y 3 se saltan: bruno → ventas, carla → soporte y carla → pc-01. Que dé justo 14, la cantidad de renglones de `aristas.csv`, pasa porque el único nodo que falta, pc-viejo, no tiene aristas.

**Desde diego** se alcanzan 3 nodos: diego, admins-dominio y dc-01. Sus listas tienen 1, 1 y 0 aristas: son **3 llamadas** y **2 aristas miradas**. La búsqueda desde diego no mira ninguno de los otros 12 renglones del archivo.

## Lo que el conteo no dice

El conteo dice cuántos pasos da la búsqueda sobre este grafo, no cuánto tarda. Dos computadoras distintas tardan distinto con los mismos 12 + 14 pasos. Lo que sí se puede comparar es cómo crece la cuenta cuando el grafo crece: eso lo hace el último bloque.

**Seguí el caso en el archivo.** Antes del chequeo, con tu copia de `aristas.csv`, poné al lado de cada renglón el número de orden del nodo de origen en la tabla de arriba. Contá cuántos renglones quedaron con número. Después hacé lo mismo para la búsqueda desde diego, con otra marca: ¿cuántos renglones tienen esa marca y de qué nodos salen? ¿Cuántos renglones del archivo no tienen ninguna marca de diego?

> **Fuentes.** Que la lista de un nodo se recorre en tiempo proporcional a su grado, y que la búsqueda recorre la lista de cada nodo marcado una sola vez, es una adaptación de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.4, «Adjacency Lists», y §5.5, «Analysis», [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, cuentas exactas en lugar de cotas y el caso del dominio, que es propio. El pseudocódigo es el de Lógica 13. El dominio, sus nombres y sus datos son ficticios.
