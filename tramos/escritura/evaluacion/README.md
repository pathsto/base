# Evaluación de Escritura y comunicación técnica

Seis piezas para comprobar lo aprendido en el tramo, sin profesor. Ninguna exige un servicio pago. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién corrige |
|---|---|---|
| Este README | La regla: qué se mide, en qué orden y cuándo alcanza. | – |
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 54 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 20. Mide si reconocés una idea, no si sabés escribir. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Cada caso trae evidencia que no viste y cinco pedidos, uno por criterio: leer la fuente, escribir el informe, resumirlo, contar el riesgo y exponer. Al final hay un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica en casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase o la cuenta tuya que la muestra, y si es correcta. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA (está escrito para que alcance con uno gratuito). Todavía no lo probamos en ningún asistente: puede saltear una regla o equivocarse. Te toma un oral con un caso nuevo, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un prompt para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

**El peso está en los casos y la lista.** Escribir no se mide bien con verdadero o falso: reconocer un buen resumen no es lo mismo que escribirlo. El examen sirve para encontrar qué repasar antes de ponerte a escribir.

Todas menos la última usan los mismos cinco criterios. Salen de [`tramo.json`](../tramo.json): del objetivo (2 y 3), de los contenidos (1 y 4) y de la evaluación sin ayuda (5). Los cinco son **esenciales**:

1. Leer la fuente con sus condiciones.
2. Escribir un hallazgo que se pueda reproducir.
3. Resumir para quien decide.
4. Contar el riesgo sin exagerar ni tranquilizar de más.
5. Exponer, predecir y comprobar.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo. Si un criterio sale marcado para repasar, repasá esas clases antes de seguir.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste. Anotá cuánta confianza tenés en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé primero solo el dato nuevo y explicá tu predicción. Después leé el resto de «Para comparar» y marcá la [lista](lista.md). Una casilla cuenta solo con la frase o la cuenta tuya copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que nombra la lista y probá con el otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente.

Dejá pasar un día antes de marcar tus propios textos. Quien escribió un informe suele completar de memoria lo que falta.

## Cuándo el tramo cuenta como aprobado para vos

Se tienen que cumplir las dos cosas:

- **Los cinco criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado**, por separado: 16 puntos o más de 20, con 2 o más en cada criterio.

No se promedia: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

Los 16 puntos, el mínimo de 2 por criterio y el día de espera son decisiones de diseño de Paths To, no resultados de una investigación. Se van a ajustar cuando haya datos de quienes cursen.

## Qué cubre y qué validás aparte

Cubre lo que podés mostrar por tu cuenta: leer una fuente corta, escribir un informe y un resumen con evidencia nueva, corregir frases sobre el riesgo y exponer un resultado.

**Nadie más tiene que aprobarte.** La regla de arriba dice si podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** el informe de un hallazgo propio en dos versiones, técnica y ejecutiva, publicado con su informe de verificación. Validalo con el prompt de [`validar-proyecto.md`](validar-proyecto.md), que le pegás a tu asistente, o con la lista corta de esa misma página. Después decidís vos si está. No entra en la regla de arriba.
- **La evaluación final, sin ayuda:** escribir un informe con evidencia que no viste, explicar una decisión, predecir el efecto de un cambio y comprobarlo. Son los casos de este kit. Los hacés en voz alta o por escrito y te corregís con la [lista](lista.md).
- **Los desafíos:** problemas sin pasos ni pistas, para practicar. También los validás vos. No frenan «aprobado para vos» ni lo que sigue.

Este kit no muestra si otra persona puede repetir tus pasos. Lo más parecido que podés hacer a solas es dejar pasar unos días y seguirlos al pie de la letra, o pedirle a tu asistente que los siga y diga dónde tuvo que adivinar. Los gráficos aparecen solo en el examen; hacer uno y exponerlo se practica en la clase 7.

## El examen de verdadero o falso

**Qué mide.** Si reconocés una condición, un paso ambiguo, un dato que falta o una frase que exagera cuando los ves en un caso corto. No mide si sabés escribir. Por eso no alcanza solo para aprobar.

**Cómo es un intento.**

- Se sortean 20 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-lec-…`, `vf-rep-…`, `vf-res-…`, `vf-rie-…`, `vf-exp-…`).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **16 puntos o más de 20 y al menos 2 puntos en cada criterio**. Por ejemplo, con las 4 afirmaciones bien en cuatro criterios y, en el quinto, 1 bien y 3 en «No sé», sumás 17. Llegás al total, pero ese criterio queda en 1 y el intento no aprueba.
- Al cerrar el intento se muestran el puntaje por criterio, las clases para repasar y la explicación de cada afirmación que erraste o dejaste en «No sé».
- Si no se aprueba, se repasa y se vuelve a intentar con otro sorteo, mejor otro día. El banco tiene entre 10 y 14 afirmaciones por criterio, así que en un intento seguido vas a volver a ver varias. Si hacés solo lo esencial, el examen pregunta solo por las clases 1, 2 y 3, y hay entre 6 y 10 afirmaciones por criterio: en el segundo intento ya viste, en promedio, entre el 40 % y el 67 % de las que te tocan, y en el tercero, entre el 64 % y el 89 %. Por eso conviene que esperes más de un día.

**¿Conviene adivinar o decir «No sé»?** Un acierto suma 1, un error resta 1 y «No sé» suma 0. Adivinar suma 0 en promedio.

- **Si sabés 16 o más y al menos 2 de cada criterio, te conviene decir «No sé» en el resto:** aprobás seguro. Adivinar puede hacerte perder: con 18, si las 2 que faltan son del mismo criterio y errás las dos, sumás 16 pero ese criterio queda en 0.
- **Si te falta alguna de las dos cosas, con «No sé» no aprobás.** Adivinando podés aprobar por suerte, como mucho la mitad de las veces. Ese resultado no dice que sepas el tema. «No sé» te muestra qué repasar antes de otro intento.

Esta es la probabilidad de aprobar si adivinás todas las que no sabés:

| Sabés | Probabilidad de aprobar adivinando el resto |
|---|---|
| 0 | 2 en 10.000 |
| 10 | entre 4 % y 5 % |
| 12 | entre 10 % y 13 % |
| 14 | entre 23 % y 33 % |
| 16 | entre 31 % y 69 % |
| 17 | entre 50 % y 88 % |
| 18 | entre 75 % y 100 % |

El número más bajo vale cuando las que no sabés se juntan en la menor cantidad posible de criterios. El más alto, cuando están repartidas lo más parejo posible entre los cinco. Las cuentas suponen que cada afirmación adivinada sale bien la mitad de las veces y que no errás ninguna de las que sabés. Los valores están redondeados.

**Cómo está escrito el banco.**

- 28 afirmaciones verdaderas y 26 falsas: 5 y 5 en cada criterio, salvo en el último, que tiene 8 y 6.
- Cada una se apoya en un caso corto o en una frase citada. Ninguna depende de una palabra como «siempre» o «nunca», y las verdaderas y las falsas tienen un largo parecido, para que no se respondan por la forma.
- Las explicaciones dicen por qué y qué clase repasar.

## Fuentes

- Evaluar escritura con textos que tengan una situación y un lector, y con más de una medida: Conference on College Composition and Communication (2022), [Writing Assessment: A Position Statement](https://cccc.ncte.org/cccc/resources/positions/writingassessment). Es la posición de una asociación de docentes de escritura de Estados Unidos.
- Puntaje con descuento por error y la opción de no responder: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904); Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x). El resumen de Frary aclara que este puntaje no se recomienda para la mayoría de las pruebas de clase, y que quien sabe algo y no contesta suele sacar menos. Acá se usa para distinguir «no lo sé» de un error, y es una decisión propia.
- Rúbrica, niveles y devolución por criterio: ver «De dónde sale» en la [lista](lista.md).
- Recuperar de memoria y espaciar los intentos (por eso la variante va otro día): Carpenter, Pan y Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). Apoya espaciar la práctica; no fija que tenga que ser un día.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://link.springer.com/article/10.1007/s10648-019-09510-3), encontraron que corregirse entre pares ayuda, en promedio, frente a no evaluar, y no encontraron una diferencia significativa frente a la autoevaluación. Una lista propia puede dar falsa seguridad: por eso cada casilla pide su evidencia.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). Encuentra efectos positivos en promedio, y también que los programas a ritmo propio suelen bajar la cantidad de gente que termina en cursos universitarios. No prueba este umbral.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda; uno con límites lo atenuó en ese estudio, hecho en clases de matemática: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/). Por eso el examinador es opcional y no decide.
- Comprobar sin ayuda lo que se practicó con ayuda: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 6.
