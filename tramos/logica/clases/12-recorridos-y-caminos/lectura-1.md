# Seguir las flechas

En el video, un recorrido sigue aristas una detrás de otra y puede repetir vértices; su largo cuenta aristas, no vértices. Este bloque usa esas dos ideas para revisar, paso por paso, secuencias de nodos del grafo del dominio de prueba.

## El grafo de la clase anterior

Caso ficticio. Es el grafo que guardaste en `nodos.csv` y `aristas.csv` en Lógica 11: 13 nodos y 14 aristas, cada una leída como «quien controla el origen consigue el destino».

```mermaid
flowchart LR
  accTitle: El grafo del dominio de prueba
  accDescr: ana y bruno tienen flechas hacia ventas. bruno y carla, hacia soporte. carla, hacia pc-01. diego, hacia admins-dominio. ventas, hacia pc-01. soporte, hacia pc-02 y srv-archivos. admins-dominio, hacia dc-01. pc-01, hacia bruno y eli. pc-02, hacia diego. srv-archivos, hacia carla. pc-viejo no tiene flechas.
  ana --> ventas
  bruno --> ventas
  bruno --> soporte
  carla --> soporte
  carla --> pc01[pc-01]
  diego --> ad[admins-dominio]
  ventas --> pc01
  soporte --> pc02[pc-02]
  soporte --> srv[srv-archivos]
  ad --> dc01[dc-01]
  pc01 --> bruno
  pc01 --> eli
  pc02 --> diego
  srv --> carla
  viejo[pc-viejo]
```

## Recorrido, largo y camino

Un **recorrido** (*walk*) es una secuencia de nodos u₀, u₁, …, uₖ en la que cada par seguido es una arista: (u₀, u₁), (u₁, u₂), …, (uₖ₋₁, uₖ) están todas en E. Empieza en u₀ y termina en uₖ. Su **largo** es k, la cantidad de aristas que sigue, que es uno menos que la cantidad de nodos de la secuencia. Un recorrido puede pasar varias veces por el mismo nodo.

Un **camino** (*path*) es un recorrido que no repite ningún nodo. Un solo nodo, sin aristas, cuenta como un camino de largo 0.

Un recorrido no puede seguir una flecha al revés: si el archivo tiene `pc-01,bruno` y no `bruno,pc-01`, el paso de bruno a pc-01 no existe.

**Ojo con las palabras.** No todos los textos las usan igual. La Wikipedia en castellano llama *camino* a lo que acá es un recorrido, *recorrido* al que no repite aristas y *camino simple* al que no repite nodos, salvo quizás el primero y el último, que pueden coincidir. En inglés también hay autores que llaman *path* a cualquier recorrido. En esta clase, recorrido es *walk* y camino es *path*, como en Mathematics for Computer Science. Antes de usar una definición de otro texto, fijate qué palabra usa.

## Tres secuencias resueltas

Para cada paso, la pregunta es la misma: ¿está el renglón `origen,destino` en `aristas.csv`, en ese orden?

1. **soporte, pc-02, diego, admins-dominio.** Los tres pasos están: `soporte,pc-02,admin_de`, `pc-02,diego,sesion_de` y `diego,admins-dominio,miembro_de`. Es un recorrido de largo 3, aunque tiene cuatro nodos. No repite nodos: es un camino. Dice que quien tiene los privilegios de soporte puede llegar, pasando por pc-02 y las credenciales de diego, a los de admins-dominio.
2. **carla, soporte, srv-archivos, carla, pc-01.** Los cuatro pasos están: `carla,soporte`, `soporte,srv-archivos`, `srv-archivos,carla` y `carla,pc-01`. Es un recorrido de largo 4. Pasa dos veces por carla, así que no es un camino.
3. **admins-dominio, diego, pc-02.** El primer paso no está: el archivo tiene `diego,admins-dominio`, no al revés. No es un recorrido, y no hace falta mirar el segundo paso. Ser miembro de un grupo da sus privilegios; tener los privilegios del grupo no da la cuenta del miembro.

Fijate en el orden de los controles: primero, que cada paso sea una arista en ese sentido; después, que no se repitan nodos; y el largo, contando pasos.

> **Fuentes.** Las definiciones de recorrido, largo y camino son una adaptación de colaboradores de Wikipedia, [Path (graph theory)](https://en.wikipedia.org/w/index.php?title=Path_%28graph_theory%29&oldid=1357845833), sección *Directed walk, directed trail, and directed path*, y [Camino (teoría de grafos)](https://es.wikipedia.org/w/index.php?title=Camino_%28teor%C3%ADa_de_grafos%29&oldid=173514172), secciones «Definición formal» y «Tipos de trayectorias relacionadas», [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, se usan las palabras de Mathematics for Computer Science, el camino de largo 0 sale de ese libro y los ejemplos son propios. Las mismas definiciones están en Mathematics for Computer Science, definición 9.2.1 y el texto que la sigue, y en el video de MIT OpenCourseWare, que solo se enlazan. El dominio, sus nombres y sus datos son ficticios.
