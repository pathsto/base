# Revisar un camino de ataque

En la documentación de BloodHound, un camino de ataque une dos nodos que no tienen una arista entre ellos: un usuario es miembro de un grupo, el grupo controla un dominio, y el usuario llega al dominio pasando por el grupo. La documentación compara el grafo con un mapa de calles de una sola mano: se llega de un lugar a otro si hay una sucesión de calles que se pueden tomar en su sentido. En la práctica vas a revisar caminos de ataque que otros escriben sobre el dominio de prueba.

Antes de aceptar una secuencia de nodos como camino de ataque, pasala por estos controles.

1. **Cada nodo existe y cada paso es una arista, en ese sentido.** Primero, que cada nombre esté en `nodos.csv`: un nodo mal escrito o que el inventario no registra invalida la secuencia, aunque esté solo. Después, para cada par seguido, buscá el renglón `origen,destino` en `aristas.csv`. El primer paso que falta decide: no es un recorrido.
2. **Los extremos.** Que empiece en el nodo que dice el informe y termine en el que dice.
3. **Sin nodos repetidos.** Si un nodo aparece dos veces, es un recorrido y no un camino, y hay uno más corto: sacá la vuelta.
4. **El largo.** Contá pasos, o renglones de `aristas.csv` usados: los nodos de la secuencia menos uno.
5. **Qué dice.** Cada arista es una posibilidad que registró el inventario, no un hecho comprobado. Una arista de sesión, por ejemplo, dice que las credenciales pueden estar en el equipo, no que estén.

## Probalo sin modelo

Casos propios y ficticios, sobre los archivos del dominio de prueba.

**Caso A.** Un informe dice: «Camino de ataque de carla a eli, de largo 6: carla, soporte, srv-archivos, carla, pc-01, eli». Pasalo por los cinco controles. ¿Qué escribirías en el informe en su lugar?

**Caso B.** Otro informe dice: «diego llega a srv-archivos por diego, pc-02, soporte, carla, srv-archivos: las cuatro relaciones están en `aristas.csv`». Es cierto que las cuatro relaciones están. ¿Es un recorrido? ¿Qué dice la secuencia si la leés al revés, de srv-archivos a diego?

En papel, decidí cada caso. Guardá tus respuestas antes del chequeo.

## Para llevarte

- Un recorrido sigue aristas en su sentido, una detrás de otra; su largo es la cantidad de aristas, uno menos que los nodos de la secuencia. Un camino es un recorrido que no repite nodos.
- Un ciclo es un recorrido cerrado de largo positivo sin otros nodos repetidos. Con estas definiciones, un ciclo no es un camino.
- Si hay un recorrido entre dos nodos distintos, el más corto es un camino: cada vuelta se puede sacar.
- Un camino de ataque válido muestra una cadena de posibilidades registradas en el inventario; no demuestra que el ataque funcione, ni que no haya otros caminos.

> **Fuentes.** Qué es un camino de ataque y la imagen de las calles de una sola mano son un resumen propio de SpecterOps, [OpenGraph Graph Theory](https://bloodhound.specterops.io/opengraph/developer/graph-theory), sección *Basic Attack Graph Vocabulary and Design Theory*; que una sesión registrada no garantiza las credenciales, de [HasSession](https://bloodhound.specterops.io/resources/edges/has-session). Es documentación con licencia [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0), que se enlaza. Los controles y los dos casos son propios; los archivos y sus datos, ficticios.
