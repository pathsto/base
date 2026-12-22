**Ayuda permitida:** sin ayuda en el primer intento de cada bloque, con papel, esta consigna y los archivos de Lógica 11 y Lógica 12. Al cerrar cada bloque, documentación: las secciones de Erickson, de *Algorithms* y de Wikipedia que se indican, y la documentación de Python para el programa del tercer bloque. Antes de abrir la resolución o correr un programa, anotá qué esperás ver.

# Buscar en el dominio de prueba

Antes de seguir una arista, buscá su renglón en `aristas.csv`. Conservá los intentos aunque los corrijas.

## La búsqueda en el libro de Erickson (35 min)

Abrí el libro *Algorithms* de Jeff Erickson, que tiene licencia CC BY 4.0, en dos capítulos: el [capítulo 5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf) y el [capítulo 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf). Usá los PDF de la carpeta `book/`: los apuntes del mismo autor tienen otra licencia.

1. En §5.2, buscá el párrafo de los grafos dirigidos. ¿Cómo define Erickson que un vértice es alcanzable desde otro? Entre paréntesis dice que si hay un recorrido dirigido, también hay un camino dirigido: ¿qué resultado de Lógica 12 lo justifica?
2. En la introducción del capítulo 6 hay dos versiones de DFS. ¿En qué se diferencian? ¿Cuál es la de la lectura 2? ¿Qué es reach(v) y qué dice sobre v?
3. En §5.5, la búsqueda genérica guarda candidatos en una «bolsa» (*bag*) y **marca al sacar** de la bolsa, no al descubrir. Tomá este grafo propio, con nodos 1 a 4 y aristas 1 → 2, 1 → 3, 2 → 3, 3 → 1 y 3 → 4. Con la versión con padres de §5.5, usá una pila como bolsa: se saca lo último que entró, y las aristas de cada nodo se ponen en el orden en que las escribimos. Empezá con el par (ninguno, 1). En una tabla, anotá en cada vuelta qué par se saca, si se marca o se descarta, y cómo queda la bolsa. ¿En qué orden se marcan los nodos? ¿Cuántas veces entra 3 en la bolsa? ¿Cuántos pares entran en total?
4. Hacé la misma búsqueda en el mismo grafo con la búsqueda recursiva de la lectura 2, desde 1. ¿Coincide el orden de marcado con el de la pila? ¿Y el conjunto de marcados?
5. En §5.6, Erickson dice qué pasa si la bolsa es una cola: se saca lo primero que entró. Repetí la búsqueda del punto 3 con una cola. ¿Qué cambia y qué no?

**Para retomar**, guardá las tres tablas. Al volver, explicá sin mirar por qué, en la versión de §5.5, un nodo puede entrar varias veces en la bolsa y marcarse una sola.

## Las palabras de *Algorithms* y de Wikipedia (20 min)

Abrí *Algorithms*, de Sedgewick y Wayne, en [§4.2](https://algs4.cs.princeton.edu/42digraph/). No tiene licencia abierta: se lee en su página y no se copia.

1. Buscá la definición de *reachable*. ¿Qué palabra usa para la secuencia que lo justifica, y qué significa esa palabra en ese libro? Usá la tabla de palabras que armaste en Lógica 12.
2. Con las definiciones de esta clase, de Erickson y de *Algorithms*, ¿puede pasar que un nodo sea alcanzable para uno de los tres y no para otro? Justificalo con el teorema de Lógica 12.
3. Buscá el problema *Single-source reachability*. ¿Qué pide además de responder sí o no? ¿Qué parte de la búsqueda de la lectura 2 sirve para eso?
4. Abrí de colaboradores de Wikipedia [Búsqueda en profundidad](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_en_profundidad&oldid=167680009), en castellano, sección «Ejemplo». ¿Qué le pasa a la búsqueda del ejemplo si no recuerda los nodos visitados? Compará con tu respuesta a la decisión del chequeo 2.

**Para retomar**, guardá tu respuesta al punto 2. Al volver, decí sin mirar por qué las tres definiciones de alcanzable coinciden.

## Trazas y un programa en el dominio (63 min)

Trabajá en la carpeta donde guardaste `nodos.csv`, `aristas.csv` y `camino.py`. Si no los tenés, copialos otra vez de las prácticas de Lógica 11 y Lógica 12.

1. **La traza completa.** Terminá la traza de la lectura 2 desde ana, en una tabla con cuatro columnas: orden, nodo que se marca, padre y aristas saltadas. Contá los nodos marcados y las aristas miradas.

Guardá este programa como `alcanzables.py` en la misma carpeta. Hace la búsqueda de la lectura 2 desde el nodo que le das, en el orden de los renglones de `aristas.csv`. Escribe cada nodo cuando lo marca, con su padre, y al final cuenta los alcanzables, con el origen, y lista los que no lo son. Con `--invertido`, sigue las flechas al revés.

```python
import csv
import sys

with open("nodos.csv", encoding="utf-8") as archivo:
    nodos = [fila["id"] for fila in csv.DictReader(archivo)]
salen = {n: [] for n in nodos}
with open("aristas.csv", encoding="utf-8") as archivo:
    for fila in csv.DictReader(archivo):
        u, z = fila["origen"], fila["destino"]
        if "--invertido" in sys.argv:
            u, z = z, u
        salen[u].append(z)

origen = sys.argv[1] if len(sys.argv) > 1 else ""
if origen not in salen:
    sys.exit("Escribí un nodo de nodos.csv: python3 alcanzables.py ana")

padre = {origen: None}

def buscar(v):
    print("marco", v, "padre:", padre[v])
    for w in salen[v]:
        if w not in padre:
            padre[w] = v
            buscar(w)

buscar(origen)
print("alcanzables, contando el origen:", len(padre))
print("no alcanzables:", ", ".join(n for n in nodos if n not in padre) or "ninguno")
```

Se usa así: `python3 alcanzables.py ana`. El diccionario `padre` hace de lista de marcados: un nodo está marcado si ya tiene una entrada. Python es gratuito. Si no podés instalarlo, hacé cada búsqueda a mano, cotejá con la resolución y anotá que no corriste el programa.

2. **Predecir y comprobar.** Antes de correr el programa desde ana, escribí qué renglones esperás, en orden. Correlo y compará renglón por renglón con tu traza.
3. **Cuatro orígenes.** Sin correrlo, escribí cuántos alcanzables va a contar desde soporte, desde diego, desde dc-01 y desde pc-viejo. Después correlo y explicá cada diferencia.
4. **El camino de los padres.** Con la salida desde ana, armá el camino de ana a dc-01 subiendo de padre en padre. Pasalo por `camino.py`. Leé el veredicto que imprime, no el código de salida: `camino.py` termina bien también cuando rechaza una secuencia.
5. **Quiénes llegan.** Predecí y después corré `python3 alcanzables.py dc-01 --invertido` y `python3 alcanzables.py ana --invertido`. En la salida invertida, ¿qué quiere decir «padre»? Armá con ella un camino de ana a dc-01 y compará con el del paso 4.
6. **Sin marcas.** Hacé una copia del programa, `sin_marcas.py`, y cambiá el renglón `if w not in padre:` por `if True:`. Así la búsqueda sigue todas las aristas, aunque el destino ya esté marcado. Antes de correrla, anotá qué esperás desde diego y desde ana. Después corré `python3 sin_marcas.py diego` y `python3 sin_marcas.py ana`. Explicá por qué desde un origen termina y desde el otro no, y qué quiere decir el error del final.
7. **A mano, con cola.** Hacé a mano la búsqueda desde ana con una cola, como en el punto 5 del primer bloque, marcando al sacar. Escribí el orden de marcado. ¿Marca los mismos nodos que `alcanzables.py`?

**Para retomar**, guardá los programas, la traza, la lista de quiénes llegan a dc-01 y la salida de los pasos 6 y 7. Al volver, decí sin mirar por qué `sin_marcas.py` termina desde diego.

## Un dictamen sobre el informe de alcanzables (45 min)

Caso ficticio. Un equipo revisó el grafo del dominio de prueba y escribió este informe.

- (i) «Desde diego se llega a 2 nodos, admins-dominio y dc-01. Ningún usuario llega a menos nodos, así que diego es la cuenta menos peligrosa del dominio.»
- (ii) «Probamos ana, ventas, pc-01, eli, y de eli no sale ninguna arista: el recorrido se corta antes de llegar a pc-viejo. Con eso queda demostrado que pc-viejo no es alcanzable desde ana.»
- (iii) «Desde soporte se llega a bruno y desde bruno se llega a soporte. Por eso, en este grafo, alcanzar es una relación simétrica.»
- (iv) «Nuestra búsqueda no marca los nodos, para ahorrar memoria. Como el grafo tiene solo 13 nodos, igual termina.»
- (v) «Para saber quiénes pueden llegar a pc-01, buscamos desde pc-01 y marcó 11 nodos. Son los 11 que llegan a pc-01.»

Redactá un dictamen. Para cada afirmación, decidí si la conclusión es verdadera y si la razón que da la sostiene, con renglones de `aristas.csv` y salidas de `alcanzables.py` a la vista. Cerrá con lo que tus búsquedas no demuestran sobre el dominio.

**Para retomar**, guardá el dictamen y las predicciones de los cuatro bloques. Transcribí tus resultados en la entrega de práctica. Después de comparar con la resolución, marcá la primera diferencia y rehacé ese razonamiento. Si todo coincide, cambiá en una copia de `aristas.csv` el orden de los dos renglones de soporte, corré `python3 alcanzables.py ana` y decidí qué cambió en la salida y qué no.

> **Fuentes de los cuatro bloques.** El primero remite a Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/), 1.ª edición, junio de 2019, [capítulo 5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.2, §5.5 y §5.6, y [capítulo 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), introducción, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); el grafo de cuatro nodos es propio. El segundo, a Robert Sedgewick y Kevin Wayne, [Algorithms, §4.2](https://algs4.cs.princeton.edu/42digraph/), sin licencia abierta, que solo se enlaza: no se copian sus definiciones ni su código; y a colaboradores de Wikipedia, [Búsqueda en profundidad](https://es.wikipedia.org/w/index.php?title=B%C3%BAsqueda_en_profundidad&oldid=167680009), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El dominio, los archivos, los programas y el informe son propios y ficticios.
