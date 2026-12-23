**Ayuda permitida:** sin ayuda en el primer intento de cada bloque, con papel y esta consigna. Al cerrar cada bloque, documentación: las secciones de *Discrete Mathematics* de Levin y de *Sets, Logic, Computation* que se indican, en inglés, recién después de anotar qué esperás encontrar.

# ¿Qué pares tiene cada relación?

Antes de decidir, anotá qué esperás. Antes de abrir una corrección del libro o la resolución, anotá qué esperás que confirme. Conservá los intentos aunque los corrijas. En cada bloque dejá escrito qué par o qué camino decide cada respuesta.

## Las propiedades en el libro (35 min)

Abrí [Discrete Mathematics: An Open Introduction, §2.6](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html), de Oscar Levin, y leé la subsección *Properties of Relations*. El libro escribe los pares con paréntesis, como esta clase, y llama R a la relación. Después de los ejemplos usa dos palabras más. Una relación es **irreflexiva** (*irreflexive*) si ningún elemento tiene lazo. Es **antisimétrica** (*antisymmetric*) si la ida y la vuelta están juntas solo cuando x = y.

1. En el ejemplo 2.6.13, el libro muestra que «suma cero» no es transitiva con a = 5, b = −5 y c = 5. ¿Qué caso de la lectura 2 es? Escribilo con un camino de dos flechas.
2. Resolvé la pregunta de lectura 1 de §2.6 (*Reading Questions*). Para cada propiedad, anotá en papel si se cumple y con qué par o qué argumento. Recién después marcala en el libro y leé la devolución.
3. Resolvé los problemas de práctica 2 y 3 (*Practice Problems*). Para cada relación, anotá en papel un par que refute la propiedad o una razón de por qué vale para todos. Después tocá *Activate* y usá la corrección automática. Si tocás *Randomize*, el libro cambia los datos; trabajá con los que muestra.
4. En el problema de práctica 4, dibujá el grafo de cada relación antes de activarlo y marcá en papel las afirmaciones que creés correctas.

**Para retomar**, guardá tus decisiones con su par o su argumento. Al volver, explicá sin mirar por qué «no simétrica» y «antisimétrica» no son lo mismo.

## Requisitos de un plan de talleres (45 min)

Caso ficticio. Un centro cultural arma un plan de cinco talleres: terminal, redes, scripts, web y cripto. La relación J, «es requisito directo de», tiene estos pares.

- (terminal, redes) y (terminal, scripts): terminal es requisito de redes y de scripts.
- (redes, web) y (scripts, web): web pide redes y scripts.
- (redes, cripto): cripto pide redes.

Antes de calcular, predecí qué propiedades va a tener J y cuántos pares le vas a tener que sumar para que sea transitiva.

1. ¿Cuántos pares tiene el producto del conjunto de talleres consigo mismo? ¿Cuántos tiene J?
2. Armá la tabla de J y su grafo dirigido.
3. Decidí si J es reflexiva, simétrica, antisimétrica y transitiva. Para cada una, nombrá el elemento, el par o el camino que lo decide, o explicá cómo revisaste todos.
4. Escribí J⁻¹ y decí con palabras qué relación es.
5. Calculá J ∘ J y (J ∘ J) \ J. Sumale a J esos pares y volvé a calcular los pares a dos pasos de la relación nueva. Repetí hasta que no aparezca ningún par nuevo. ¿Cuántas vueltas hicieron falta? ¿Qué dice la relación final sobre los talleres?
6. Por un error de carga, alguien suma el par (web, terminal). Antes de calcular, anotá qué esperás. Repetí el paso 5 con esa relación. ¿Qué pares de la relación final muestran que el plan no se puede cursar? ¿Por qué?

**Para retomar**, guardá la tabla, el grafo y las relaciones finales de los pasos 5 y 6. Al volver, explicá sin mirar por qué un lazo en la relación final del paso 6 es un problema para el plan.

## Relaciones a pedido (40 min)

Ahora no hay un caso: vos elegís la relación. Antes de cada punto, anotá si creés que se puede.

1. Resolvé los ejercicios adicionales 4, 5 y 6 de [Levin, §2.6](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html) (*Additional Exercises*). En cada uno, listá los pares, dibujá el grafo y nombrá el par o el camino que muestra la propiedad que falla.
2. En el ejercicio adicional 7, el libro da un argumento equivocado. Señalá el paso que falla y mostralo con la relación más chica que encuentres.
3. Corregí el enunciado y demostralo: si Q es simétrica y transitiva, y cada elemento está relacionado con algún elemento, entonces Q es reflexiva. Decí en qué paso usás cada hipótesis.
4. Dá un ejemplo de relación reflexiva y simétrica, pero no transitiva, y otro de relación de equivalencia. No uses números ni conjuntos: usá personas, lugares u objetos que conozcas. En el primero, nombrá el camino sin atajo.

El punto 4 adapta los incisos (a) y (d) del problema 2.2 de [Sets, Logic, Computation](https://slc.openlogicproject.org/), cap. 2. Ni ese libro ni los ejercicios adicionales de Levin publican soluciones: comprobá cada ejemplo recorriendo sus pares y después contrastá con la resolución de esta clase.

**Para retomar**, guardá los ejemplos y la demostración. Al volver, rehacé sin mirar el ejemplo del ejercicio 6.

## Un dictamen sobre las claves de la red (45 min)

La red de prueba ficticia de la lectura 2 sumó dos servidores, dev y backup. Ahora importa otra relación, E: «guarda una clave para entrar sin contraseña a». Quien toma el control de un servidor puede usar sus claves.

| E | web | vpn | wiki | dev | db | backup |
|---|---|---|---|---|---|---|
| **web** | | ✓ | | | | |
| **vpn** | ✓ | | ✓ | ✓ | | |
| **wiki** | | | | | ✓ | |
| **dev** | | | | | ✓ | |
| **db** | | | | | | ✓ |
| **backup** | | | | | ✓ | |

Un compañero preparó estas afirmaciones para la responsable de seguridad.

- (i) «E no es simétrica, y alcanza un par para mostrarlo.»
- (ii) «Como ningún servidor tiene una clave para sí mismo, E no puede ser transitiva.»
- (iii) «Desde web, un intruso llega solo a vpn, que es el único servidor para el que web tiene clave.»
- (iv) «Para que quien controle web no llegue a db, alcanza con borrar la clave (wiki, db).»

La responsable propone borrar la clave (web, vpn). Pero web necesita seguir entrando a vpn para hacer sus backups (copias de seguridad; no hablamos del servidor llamado backup).

Redactá un dictamen. Para cada afirmación, decidí si la conclusión es verdadera y si la razón que da la sostiene. Justificalo con pares y caminos de la tabla. Listá todos los servidores a los que llega quien controla web. Incluí tu opinión sobre la propuesta y la menor cantidad de claves que borrarías para que web no llegue a db sin perder su entrada a vpn. Otra persona tiene que poder reproducir cada camino que des con la tabla. Cerrá con lo que la tabla de claves no demuestra: qué haría falta revisar fuera de ella para afirmar que web no llega a db.

**Para retomar**, guardá el dictamen y las predicciones de los cuatro bloques. Transcribí tus resultados en la entrega de práctica. Después de comparar con la resolución, marcá la primera diferencia y rehacé ese cálculo. Si todo coincide, borrá un solo par de la tabla para que (iv) pase a ser verdadera y explicá qué cambia en la lista de servidores a los que llega web.

> **Fuentes de los cuatro bloques.** El primero y el tercero remiten a Oscar Levin, [Discrete Mathematics: An Open Introduction, 4.ª ed., §2.6](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): solo se enlaza y no se copian sus ejemplos ni sus ejercicios. El punto 4 del tercero adapta el problema 2.2 de Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), cap. 2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): traducción y recorte a dos incisos. El paso 5 del segundo sigue la idea de clausura transitiva de SLC, §2.7, definición 2.40. El segundo bloque, el punto 3 del tercero y el cuarto bloque son casos propios y ficticios.
