# Evaluación de Cómo funcionan los modelos de IA

Cinco piezas para comprobar lo aprendido en el tramo, sin profesor, y esta página, que dice cómo se combinan. Ninguna exige un servicio pago. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién corrige |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 62 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 20. Mide si reconocés una idea, no si la sabés usar. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Cada caso trae los datos de un modelo chico y cinco preguntas, una por criterio, y al final un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica en casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase o la cuenta tuya que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional, y todavía sin probar.** Un texto para pegar en el chat de tu propio asistente de IA. Le pide que te tome un oral con casos nuevos, repregunte y te dé una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un prompt para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

Todas menos la última usan los mismos cinco criterios. Salen de los objetivos, los contenidos, lo que pide el proyecto y la evaluación sin ayuda de [`tramo.json`](../tramo.json); la [lista](lista.md) dice de dónde sale cada uno. Los cinco son **esenciales**:

1. Predecir el próximo token (clases 1 a 5 y 14).
2. Medir el error en lo que no vio (clases 5 a 8).
3. Seguir qué entra del contexto y qué hace el modelo con eso (clases 9 a 15).
4. Proponer una causa y una prueba que la distinga (clases 13 a 15).
5. Decidir con la medida y predecir un cambio (clases 5, 15 y 16).

La clase 17 repasa los cinco.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo. Si no llegás, repasá las clases que nombra el resultado y dejá pasar al menos un día antes de otro intento.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes, con papel, calculadora y la [tabla de sorpresas](../clases/05-cuanto-se-equivoca/tabla-de-sorpresas.md) de la clase 5, y guardá lo que escribiste. Anotá cuánta confianza tenés en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé primero solo el dato nuevo, y escribí si acertaste y por qué. Después leé el resto de «Para comparar» y marcá la [lista](lista.md). Una casilla cuenta solo con tu frase o tu cuenta copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que nombra la lista y probá con el otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente. Para la regla de abajo hacen falta un caso y su variante, los dos con los cinco criterios: si uno falló, resolvé el otro par. Repetir enseguida un caso que ya comparaste sirve para practicar, pero no cuenta. Si ya usaste los cuatro, pedile a tu asistente un caso nuevo y su variante, con los mismos cinco criterios, o esperá unas semanas y volvé a resolver un par sin mirar lo que habías escrito. Las dos formas cuentan. Si hacés solo lo esencial, no uses B y B2: pedile a tu asistente un caso nuevo y su variante sobre las clases 5, 14 y 15, o esperá unas semanas y volvé a resolver A y A2.

El examinador sirve para practicar más y para que alguien te repregunte, pero no reemplaza a la lista ni decide nada. **Todavía no lo probamos en ningún asistente.** Puede saltearse una regla, darte una pista o equivocarse en una cuenta: si algo no te cierra, rehacé la cuenta y quedate con la lista.

## Cuándo el tramo cuenta como aprobado para vos

El tramo cuenta como aprobado para vos cuando se cumplen las dos cosas:

- **Los cinco criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado**, por separado: 16 puntos o más de 20 y al menos 2 puntos en cada criterio.

No se promedia: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

Los 16 puntos, el mínimo de 2 por criterio, el día de espera y que alcance con un caso y su variante son decisiones de diseño de Paths To, no resultados de una investigación. Se van a revisar cuando haya datos de quienes cursen.

**Nadie más tiene que aprobarte.** La regla de arriba dice si podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** un modelo de lenguaje muy chico, entrenado en tu máquina, con su ficha y su informe. Validalo con el prompt de [`validar-proyecto.md`](validar-proyecto.md), que le pegás a tu asistente, o con la lista corta de esa misma página. Después decidís vos si está. No entra en la regla de arriba.
- **La evaluación final, sin ayuda:** predecir con una tabla nueva, medir el error, proponer una causa con su prueba y predecir un cambio. Son los casos de este kit. Los hacés en voz alta o por escrito y te corregís con la [lista](lista.md).
- **Los desafíos:** problemas sin pasos ni pistas, para practicar. También los validás vos. No frenan «aprobado para vos» ni lo que sigue.

## Qué no cubre

- **No pide programar ni entrenar.** Todo se resuelve en papel. Lo que construís con un programa se muestra en el proyecto.
- **Un caso y su variante no preguntan por cada clase.** Los casos A y A2 preguntan por la ventana; B y B2, por la atención y las unidades. Si hacés la versión completa y podés, hacé los dos. Partir un texto en tokens o comparar vectores de vecinas, por ejemplo, aparecen solo en el examen de verdadero o falso. Por eso el examen tiene un mínimo por criterio, y aun así un intento sortea 20 afirmaciones y no toca todo.
- **Los modelos de los casos son de juguete.** Sus tablas entran en una hoja y las causas se pueden separar con una prueba corta. Con un modelo grande muchas veces no se ven ni los números ni el entrenamiento, y hay causas que no se pueden separar.
- **Nadie comprueba tu prueba por vos.** Podés dar por buena una que da lo mismo con las dos causas. La lista pide escribir los dos resultados esperados para que se note. Volvé a leerla otro día antes de darla por buena.

## El examen de verdadero o falso

**Qué mide.** Si reconocés de dónde sale una probabilidad, un error mal medido, algo que no entró en la cuenta, una prueba que no separa dos causas o una comparación que no alcanza, cuando lo ves en un ejemplo corto. No mide si sabés hacer la cuenta completa ni proponer una causa: para eso están los casos y la lista. Por eso no alcanza solo para aprobar.

**Cómo es un intento.**

- Se sortean 20 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-pre-…`, `vf-med-…`, `vf-ctx-…`, `vf-cau-…`, `vf-dec-…`).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **16 puntos o más de 20 y al menos 2 puntos en cada criterio**. Por ejemplo, con las 4 afirmaciones bien en cuatro criterios y, en el quinto, 1 bien y 3 en «No sé», sumás 17. Llegás al total, pero ese criterio queda en 1 y el intento no aprueba.
- Al cerrar el intento se muestran el puntaje por criterio y la respuesta y la explicación de cada afirmación que erraste o contestaste con «No sé». Las explicaciones nombran la clase para repasar. Un criterio con menos de 2 puntos se marca para repasar, y alcanza con uno para que el intento no apruebe.
- Si no se aprueba, se repasa y se vuelve a intentar con otro sorteo. El banco tiene entre 10 y 20 afirmaciones por criterio: si repetís enseguida, varias se repiten y el resultado dice menos. Si hacés solo lo esencial, el examen pregunta solo por las clases 5, 14 y 15, y hay entre 6 y 11 afirmaciones por criterio: en el segundo intento ya viste, en promedio, entre el 36 % y el 67 % de las que te tocan, y en el tercero, entre el 60 % y el 89 %. Por eso conviene que esperes más de un día.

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

- 30 afirmaciones verdaderas y 32 falsas: mitad y mitad en cada criterio, salvo en el tercero, que tiene 9 y 11.
- Cada una da los datos que hacen falta para decidirla y tiene una sola respuesta defendible.
- Las explicaciones dicen por qué, con la cuenta o el motivo, y qué clase repasar.

## Fuentes

- Puntaje con descuento por error en exámenes de verdadero o falso: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904). No hay acuerdo sobre usarlo: Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), explica el método y advierte que suele verse como poco adecuado para la mayoría de las pruebas de aula, y que quien sabe algo y no contesta tiende a sacar menos. Acá se usa para que «No sé» sea una respuesta honesta en una prueba que se puede repetir.
- Recuperar de memoria y espaciar los intentos (por eso la variante va otro día): Carpenter, Pan y Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). Es base para practicar así, no una prueba de que un día sea la espera justa.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://link.springer.com/article/10.1007/s10648-019-09510-3), encontraron que corregirse entre pares ayuda, en promedio, frente a no evaluar, y no encontraron una diferencia significativa frente a la autoevaluación. Una lista propia puede dar falsa seguridad: por eso cada casilla pide su evidencia.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). Reúne 108 evaluaciones con cursos de universidad y escuela, y advierte que los programas de ritmo propio suelen bajar la proporción de personas que terminan los cursos universitarios. No prueba este umbral ni el estudio en soledad.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda; uno con límites lo atenuó en ese estudio: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.
