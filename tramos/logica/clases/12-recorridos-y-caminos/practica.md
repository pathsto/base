**Ayuda permitida:** sin ayuda en el primer intento de cada bloque, con papel, esta consigna y los archivos de Lógica 11. Al cerrar cada bloque, documentación: las secciones de *Mathematics for Computer Science* y de Wikipedia que se indican, y la documentación de Python para el programa del tercer bloque. Antes de abrir una solución, la resolución o correr el programa, anotá qué esperás ver.

# Caminos en el dominio de prueba

Antes de escribir un paso, buscá su renglón en `aristas.csv`. Conservá los intentos aunque los corrijas.

## Recorridos y caminos en Mathematics for Computer Science (35 min)

Abrí [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), de Lehman, Leighton y Meyer, en §9.2. Tené a mano tu lista de aristas de la figura 9.1 de la clase anterior.

1. Leé la definición 9.2.1 y el párrafo que la sigue. ¿Cómo escribe el libro un recorrido, formalmente, y por qué dice que alcanza con la secuencia de nodos?
2. Más abajo, el libro da una lista de ejemplos sobre la figura 9.1. Tapala. Con tus aristas de la figura, clasificá estas secuencias como camino, recorrido que no es camino, ciclo, recorrido cerrado que no es ciclo, o ninguna de esas, y da el largo de cada una: a, d, c; a, b, c, b, c; b, c, b, d, c, b; c, b, d, c; a, d, c, a. Después destapá la lista y buscá, para cada clase que usaste, un ejemplo del libro de la misma clase.
3. Leé el lema 9.2.2 y el teorema 9.2.3 con su demostración. Marcá el renglón donde el libro elige el recorrido más corto y decí qué principio usa para asegurar que existe. Compará la demostración con la tuya del chequeo 2: ¿qué nombre le da el libro a cada tramo?
4. Leé la definición 9.2.4. En la figura 9.1, calculá la distancia de a a c y la de c a a. ¿Qué te dice el resultado sobre la distancia en un grafo dirigido?
5. **Problema 9.7, parte (a)** (*Homework Problems*). Resolvelo en tu hoja con las definiciones de §9.2. El libro no publica soluciones: anotá cómo comprobaste tu respuesta.

**Para retomar**, guardá tu clasificación de las cinco secuencias y tu ejemplo del problema 9.7. Al volver, explicá sin mirar por qué un ciclo, con la definición del libro, no es un camino.

## Las palabras en dos idiomas (20 min)

Abrí, de colaboradores de Wikipedia, [Camino (teoría de grafos)](https://es.wikipedia.org/w/index.php?title=Camino_%28teor%C3%ADa_de_grafos%29&oldid=173514172), en castellano, y [Path (graph theory)](https://en.wikipedia.org/w/index.php?title=Path_%28graph_theory%29&oldid=1357845833), en inglés.

1. Armá una tabla con tres columnas: esta clase, la Wikipedia en castellano y la Wikipedia en inglés. En las filas, poné tres ideas: una secuencia que sigue aristas, una que además no repite aristas y una que además no repite nodos. Escribí qué palabra usa cada fuente para cada idea.
2. Con las definiciones de la Wikipedia en castellano, clasificá estas tres secuencias del dominio de prueba: bruno, ventas, pc-01, bruno, soporte; bruno, ventas, pc-01, bruno, ventas, pc-01, eli; y ana, ventas, pc-01, eli. Después clasificalas con las palabras de esta clase.
3. Un compañero lee en la introducción de la Wikipedia en castellano que dos vértices están conectados si existe un camino de uno al otro, y escribe: «entonces, si hay un recorrido de u a z que repite nodos, u y z no están conectados». Decidí si tiene razón y escribí la frase con las palabras de esta clase.

**Para retomar**, guardá la tabla. Al volver, decí sin mirar qué significa «recorrido» en la Wikipedia en castellano y qué significa en esta clase.

## Caminos en el grafo del dominio (65 min)

Trabajá en la carpeta donde guardaste `nodos.csv` y `aristas.csv` en Lógica 11. Si no los tenés, copialos otra vez de la práctica de esa clase.

Guardá este programa como `camino.py` en la misma carpeta. Recibe una secuencia de nodos, revisa que cada uno esté en `nodos.csv` y dice, para cada paso, si es una arista de `aristas.csv`. Al final dice si la secuencia no es un recorrido, es un recorrido que no es camino o es un camino, y en los dos últimos casos da el largo.

```python
import csv
import sys

with open("nodos.csv", encoding="utf-8") as archivo:
    nodos = {fila["id"] for fila in csv.DictReader(archivo)}
with open("aristas.csv", encoding="utf-8") as archivo:
    aristas = {(fila["origen"], fila["destino"]) for fila in csv.DictReader(archivo)}

secuencia = sys.argv[1:]
if not secuencia:
    sys.exit("Escribí la secuencia de nodos: python3 camino.py ana ventas pc-01")

es_recorrido = True
for n in secuencia:
    if n not in nodos:
        print(f"{n}: NO está en nodos.csv")
        es_recorrido = False
for u, z in zip(secuencia, secuencia[1:]):
    if (u, z) in aristas:
        print(f"{u} -> {z}: arista")
    else:
        print(f"{u} -> {z}: NO es arista")
        es_recorrido = False

repetidos = sorted({n for n in secuencia if secuencia.count(n) > 1})
if not es_recorrido:
    print("no es un recorrido")
else:
    print("largo:", len(secuencia) - 1)
    if repetidos:
        print("recorrido que no es camino; se repite:", ", ".join(repetidos))
    else:
        print("camino")
```

Se usa así: `python3 camino.py ana ventas pc-01`. Python es gratuito. Si no podés instalarlo, hacé cada control a mano, cotejá con la resolución y anotá que no corriste el programa.

1. **Predecir y comprobar.** Antes de correr el programa, escribí qué esperás que diga para cada una de estas secuencias: la del caso A de la lectura 3; la del caso B; pc-viejo, sola; y bruno, ventas, pc-01, bruno. Después correlo y explicá cada diferencia con tu predicción.
2. **Un camino de ana a dc-01.** Buscá a mano, siguiendo flechas, un camino de ana a dc-01. Escribí cada paso con su renglón de `aristas.csv` y da el largo. Comprobalo con el programa.
3. **Los ciclos del dominio.** Buscá todos los ciclos del grafo. Escribí cada uno una sola vez, empezando por el nodo que quieras, y explicá cómo sabés que no te falta ninguno.
4. **Dos caminos, una distancia.** Encontrá dos caminos distintos de bruno a eli. ¿Cuál es la distancia de bruno a eli? ¿Y la de eli a bruno?
5. **Acortar.** Escribí un recorrido de ana a eli de largo al menos 9. Acortalo sacando vueltas, una por vez, y pasá cada versión por el programa hasta que diga «camino». ¿A qué camino llegaste, y es el más corto de ana a eli?
6. **Un tope.** Sin buscar, decidí si en este grafo puede haber un camino de largo 13. ¿Y un recorrido de largo 13? Justificá con la cantidad de nodos.
7. **Lo que no ve el programa.** Probá `python3 camino.py pc-07`, `python3 camino.py dc-01 dc-01` y `python3 camino.py ana ventas pc-01 bruno`. Antes, anotá qué esperás. ¿Qué controles de la lectura 3 hace el programa y cuáles no? Proponé cómo agregar el de los extremos, en palabras o en código.

**Para retomar**, guardá el programa, tu camino de ana a dc-01, la lista de ciclos y las secuencias del paso 5. Al volver, decí sin mirar por qué dc-01 dc-01 no es un recorrido.

## Un dictamen sobre el informe de caminos (45 min)

Caso ficticio. Un equipo revisó el grafo del dominio de prueba y escribió este informe.

- (i) «Encontramos un camino de ataque de ana a dc-01 de largo 9: ana, ventas, pc-01, bruno, soporte, pc-02, diego, admins-dominio, dc-01.»
- (ii) «Como bruno, ventas, pc-01, eli es un camino válido, quien robe la cuenta de bruno consigue con seguridad la cuenta de eli.»
- (iii) «El grafo tiene el ciclo bruno, soporte, srv-archivos, carla, pc-01, bruno, de largo 5. Por eso, una búsqueda de caminos en este grafo puede no terminar nunca: el ciclo deja dar vueltas para siempre.»
- (iv) «Desde dc-01 no se llega a ana: la herramienta probó dc-01, admins-dominio, diego, pc-02, soporte, bruno, pc-01, ventas, ana, y el primer paso no es una arista.»

Redactá un dictamen. Para cada afirmación, decidí si la conclusión es verdadera y si la razón que da la sostiene, con renglones de `aristas.csv` y salidas de `camino.py` a la vista. Cerrá con lo que tus controles no demuestran sobre el dominio.

**Para retomar**, guardá el dictamen y las predicciones de los cuatro bloques. Transcribí tus resultados en la entrega de práctica. Después de comparar con la resolución, marcá la primera diferencia y rehacé ese razonamiento. Si todo coincide, escribí un recorrido de pc-02 a carla o demostrá que no existe ninguno, revisando todas las aristas que salen de cada nodo al que llegás.

> **Fuentes de los cuatro bloques.** El primero remite a Eric Lehman, F. Thomson Leighton y Albert R. Meyer, [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook_pdf/), revisión del 18 de mayo de 2015, §9.2, definiciones 9.2.1 y 9.2.4, lema 9.2.2, teorema 9.2.3, la figura 9.1 y el problema 9.7, [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/), que solo se enlaza: no se copian sus figuras, sus ejemplos, sus problemas ni sus soluciones. El segundo, a colaboradores de Wikipedia, [Camino (teoría de grafos)](https://es.wikipedia.org/w/index.php?title=Camino_%28teor%C3%ADa_de_grafos%29&oldid=173514172) y [Path (graph theory)](https://en.wikipedia.org/w/index.php?title=Path_%28graph_theory%29&oldid=1357845833), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); lo que lee el compañero resume la introducción de la primera. El dominio, los archivos, el programa y el informe son propios y ficticios.
