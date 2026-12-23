# Una razón para todos los casos

Hay dos preguntas que las pruebas no contestan: si algo vale **siempre** y cuánto trabajo va a dar cuando haya **más** datos. Las dos se estudian en Lógica. Acá no hace falta haber hecho ese tramo.

## La tira: empieza y sigue

Con uno, dos, tres y cuatro dobleces quedan 1, 3, 7 y 15 marcas. La regla «sumá dos» da 1 y 3, y se cae en el tercero. La regla «el doble más uno» acertó los cuatro. ¿Va a acertar el quinto?

Contar de nuevo no contesta la pregunta. Mirar **dónde** aparecen las marcas, sí. Si la tira tiene 7 marcas, está partida en 8 tramos: siempre hay un tramo más que marcas. El doblez nuevo pasa por el medio de cada tramo y deja una marca en cada uno. A las 7 que había se agregan 8. Con cualquier cantidad pasa lo mismo: las que había, más esa cantidad y una más. El doble más uno.

Ahora esta frase: **«marcas más uno» es 2 multiplicado por sí mismo tantas veces como dobleces hay**. Se defiende en tres pasos:

| Paso | Qué hay que mostrar | En la tira |
| --- | --- | --- |
| **Empieza** | Vale en el primer caso | Un doblez deja 1 marca, y 1 + 1 = 2 |
| **Sigue** | Si vale en un caso cualquiera, vale en el próximo | Las marcas pasan al doble más uno. «Marcas más uno» pasa justo al doble |
| **Entonces** | Vale desde el primero en adelante | Con seis dobleces: 2 × 2 × 2 × 2 × 2 × 2 = 64, o sea 63 marcas |

Esto se llama **inducción** (*induction*). Es la misma defensa que hacías con el invariante de un bucle: vale antes de la primera vuelta, cada vuelta lo conserva y por eso vale al salir. Para un bucle falta algo más: mostrar que termina.

Hacen falta los dos primeros pasos. Probá con «marcas más uno es múltiplo de 3». El paso «sigue» está bien: el doble de un múltiplo de 3 también lo es. Pero no empieza: con un doblez da 2. La frase no vale nunca.

## El pasillo: cuánto trabajo

Caso ficticio. Hay que poner 5 sillas en un pasillo, a 1, 2, 3, 4 y 5 metros de la pila. Contamos solo los metros de ida, cargando.

- **De a una**, son 1 + 2 + 3 + 4 + 5 = 15 metros.
- **Con un carrito** que las lleva todas y va dejando cada una en su lugar, son 5 metros.

Las dos maneras dejan las sillas igual. Cambia el trabajo, y sobre todo cómo crece:

| Sillas | Con carrito | De a una |
| --- | --- | --- |
| 5 | 5 | 15 |
| 10 | 10 | 55 |
| 20 | 20 | ____ |

Al duplicar las sillas, el carrito camina el doble. De a una crece de otra manera: la última fila la vas a completar vos. Para no sumar todo hay un atajo: 1 + 2 + … + 10 es la mitad de 10 × 11. Si escribís la suma y abajo la misma al revés, cada columna da 11, y hay 10 columnas.

Hacer algo **una vez por dato** no es lo mismo que **volver a empezar con cada dato**.

## Completá la razón

Mismo pasillo. Alguien calcula: «Con 10 sillas caminé 55 metros. Con 20 van a ser 110».

Copiá y completá: «Las primeras 10 sillas suman ____ metros. La número 11 está a ____ metros y la número 20, a ____. Las 10 nuevas suman ____ metros, así que no cuestan lo mismo que las primeras porque ____».

Guardá tu respuesta para el chequeo.

> **Fuente:** los pasos de la inducción adaptan [Inducción matemática](https://es.wikipedia.org/w/index.php?title=Inducci%C3%B3n_matem%C3%A1tica&oldid=175294315), y la relación con los bucles, [Loop invariant](https://en.wikipedia.org/w/index.php?title=Loop_invariant&oldid=1374771716), en inglés, de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios.
