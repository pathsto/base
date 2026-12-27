# Lista para cotejar Lógica y matemática discreta

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md), una práctica con un caso nuevo o el [examinador](examinador.md), un oral de práctica opcional con tu propio asistente que no decide si aprobaste:

- **Solo o sola:** a partir de lo que escribiste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **el renglón o la cuenta tuya que la prueba**. Una casilla sin renglón no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu demostración es distinta de la de «Para comparar», buscá en la tuya el paso marcado con **No puede faltar**, o el argumento completo que lo reemplaza. Vale si llega a todo lo que se pedía, cada renglón se sigue de los anteriores, de una definición o de los datos del caso, y ninguno supone lo que querías demostrar.
4. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni cantidad de símbolos.

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado». En los criterios 1 a 4 tiene que salir de vos, sin que te lo pidan; en el 5, el caso lo pregunta y cuenta la respuesta. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los cinco criterios son esenciales.** Para dar el tramo por aprobado para vos, los cinco tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

**El proyecto va aparte.** Lo validás vos con [este prompt o su lista corta](validar-proyecto.md), y decidís vos. Los desafíos son para practicar: no frenan esta regla.

## 1. Probar o refutar una regla · esencial

Logrado:

- [ ] Escribí la regla con símbolos, o usé la fórmula dada, y dije qué significa cada letra en el caso. <!-- c01 -->
- [ ] Escribí qué tiene que pasar exactamente para que la regla falle. <!-- c02 -->
- [ ] Decidí y lo sostuve: si falla, con una fila o un ejemplo concreto y el valor de cada parte; si vale, con un argumento que cubre todos los casos. <!-- c03 -->

Destacado:

- [ ] Sin que me lo pidieran, decidí una afirmación cercana (la recíproca, o la misma regla sin una hipótesis o con otro conector) y di el motivo. <!-- c04 -->

## 2. Decidir sobre relaciones y funciones · esencial

Logrado:

- [ ] Escribí qué pide la definición de la propiedad que usé (por ejemplo, transitiva, inyectiva o sobreyectiva), aplicada al caso. <!-- c05 -->
- [ ] En lo que rechacé, di los elementos o los pares concretos y comprobé que mi ejemplo cumple todas las hipótesis. <!-- c06 -->
- [ ] En lo que acepté, partí de elementos cualesquiera y marqué en qué renglón uso cada hipótesis. <!-- c07 -->

Destacado:

- [ ] Sin que me lo pidieran, dije qué hipótesis no se puede sacar y mostré qué falla sin ella. <!-- c08 -->

## 3. Demostrar para todo n · esencial

Logrado:

- [ ] Escribí qué afirma la propiedad para un n cualquiera y a qué hay que llegar. <!-- c09 -->
- [ ] Comprobé todos los casos de partida que mi demostración necesita, o todas las clases de restos si fui por ahí. <!-- c10 -->
- [ ] Hice el paso para un k cualquiera y marqué el renglón en que uso la hipótesis, o di otro argumento que cubre todos los n. <!-- c11 -->

Destacado:

- [ ] Sin que me lo pidieran, di una segunda demostración o cambié un número del enunciado y mostré si la afirmación sigue valiendo. <!-- c12 -->

## 4. Justificar a dónde se llega en un grafo · esencial

Logrado:

- [ ] Mostré un camino con sus aristas en el sentido correcto y dije su largo. <!-- c13 -->
- [ ] Decidí la afirmación con un argumento que cubre todos los recorridos o todos los pares de los que habla, no con una lista de intentos. <!-- c14 -->
- [ ] Nombré las aristas que revisé para sostener ese argumento. <!-- c15 -->

Destacado:

- [ ] Sin que me lo pidieran, dije qué arista agregada o quitada cambiaría mi respuesta, y por qué. <!-- c16 -->

## 5. Defender una búsqueda y predecir un cambio · esencial

Logrado:

- [ ] Decidí si el programa cumple lo que se afirma y lo defendí con una traza que muestra dónde falla o con un argumento que cubre cualquier grafo. <!-- c17 -->
- [ ] Escribí la predicción del cambio, con su motivo, **antes** de ver el dato nuevo. <!-- c18 -->
- [ ] Con el dato, dije si acerté y expliqué la diferencia o la coincidencia. <!-- c19 -->

Destacado:

- [ ] Dije qué no demuestra el dato: por qué una corrida no alcanza para afirmarlo en cualquier grafo. <!-- c20 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Probar o refutar una regla | 1 · Proposiciones y conectores; 2 · Implicaciones y contraejemplos; 3 · Predicados y cuantificadores |
| 2. Relaciones y funciones | 4 · Conjuntos de elementos; 5 · Relaciones entre pares; 6 · Cuándo una relación es función |
| 3. Para todo n | 7 · El paso inductivo; 8 · Inducción fuerte; 9 · Restos y congruencias; 10 · Cálculo modular |
| 4. A dónde se llega en un grafo | 11 · Del dominio de prueba al grafo; 12 · Qué cuenta como camino; 13 · Alcanzabilidad y ciclos |
| 5. Búsqueda y predicción | 13 · Alcanzabilidad y ciclos; 14 · Cuánto trabajo hace la búsqueda; 15 · Por qué funciona la búsqueda |

La clase 16 · Repaso integrador mezcla los cinco: sirve para volver a practicar antes de otro caso.

## De dónde sale

- Los criterios 1 y 3 salen del primer objetivo de «entender» de [el programa del tramo](../tramo.json) (refutar una implicación con un contraejemplo y qué hace falta para demostrar por inducción). El 4 sale del segundo (justificar que una secuencia de nodos forma un camino). El 5 sale de lo que se construye en el tramo y de la evaluación sin ayuda (explicar una decisión, predecir el efecto de un cambio y comprobarlo). El 2 sale de los contenidos: conjuntos, relaciones y funciones.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir el renglón que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de esa misma guía, sección 10.
- Decir qué faltó y qué repasar es una decisión de diseño. Hattie y Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487), muestran que el efecto de una devolución depende de su tipo y de cómo se da.
