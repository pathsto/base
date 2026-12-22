**Ayuda permitida:** sin ayuda externa. Usá papel, esta consigna y los archivos de Lógica 11 a 14. En los dos primeros bloques, las fuentes indicadas son parte de la consigna desde el inicio. Al cerrar el tercero podés consultar la documentación de Python. Antes de abrir la resolución o correr un programa, anotá qué esperás ver.

# Demostrar que la búsqueda funciona

Escribí cada demostración con frases completas y numerá los pasos. Cuando un paso use el pseudocódigo, citá la línea. Conservá los intentos aunque los corrijas.

## Las demostraciones de Erickson (35 min)

Abrí el [capítulo 5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf) del libro *Algorithms* de Jeff Erickson, que tiene licencia CC BY 4.0, en §5.5, «Whatever-First Search». Usá el PDF de la carpeta `book/`: los apuntes del mismo autor tienen otra licencia.

1. Buscá el lema que sigue al algoritmo con pares. ¿Qué dos de las tres afirmaciones de la clase junta? ¿Cuál de las tres no aparece en el lema, y dónde la trata Erickson?
2. La primera parte de la demostración prueba que se marca todo alcanzable **por inducción en la distancia** desde el origen. Erickson toma un camino «with the minimum number of edges». ¿Para qué necesita que sea el más corto? La demostración del tercer bloque, por contradicción, acepta cualquier recorrido: ¿qué cumple ahí el papel de la hipótesis inductiva?
3. En esa misma parte, Erickson escribe que el algoritmo mete el par (u, v) en la bolsa y «must later take (u, v) out of the bag». ¿Cuál de las tres afirmaciones de la clase está usando sin decirlo? Compará con el paso 4 de la demostración del tercer bloque.
4. La segunda parte va «by induction on the order in which vertices are marked». Compará con el segundo bloque: ¿qué paso de la clase coincide con «The parent of v must be marked before v is marked»? Erickson concluye que las aristas de los padres forman un árbol contando aristas. ¿Dónde demuestra la clase que la subida no repite nodos?
5. Hacé a mano, sobre el dominio, la versión con pares de Erickson desde ana, con una **pila** como bolsa: se saca el último par que entró, y los pares de cada nodo se meten en el orden de sus renglones en `aristas.csv`. Empezá con (ninguno, ana). En una tabla, anotá en cada vuelta qué par sale, si se marca o se descarta, y qué pares entran. ¿Cuántos pares entran en total? ¿Qué nodos entran más de una vez y con qué par queda fijado su padre? ¿Coinciden los padres con los de la búsqueda recursiva desde ana?
6. Abrí el ejercicio 9 (página impresa 209, página 23 del PDF) de los profesores Epprich y Goodstein, que marcan un nodo **antes** de meterlo en la bolsa. No resuelvas el ejercicio entero. Decidí qué cambia en cada una de las tres demostraciones de la clase: ¿cuántas veces puede entrar un nodo? ¿Qué hay que agregar al paso 4 del tercer bloque, si ahora un nodo marcado puede no haber mirado todavía su lista?

**Para retomar**, guardá la tabla del punto 5 y tus respuestas. Al volver, explicá sin mirar por qué la versión con pila mete 15 pares desde ana y marca solo 12 nodos.

## La alcanzabilidad en *Algorithms* y el buen orden (25 min)

Abrí *Algorithms*, de Sedgewick y Wayne, en [§4.2](https://algs4.cs.princeton.edu/42digraph/) y en [§4.1](https://algs4.cs.princeton.edu/41graph/). No tiene licencia abierta: se lee en su página y no se copia.

1. En §4.2, «Reachability in digraphs», el problema *Single-source reachability* pide dos cosas. ¿Cuáles? ¿Qué demostración de la clase respalda cada una? Si la búsqueda solo cumpliera la del segundo bloque, ¿qué podrías contestar y qué no?
2. Un poco más abajo, *Single-source shortest directed paths* usa otro programa. ¿Cuál? Relacionalo con el caso B del tercer bloque.
3. En §4.1, buscá la proposición sobre DFS que dice qué vértices marca, cuánto tarda y qué camino da. Está escrita para grafos no dirigidos y la página no trae la demostración. ¿Qué partes demostraste en Lógica 14 y en esta clase para grafos dirigidos?
4. En §4.2, buscá el algoritmo *Mark-and-sweep* de la recolección de memoria. Libera los objetos que quedan sin marcar. ¿Cuál de las tres demostraciones asegura que no libera un objeto que todavía se usa? ¿Qué pasaría con una búsqueda que deja de buscar antes de recorrer todas las listas?
5. Abrí de colaboradores de Wikipedia [Principio de buena ordenación](https://es.wikipedia.org/w/index.php?title=Principio_de_buena_ordenaci%C3%B3n&oldid=154065808), en castellano, sección «Enunciado». En la demostración del tercer bloque, ¿cuál es el conjunto de números naturales que no es vacío, por qué no lo es, y cuál es su mínimo?

**Para retomar**, guardá tu respuesta al punto 4. Al volver, decí sin mirar qué demostración necesita un recolector de memoria y por qué.

## Comprobar los certificados en el dominio (56 min)

Trabajá en la carpeta donde guardaste `nodos.csv`, `aristas.csv` y `camino.py`. Si no los tenés, copialos otra vez de las prácticas de Lógica 11 y Lógica 12.

Una búsqueda deja dos certificados (*certificates*), dos pruebas que se pueden revisar sin repetirla: el camino de los padres para cada marcado, que respalda el segundo bloque, y que ninguna arista sale de los marcados, que respalda el tercero. Guardá este programa como `verificar.py`. Hace la búsqueda de la clase desde cada origen y revisa los dos certificados. Escribe una línea por origen. Si le das un solo origen, escribe además cada camino de los padres y las aristas que salen de los marcados.

```python
import csv
import sys

with open("nodos.csv", encoding="utf-8") as archivo:
    nodos = [fila["id"] for fila in csv.DictReader(archivo)]
salen = {n: [] for n in nodos}
aristas = set()
with open("aristas.csv", encoding="utf-8") as archivo:
    for fila in csv.DictReader(archivo):
        u, z = fila["origen"], fila["destino"]
        salen[u].append(z)
        aristas.add((u, z))

def buscar(v, padre, origen):
    for w in salen[v]:
        if w not in padre:
            padre[w] = v
            buscar(w, padre, origen)

def subir(v, padre):
    lista = [v]
    while padre[lista[-1]] is not None and len(lista) <= len(nodos):
        lista.append(padre[lista[-1]])
    return lista[::-1]

origenes = sys.argv[1:] or nodos
for origen in origenes:
    padre = {origen: None}
    buscar(origen, padre, origen)
    revisados = validos = 0
    for v in padre:
        if v == origen:
            continue
        lista = subir(v, padre)
        revisados += 1
        pasos = all((a, b) in aristas for a, b in zip(lista, lista[1:]))
        if lista[0] == origen and pasos and len(set(lista)) == len(lista):
            validos += 1
    afuera = [(u, z) for u in padre for z in salen[u] if z not in padre]
    print(f"{origen}: {len(padre)} marcados · caminos válidos: {validos} de {revisados} · aristas que salen de los marcados: {len(afuera)}")
    if len(origenes) == 1:
        for v in padre:
            print("  ", " ".join(subir(v, padre)))
        for u, z in afuera:
            print("   sale:", u, "->", z)
```

Como en `alcanzables.py`, el diccionario `padre` hace de lista de marcados: un nodo está marcado si tiene una entrada. Python es gratuito. Si no podés instalarlo, anotá que trabajás a mano. En el punto 2 trazá ana, diego y pc-viejo y usá las cuentas de Lógica 14 para el total. En el 3 reconstruí los tres caminos pedidos y revisá aristas y repeticiones. Simulá el 4 desde ana y el 5 desde ana y pc-viejo. En el 6 rehacé la traza desde ana con la arista nueva y compará largos. Conservá las predicciones y cotejá con la resolución.

1. **Leé el programa.** Señalá qué renglones arman el camino de los padres, cuáles revisan que cada paso sea una arista, cuál revisa que no se repitan nodos y cuál cuenta las aristas que salen. ¿Para qué sirve la condición `len(lista) <= len(nodos)` en `subir`, si la demostración del segundo bloque dice que la subida siempre llega al origen?
2. **Los 13 orígenes.** Antes de correrlo, anotá qué esperás para ana, diego y pc-viejo: marcados, caminos revisados y aristas que salen. Calculá también cuántos caminos va a revisar en total. Después corré `python3 verificar.py`. ¿Qué demuestran los 13 renglones sobre la búsqueda en otro grafo? ¿Qué demuestran las tres demostraciones de la clase?
3. **Tres caminos con `camino.py`.** Corré `python3 verificar.py soporte`, `python3 verificar.py carla` y `python3 verificar.py bruno`. Tomá de soporte el camino hasta eli, de carla el camino hasta ventas y de bruno el camino hasta dc-01, y pasalos por `camino.py`. Leé el veredicto que imprime, no el código de salida.
4. **Un error en los padres.** Hacé una copia, `padre_mal.py`, y cambiá el renglón `padre[w] = v` por `padre[w] = origen`. Antes de correrla, anotá qué control va a fallar desde ana, cuál no, y qué paso de qué demostración rompe el cambio. Después corré `python3 padre_mal.py`.
5. **Un error en las listas.** Hacé otra copia, `lista_corta.py`, y cambiá `for w in salen[v]:` por `for w in salen[v][:-1]:`, que deja afuera el último renglón de cada lista. Antes de correrla, anotá qué esperás desde ana y desde pc-viejo. Después corré `python3 lista_corta.py`. ¿Por qué algunos orígenes no muestran el error? ¿Qué paso de qué demostración falla?
6. **Un grafo nuevo.** En una copia de la carpeta, agregá al final de `aristas.csv` el renglón `ana,soporte,miembro_de`. Antes de correr nada, anotá qué marcados, caminos y aristas que salen esperás desde ana. Corré `python3 verificar.py ana` y pasá por `camino.py` el camino de los padres hasta dc-01. ¿Es el más corto? ¿Encontraste algún certificado que falle?

**Para retomar**, guardá `verificar.py`, las dos copias con errores y las salidas. Al volver, decí sin mirar qué control detecta un error en los padres y cuál uno en las listas.

## Un dictamen sobre una búsqueda con corte (50 min)

Caso ficticio. Un equipo que revisa caminos de ataque hacia dc-01 modificó la búsqueda para que fuera más rápida: apenas marca dc-01, deja de buscar y vuelve sin mirar más aristas. Escribió este informe.

- (i) «Corrimos la búsqueda nueva desde los 13 orígenes. En todos los que llegan a dc-01, el camino de los padres hasta dc-01 pasó por `camino.py`. Entonces los caminos que da son válidos.»
- (ii) «La búsqueda nueva marca cada nodo a lo sumo una vez y hace a lo sumo el mismo trabajo que la original en llamadas y aristas examinadas. Por eso termina.»
- (iii) «Desde ana quedaron sin marcar carla, eli, srv-archivos y pc-viejo. Esos cuatro no son alcanzables desde ana, así que no hace falta revisar sus permisos en un ataque que empieza en ana.»
- (iv) «Como funcionó en los 13 orígenes, la búsqueda nueva está demostrada.»

Redactá un dictamen. Para cada afirmación, decidí si la conclusión es verdadera y si la razón que da la sostiene. Para la búsqueda nueva, decí qué demostración de la clase sigue valiendo tal como está y en qué paso falla la que no. Sostené cada decisión con renglones de `aristas.csv` o con salidas de tus programas. Cerrá con lo que tu dictamen no demuestra sobre el dominio. Para (ii), armá una tabla desde ana, diego y eli. Compará llamadas y aristas examinadas con y sin corte. Explicá cuándo se ahorra trabajo y si tu argumento vale para cualquier grafo dirigido finito.

**Para retomar**, guardá el dictamen y las predicciones de los cuatro bloques. Transcribí tus resultados en la entrega de práctica. Después de comparar con la resolución, marcá la primera diferencia y rehacé ese razonamiento. Si todo coincide, escribí la demostración de terminación para la versión con pila del primer bloque, contando pares en lugar de llamadas.

> **Fuentes de los cuatro bloques.** El primero usa Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), capítulo 5, §5.5, el lema y su demostración, y el ejercicio de Epprich y Goodstein, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); se citan frases cortas en inglés y se pide comparar, no se traduce la demostración. El segundo remite a Robert Sedgewick y Kevin Wayne, *Algorithms*, 4.ª ed., [§4.1](https://algs4.cs.princeton.edu/41graph/) y [§4.2](https://algs4.cs.princeton.edu/42digraph/), sin licencia abierta: solo se enlaza. El principio del buen orden es de colaboradores de Wikipedia, [Principio de buena ordenación](https://es.wikipedia.org/w/index.php?title=Principio_de_buena_ordenaci%C3%B3n&oldid=154065808), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El dominio, los archivos, el programa y el informe son propios y ficticios.
