# Evaluación de Pensamiento crítico

Seis piezas para comprobar lo aprendido en el tramo, sin profesor. Ninguna exige un servicio pago. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién corrige |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 53 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 20. Mide si reconocés una idea, no si la sabés usar. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Cada caso trae cinco preguntas, una por criterio, y al final un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica en casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase tuya que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA (está escrito para que alcance con uno gratuito). Todavía no lo probamos en ningún asistente: puede saltear una regla o equivocarse. Te toma un oral con casos nuevos, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un prompt para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

Todas menos la última usan los mismos cinco criterios. Los criterios 1, 2 y 5 salen de la evaluación final de [`tramo.json`](../tramo.json), y los criterios 3 y 4, de sus contenidos (fuentes primarias y secundarias, sesgos de confirmación y anclaje, respuestas de un modelo plausibles pero falsas, cómo expresar incertidumbre). Los cinco son **esenciales**:

1. Reconstruir un argumento.
2. Evaluar si las premisas justifican la conclusión.
3. Pesar la evidencia y las fuentes.
4. Detectar sesgos y respuestas plausibles pero falsas.
5. Decidir, predecir y comprobar.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo. Si un criterio sale marcado para repasar, ese intento no aprueba: repasá esas clases y hacé otro.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste. Anotá cuánta confianza tenés en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé «Para comparar» y marcá la [lista](lista.md). Una casilla cuenta solo con la frase tuya copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que nombra la lista y probá con el otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente.

El examinador sirve para practicar más y para que alguien te repregunte, pero no reemplaza a la lista ni decide nada.

## Cuándo el tramo cuenta como aprobado para vos

El tramo cuenta como aprobado para vos cuando se cumplen las dos cosas:

- **Los cinco criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado**, por separado: 16 puntos o más de 20 y al menos 2 puntos en cada criterio.

No se promedia: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

Los 16 puntos de 20 y el mínimo de 2 por criterio son decisiones de diseño de Paths To, no umbrales que la investigación haya fijado. Se van a ajustar cuando haya datos de quienes cursen.

**Nadie más tiene que aprobarte.** La regla de arriba dice si podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** un dossier que contrasta tres afirmaciones (o una sola, en la versión corta) sobre un incidente público con sus fuentes primarias, con su informe. Validalo con el prompt de [`validar-proyecto.md`](validar-proyecto.md), que le pegás a tu asistente, o con la lista corta de esa misma página. Después decidís vos si está. No entra en la regla de arriba.
- **La evaluación final, sin ayuda:** desarmar un argumento que no viste, explicar una decisión, predecir el efecto de un cambio y comprobarlo. Son los casos de este kit. Los hacés en voz alta o por escrito y te corregís con la [lista](lista.md).
- **Los desafíos:** problemas sin pasos ni pistas, para practicar. También los validás vos. No frenan «aprobado para vos» ni lo que sigue.

## El examen de verdadero o falso

**Qué mide.** Si reconocés una conclusión intermedia, una falla, una fuente primaria o un sesgo cuando lo ves en un caso corto. No mide si sabés producir un argumento o defender una decisión: para eso están los casos y la lista. Por eso no alcanza solo para aprobar.

**Cómo es un intento.**

- Se sortean 20 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-rec-…`, `vf-jus-…`, `vf-evi-…`, `vf-ses-…`, `vf-dec-…`).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **16 puntos o más de 20 y al menos 2 puntos en cada criterio**. Por ejemplo, con las 4 afirmaciones bien en cuatro criterios y, en el quinto, 1 bien y 3 en «No sé», sumás 17. Llegás al total, pero ese criterio queda en 1 y el intento no aprueba.
- Al cerrar el intento se muestran el puntaje por criterio y la respuesta y la explicación de cada afirmación que erraste o contestaste con «No sé». Las explicaciones nombran la clase para repasar. Un criterio con menos de 2 puntos se marca para repasar, y alcanza con uno para que el intento no apruebe.
- Si no se aprueba, se repasa y se vuelve a intentar con otro sorteo. Si hacés solo lo esencial, el examen pregunta solo por las clases 1, 2, 3 y 10, y hay entre 6 y 10 afirmaciones por criterio: en el segundo intento ya viste, en promedio, entre el 40 % y el 67 % de las que te tocan, y en el tercero, entre el 64 % y el 89 %. Por eso conviene que esperes más de un día.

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

- 26 afirmaciones verdaderas y 27 falsas: mitad y mitad en cada criterio, salvo en el tercero, que tiene una falsa más.
- Cada una se apoya en un caso corto. Ninguna depende de una palabra como «siempre» o «nunca» para ser falsa, y hay verdaderas que dicen «alcanza» o «demuestra», para que no se respondan por la forma.
- Las explicaciones dicen por qué y qué clase repasar, sin dar la respuesta de otra afirmación.

## Fuentes

- Puntaje con descuento por error y la opción de no responder en exámenes de verdadero o falso: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904); Lesage, Valcke y Sabbe (2013), [Scoring methods for multiple choice assessment in higher education](https://doi.org/10.1016/j.stueduc.2013.07.001); Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x).
- Rúbrica analítica, niveles y devolución por criterio: ver «De dónde sale» en la [lista](lista.md). Las rúbricas ayudan a evaluar con más consistencia si tienen ejemplos y criterios claros: Jonsson y Svingby (2007), [The use of scoring rubrics](https://doi.org/10.1016/j.edurev.2007.05.002).
- Recuperar de memoria y espaciar los intentos (por eso la variante va otro día): Carpenter, Pan y Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). Es buena base para practicar, no prueba de que se transfiera a casos lejanos.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://link.springer.com/article/10.1007/s10648-019-09510-3), encontraron que corregirse entre pares ayuda, en promedio, frente a no evaluar, y no encontraron una diferencia significativa frente a la autoevaluación. Una lista propia puede dar falsa seguridad: por eso cada casilla pide su evidencia.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). Sintetiza programas con acompañamiento; no prueba el umbral concreto ni el autoestudio solo.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda; uno con límites lo atenuó en ese estudio: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/). Por eso el examinador es opcional y no decide.
- Comprobar sin ayuda lo que se practicó con ayuda: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 6.
