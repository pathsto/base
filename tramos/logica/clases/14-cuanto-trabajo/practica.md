**Ayuda permitida:** sin ayuda en el primer intento de cada bloque, con papel, esta consigna y los archivos de Lógica 11 a Lógica 13. Al cerrar cada bloque, documentación: las secciones de Erickson, de Mathematics for Computer Science y de Wikipedia que se indican, y la documentación de Python para el programa del tercer bloque. Antes de abrir la resolución o correr un programa, anotá qué esperás ver.

# Contar el trabajo de la búsqueda

Antes de contar una arista, buscá su renglón en `aristas.csv`. Conservá los intentos aunque los corrijas.

## Listas y matriz en el libro de Erickson (35 min)

Abrí el [capítulo 5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf) del libro *Algorithms* de Jeff Erickson, que tiene licencia CC BY 4.0, y el [capítulo 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf). Usá los PDF de la carpeta `book/`: los apuntes del mismo autor tienen otra licencia.

1. En §5.4, «Adjacency Lists», ¿en qué lista guarda Erickson cada arista de un grafo dirigido? Anotá el largo de la lista de cada nodo del dominio y sumalos. ¿Qué número de Lógica 11 te da?
2. En «Adjacency Matrices», buscá la frase sobre cuánto espacio ocupa la matriz «regardless of how many edges the graph actually has». Armá a mano la matriz del dominio, con las filas y las columnas en el orden de `nodos.csv` y el origen en la fila. ¿Cuántas casillas tienen un 1 y cuántas un 0? ¿Qué filas tienen solo ceros? ¿Qué columnas?
3. En la tabla 5.1, buscá las filas «List v's (out-)neighbors» y «Space». Para las listas, Erickson escribe 1 + deg(v), no solo deg(v). ¿Qué cuenta ese 1? Usá el caso de dc-01 en la búsqueda desde ana.
4. En §5.5, «Analysis», Erickson dice cuántas veces se ejecuta el bucle marcado (†) y cuánto cuesta la búsqueda si el grafo está en una matriz. ¿A cuál de las cuentas de la clase corresponde el bucle (†)? Erickson escribe una cota con V², y en la lectura 2 desde ana dio 12 · 13. ¿Por qué no coinciden, y por qué no se contradicen?
5. En §5.6, «Disconnected Graphs», está *WFSAll*, y en la figura 6.2 del capítulo 6, *DFSAll*. ¿Qué dice Erickson de cuántas veces marca cada nodo y mete cada arista en la bolsa? Leé el párrafo que sigue a la figura 6.2 sobre cuántos «components» puede encontrar en un grafo dirigido. En el dominio, recorriendo `nodos.csv` en orden, ¿en qué nodos empieza una búsqueda? ¿Y si lo recorrieras de abajo hacia arriba?

**Para retomar**, guardá la matriz y tus respuestas. Al volver, explicá sin mirar por qué la búsqueda desde ana mira 156 casillas con matriz y 14 aristas con listas.

## La notación O en Mathematics for Computer Science y en Wikipedia (25 min)

Abrí *Mathematics for Computer Science*, de Lehman, Leighton y Meyer, en la [revisión del 18 de mayo de 2015](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), §13.7, p. 528. Tiene licencia CC BY-NC-SA 3.0: se lee en el PDF y no se copia.

1. En §13.7.2, la definición 13.7.9 da O con una constante c y un umbral x₀. ¿Qué papel cumple cada uno? En la proposición 13.7.10, ¿qué c y qué x₀ eligen? Con tus palabras, mostrá con c y n₀ explícitos que la cuenta con listas desde el nodo 1 de la cadena, 2n − 1, es O(n), y que la cuenta con listas desde el nodo 1 del grafo todos con todos, n + n(n − 1), es O(n²).
2. Mostrá que n² no es O(n): para cualquier c y cualquier n₀ que alguien proponga, encontrá un n ≥ n₀ con n² > c · n.
3. En §13.7.4, «Constant Confusion», leé el falso teorema 13.7.14 y su falsa demostración. ¿Dónde está el error? Relacionalo con el razonamiento que el video deja planteado, un bucle de n vueltas por el costo de lo de adentro, y con las búsquedas separadas en la cadena, que suman n(n + 1)/2 llamadas.
4. Abrí de colaboradores de Wikipedia [Cota superior asintótica](https://es.wikipedia.org/w/index.php?title=Cota_superior_asint%C3%B3tica&oldid=172484064), en castellano, sección «Ejemplos». Comprobá con x = 3 y con x = 4 el umbral que da para x + 10 ≤ x². Después mostrá que x + 10 también es O(x), con un c y un x₀ que elijas. ¿Qué dice eso de una cota O que es cierta pero no ajustada?

**Para retomar**, guardá tu respuesta al punto 3. Al volver, decí sin mirar qué tienen que cumplir c y n₀.

## Contar en el dominio y en dos grafos de prueba (59 min)

Trabajá en la carpeta donde guardaste `nodos.csv` y `aristas.csv`. Si no los tenés, copialos otra vez de la práctica de Lógica 11.

Guardá este programa como `costo.py` en esa carpeta. Hace la búsqueda de la lectura 1 con listas y la de la lectura 2 con matriz, y cuenta llamadas, aristas miradas y casillas miradas. Con `--todo` hace el barrido total de la lectura 3. Con `--cadena n` o `--completo n` usa, en lugar de los archivos, la cadena o el grafo todos con todos de n nodos.

```python
import csv
import sys

sys.setrecursionlimit(5000)
args = sys.argv[1:]
if args[:1] == ["--cadena"] or args[:1] == ["--completo"]:
    n = int(args[1])
    nodos = [str(k) for k in range(1, n + 1)]
    if args[0] == "--cadena":
        aristas = [(str(k), str(k + 1)) for k in range(1, n)]
    else:
        aristas = [(u, z) for u in nodos for z in nodos if u != z]
    args = args[2:]
else:
    with open("nodos.csv", encoding="utf-8") as archivo:
        nodos = [fila["id"] for fila in csv.DictReader(archivo)]
    with open("aristas.csv", encoding="utf-8") as archivo:
        aristas = [(fila["origen"], fila["destino"]) for fila in csv.DictReader(archivo)]

salen = {v: [] for v in nodos}
matriz = {u: {z: 0 for z in nodos} for u in nodos}
for u, z in aristas:
    salen[u].append(z)
    matriz[u][z] = 1

cuenta = {"llamadas": 0, "aristas": 0, "casillas": 0}
con_l, con_m = set(), set()

def buscar_listas(v):
    con_l.add(v)
    cuenta["llamadas"] += 1
    for w in salen[v]:
        cuenta["aristas"] += 1
        if w not in con_l:
            buscar_listas(w)

def buscar_matriz(v):
    con_m.add(v)
    for w in nodos:
        cuenta["casillas"] += 1
        if matriz[v][w] == 1 and w not in con_m:
            buscar_matriz(w)

if args == ["--todo"]:
    empiezan = []
    for v in nodos:
        if v not in con_l:
            empiezan.append(v)
            buscar_listas(v)
        if v not in con_m:
            buscar_matriz(v)
    print("barrido total: el bucle revisa", len(nodos), "nodos y empieza en", ", ".join(empiezan))
elif len(args) == 1 and args[0] in salen:
    buscar_listas(args[0])
    buscar_matriz(args[0])
    print("búsqueda desde", args[0])
else:
    sys.exit("Uso: python3 costo.py ana, o --todo, o --cadena 10 1, o --completo 10 1")
print("con listas: llamadas", cuenta["llamadas"], "· aristas miradas", cuenta["aristas"])
print("con matriz: llamadas", len(con_m), "· casillas miradas", cuenta["casillas"])
```

Se usa así: `python3 costo.py ana`, `python3 costo.py --todo` o `python3 costo.py --cadena 100 1`. Los conjuntos `con_l` y `con_m` son los marcados de cada búsqueda. Python limita cuántas llamadas pueden estar abiertas a la vez, como viste con `sin_marcas.py`: el renglón de `setrecursionlimit` sube ese límite para la cadena de 1000 nodos, que abre 1000. Python es gratuito. Si no podés instalarlo, hacé cada cuenta a mano, cotejá con la resolución y anotá que no corriste el programa.

1. **Desde ana.** Antes de correrlo, escribí los cuatro números que esperás. Correlo y compará con las tablas de las lecturas 1 y 2.
2. **Cuatro orígenes.** Sin correrlo, escribí las cuentas desde soporte, desde diego, desde dc-01 y desde pc-viejo, con listas y con matriz. Después correlo y explicá cada diferencia.
3. **El barrido total.** Predecí en qué nodos empieza y las cuatro cuentas de `python3 costo.py --todo`. Correlo. Después hacé una copia de la carpeta, dejá el encabezado de `nodos.csv` y poné los 13 renglones en el orden inverso. Predecí de nuevo, correlo en la copia y decidí qué cambió y qué no.
4. **Un renglón repetido.** En otra copia, agregá al final de `aristas.csv` el renglón `soporte,pc-02,admin_de`, que ya está. Predecí las cuentas desde ana con listas y con matriz, correlo y explicá por qué una cambia y la otra no.
5. **Trece búsquedas separadas.** Corré el programa desde cada uno de los 13 nodos y sumá las llamadas, las aristas miradas y las casillas. Compará con el barrido total del punto 3. ¿Qué pregunta contesta cada uno?
6. **Dos grafos de prueba.** Armá una tabla con n = 10, 100 y 1000 para tres búsquedas: la cadena desde el nodo 1, la cadena desde el nodo n y el grafo todos con todos desde el nodo 1, cada una con listas y con matriz. Llená primero la tabla con tus predicciones; después corré, por ejemplo, `python3 costo.py --cadena 1000 1000` y `python3 costo.py --completo 100 1`, y marcá cada diferencia.
7. **Un gráfico a mano.** Con n = 5, 10, 15 y 20, dibujá en papel las aristas miradas con listas desde el nodo 1 en la cadena y en el grafo todos con todos, y las casillas con matriz. Escribí cada cuenta como O de algo, con c y n₀.

**Para retomar**, guardá el programa, las tablas y el gráfico. Al volver, decí sin mirar por qué el barrido total del dominio hace 13 llamadas y no 13 por búsqueda.

## Un dictamen sobre el informe de costos (45 min)

Caso ficticio. Un equipo midió el trabajo de la búsqueda sobre el grafo del dominio de prueba y escribió este informe.

- (i) «Desde dc-01 la búsqueda terminó al instante: 1 llamada y 0 aristas. Eso prueba que la búsqueda es lineal.»
- (ii) «Para saber a dónde llega cada uno de los 13 nodos corrimos el barrido total: 13 llamadas y 14 aristas. Con eso ya tenemos los alcanzables de cada nodo.»
- (iii) «Desde ana, con matriz miró 156 casillas y con listas 14 aristas. Por lo tanto, la búsqueda con matriz es unas 11 veces más lenta que con listas en cualquier grafo.»
- (iv) «El barrido total da 13 vueltas y en cada una puede haber una búsqueda que mire las 14 aristas. Así que el barrido mira 13 · 14 = 182 aristas y es cuadrático.»
- (v) «Con `time` medimos 0,02 segundos desde ana en nuestra computadora. Un dominio real de 13 000 nodos tiene mil veces más nodos, así que va a tardar 20 segundos.»

Redactá un dictamen. Para cada afirmación, decidí si la conclusión es verdadera y si la razón que da la sostiene, con renglones de `aristas.csv` y salidas de `costo.py` a la vista. Cerrá con lo que tus cuentas no demuestran sobre el tiempo y sobre el dominio.

**Para retomar**, guardá el dictamen y las predicciones de los cuatro bloques. Transcribí tus resultados en la entrega de práctica. Después de comparar con la resolución, marcá la primera diferencia y rehacé ese razonamiento. Si todo coincide, en una copia de `costo.py` agregá a la cadena la arista del nodo n al nodo 1, predecí las cuentas de `--cadena 100 100` y comprobalas.

> **Fuentes de los cuatro bloques.** El primero remite a Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/), 1.ª edición, junio de 2019, [capítulo 5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.4, tabla 5.1, §5.5 y §5.6, y [capítulo 6](https://jeffe.cs.illinois.edu/teaching/algorithms/book/06-dfs.pdf), figura 6.2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). El segundo, a Eric Lehman, F. Thomson Leighton y Albert R. Meyer, [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), revisión del 18 de mayo de 2015, §13.7.2 y §13.7.4, [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/), que solo se enlaza: no se copian sus definiciones, sus proposiciones ni sus demostraciones; y a colaboradores de Wikipedia, [Cota superior asintótica](https://es.wikipedia.org/w/index.php?title=Cota_superior_asint%C3%B3tica&oldid=172484064), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El dominio, los archivos, los grafos de prueba, el programa y el informe son propios y ficticios.
