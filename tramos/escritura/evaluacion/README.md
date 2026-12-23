# Evaluación de Escritura y comunicación técnica

Cinco piezas para comprobar lo aprendido en el tramo, sin profesor. Ninguna exige un servicio pago. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién corrige |
|---|---|---|
| Este README | La regla: qué se mide, en qué orden y cuándo alcanza. | – |
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 50 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 20. Mide si reconocés una idea, no si sabés escribir. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Cada caso trae evidencia que no viste y cinco pedidos, uno por criterio: leer la fuente, escribir el informe, resumirlo, contar el riesgo y exponer. Al final hay un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica en casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase o la cuenta tuya que la muestra. | Vos u otra persona |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA (uno gratuito también sirve). Te toma un oral con un caso nuevo, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |

**El peso está en los casos y la lista.** Escribir no se mide bien con verdadero o falso: reconocer un buen resumen no es lo mismo que escribirlo. El examen sirve para encontrar qué repasar antes de ponerte a escribir.

Todas usan los mismos cinco criterios. Salen de [`tramo.json`](../tramo.json): del objetivo (2 y 3), de los contenidos (1 y 4) y de la evaluación sin ayuda (5). Los cinco son **esenciales**:

1. Leer la fuente con sus condiciones.
2. Escribir un hallazgo que se pueda reproducir.
3. Resumir para quien decide.
4. Contar el riesgo sin exagerar ni tranquilizar de más.
5. Exponer, predecir y comprobar.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo. Si un criterio sale marcado para repasar, repasá esas clases antes de seguir.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste. Anotá cuánta confianza tenés en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé «Para comparar» y marcá la [lista](lista.md). Una casilla cuenta solo con la frase o la cuenta tuya copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que nombra la lista y probá con el otro caso, con el examinador o con un caso que te escriba otra persona.

Si podés, pedile a otra persona que lea tus textos y marque la lista. Quien escribió un informe suele completar de memoria lo que falta.

## Cuándo el tramo cuenta como aprobado para vos

Hoy se tienen que cumplir dos cosas:

- **Los cinco criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado**, por separado: 16 puntos o más de 20, con 2 o más en cada criterio.

La regla general suma las pruebas automáticas de los desafíos del tramo, si los tiene. Este todavía no tiene ninguno publicado.

No se promedia: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

Los 16 puntos, el mínimo de 2 por criterio y el día de espera son decisiones de diseño de Paths To, no resultados de una investigación. Se van a ajustar cuando haya datos de quienes cursen.

## Qué cubre y qué no reemplaza

Cubre lo que podés mostrar por tu cuenta en una sentada: leer una fuente corta, escribir un informe y un resumen con evidencia nueva, corregir frases sobre el riesgo y exponer un resultado.

Esta regla dice si estás listo para seguir. No reemplaza lo que hace falta para aprobar el tramo en el camino, que son los desafíos, el proyecto y el oral:

- **Los dos desafíos** que prevé [`tramo.json`](../tramo.json). Hoy no hay ninguno publicado, así que el tramo todavía no se puede aprobar completo.
- **El proyecto:** el informe de un hallazgo propio en dos versiones, técnica y ejecutiva, publicado con su informe de verificación y revisado por dos pares que ya aprobaron el tramo.
- **El informe en vivo**, sin ayuda, con evidencia que te entregan en el momento.
- **El oral**, sin ayuda, con preguntas de dos tramos anteriores.

Tampoco muestra si otra persona puede repetir tus pasos: para saberlo, alguien tiene que intentarlo. Los gráficos aparecen solo en el examen; hacer uno y exponerlo se practica en la clase 7.

## El examen de verdadero o falso

**Qué mide.** Si reconocés una condición, un paso ambiguo, un dato que falta o una frase que exagera cuando los ves en un caso corto. No mide si sabés escribir. Por eso no alcanza solo para aprobar.

**Cómo es un intento.**

- Se sortean 20 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-lec-…`, `vf-rep-…`, `vf-res-…`, `vf-rie-…`, `vf-exp-…`).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **16 puntos o más de 20** y **2 o más en cada criterio**.
- Al cerrar el intento se muestran el puntaje por criterio, las clases para repasar y la explicación de cada afirmación que erraste o dejaste en «No sé».
- Si no se aprueba, se repasa y se vuelve a intentar con otro sorteo, mejor otro día. El banco tiene 10 afirmaciones por criterio, así que en un intento seguido vas a volver a ver varias.

**Por qué no se aprueba adivinando.** Con +1 y −1, adivinar en una afirmación de verdadero o falso suma 0 en promedio, y «No sé» suma 0 siempre. Probabilidad de llegar a 16 puntos según cuántas afirmaciones de las 20 sabés de verdad, si adivinás el resto o si decís «No sé»:

| Sabés | Adivinando el resto | Con «No sé» en el resto |
|---|---|---|
| 0 | 2 en 10.000 | 0 |
| 10 | 5,5 % | 0 |
| 12 | 14,5 % | 0 |
| 14 | 34,4 % | 0 |
| 16 | 68,8 % | 100 % |
| 18 | 100 % | 100 % |

Los números salen de la distribución binomial con probabilidad 1/2 por afirmación adivinada. La tabla mira solo el total. Con el mínimo de 2 por criterio, aprobar puede ser más difícil: por ejemplo, con 17 puntos y un solo punto en un criterio, no se aprueba.

**Cómo está escrito el banco.**

- 25 afirmaciones verdaderas y 25 falsas, 5 y 5 en cada criterio.
- Cada una se apoya en un caso corto o en una frase citada. Ninguna depende de una palabra como «siempre» o «nunca», y las verdaderas y las falsas tienen un largo parecido, para que no se respondan por la forma.
- Las explicaciones dicen por qué y qué clase repasar.

## Fuentes

- Evaluar escritura con textos que tengan una situación y un lector, y con más de una medida: Conference on College Composition and Communication (2022), [Writing Assessment: A Position Statement](https://cccc.ncte.org/cccc/resources/positions/writingassessment). Es la posición de una asociación de docentes de escritura de Estados Unidos.
- Puntaje con descuento por error y la opción de no responder: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904); Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x).
- Rúbrica, niveles y devolución por criterio: ver «De dónde sale» en la [lista](lista.md).
- Recuperar de memoria y espaciar los intentos (por eso la variante va otro día): Carpenter, Pan y Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). Apoya espaciar la práctica; no fija que tenga que ser un día.
- Cotejar con otra persona: Double, McGrane y Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://link.springer.com/article/10.1007/s10648-019-09510-3), con efectos positivos en promedio.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). Encuentra efectos positivos en promedio, y también que los programas a ritmo propio suelen bajar la cantidad de gente que termina. No prueba este umbral.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda; uno con límites lo atenuó en ese estudio, hecho en clases de matemática: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/). Por eso el examinador es opcional y no decide.
- Comprobar sin ayuda lo que se practicó con ayuda: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 6.
