# Por qué termina

En Lógica 13 la búsqueda contestó a dónde se llega, y en Lógica 14 se contó cuánto trabajo le cuesta. En las dos clases se dio por hecho que funciona. Esta clase lo demuestra. «Funciona» son tres afirmaciones que tienen que valer para cualquier grafo dirigido finito y cualquier origen u:

- **termina**, aunque el grafo tenga ciclos;
- **los padres dan caminos**: subiendo de padre en padre desde un nodo marcado se arma un camino desde u hasta ese nodo;
- **no se escapa ningún alcanzable**: al terminar, todo nodo alcanzable desde u está marcado.

Probar la búsqueda en el dominio, o en mil grafos, no alcanza: cada prueba dice qué pasó en un caso. Una demostración vale para todos. Este bloque demuestra la primera afirmación, la terminación (*termination*), en un caso resuelto paso por paso.

## La búsqueda, otra vez

Es la de Lógica 13, sin cambios:

```text
buscar(v):
    marcar v
    para cada arista v → w, en el orden de los renglones de aristas.csv:
        si w no está marcado:
            padre(w) ← v
            buscar(w)
```

Para buscar desde u se llama `buscar(u)`, con nada marcado. Durante la búsqueda, **ninguna marca se borra**.

## La demostración, paso por paso

**Afirmación.** En un grafo dirigido con n nodos y m aristas, `buscar(u)` termina, después de a lo sumo n llamadas a `buscar` y a lo sumo m aristas miradas.

**Paso 1. Cada llamada marca un nodo que no estaba marcado.** `buscar` se llama en dos lugares. Uno es el principio, `buscar(u)`, cuando no hay nada marcado. El otro está dentro del bucle, justo después de comprobar que w no está marcado. Entre esa comprobación y la primera línea de `buscar(w)`, que marca w, solo se anota el padre: nada puede marcar w en el medio.

**Paso 2. Ningún nodo recibe dos llamadas.** Después de marcar w, la marca no se borra, así que la pregunta «¿w no está marcado?» da falso de ahí en adelante. Por el paso 1, cada llamada se lleva un nodo distinto. Como hay n nodos, hay **a lo sumo n llamadas**.

**Paso 3. Cada llamada hace finitos pasos propios.** Sin contar las llamadas que hace adentro, `buscar(v)` recorre una vez la lista de v, que tiene tantos renglones como el grado de salida de v. Sumando sobre los nodos que recibieron una llamada, son **a lo sumo m aristas miradas**.

**Paso 4. Conclusión.** En total la búsqueda empieza a lo sumo n llamadas y mira a lo sumo m aristas. Un procedimiento que da una cantidad finita de pasos termina. Una llamada que espera a las que hizo adentro no queda trabada para siempre: esas llamadas están entre las n, y cada una da finitos pasos.

Fijate qué **no** se usó: que el grafo no tenga ciclos, el orden de los renglones o cuántos nodos se alcanzan. Se usaron dos cosas: que las marcas no se borran y que cada lista es finita.

## Un caso resuelto: los ciclos del dominio

Caso ficticio, sobre los archivos de Lógica 11. El grafo tiene 13 nodos, 14 aristas y tres ciclos: bruno → ventas → pc-01 → bruno; soporte → srv-archivos → carla → soporte; y carla → pc-01 → bruno → soporte → srv-archivos → carla.

La afirmación dice que, desde cualquier origen, hay a lo sumo 13 llamadas y 14 aristas miradas. Desde ana hay 12 llamadas y se miran 14 aristas, como contaste en Lógica 14. La cota de llamadas se cumple sin ser exacta, porque pc-viejo no se alcanza; la de aristas da justo, porque pc-viejo no tiene aristas.

Los ciclos se cortan donde la demostración dice. En la traza de Lógica 13, `buscar(bruno)` mira bruno → ventas cuando ventas ya está marcado: por el paso 2, no hay otra llamada a ventas, y la vuelta bruno → ventas → pc-01 → bruno no se repite. Lo mismo pasa con carla → soporte y con carla → pc-01.

## Sin marcas

Si se cambia «si w no está marcado» por «siempre», falla el paso 1: desde ana, `buscar(bruno)` vuelve a llamar a `buscar(ventas)` aunque ventas ya está marcado. Las llamadas siguen el recorrido ana, ventas, pc-01, bruno, ventas, pc-01, bruno, … y nunca terminan. Como viste en Lógica 12, los recorridos no tienen un largo máximo cuando hay un ciclo alcanzable.

Sin marcas, la búsqueda desde diego sí termina, porque desde diego no se alcanza ningún ciclo. Entonces, sin marcas, terminar depende del grafo y del origen; con marcas, no.

**Seguí el caso en el archivo.** En `aristas.csv`, encerrá las aristas que se saltan desde ana. Elegí una y trazá el ciclo que cierra. ¿Qué marca evita que se repita la llamada?

> **Fuentes.** Que la búsqueda marca cada vértice a lo sumo una vez y recorre la lista de cada vértice marcado una sola vez es una adaptación de Jeff Erickson, [Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), §5.5, el párrafo que sigue al algoritmo genérico y «Analysis», [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, demostración en pasos para la versión recursiva de Lógica 13, la cota con n y m y el caso del dominio, que es propio. El dominio, sus nombres y sus datos son ficticios.
