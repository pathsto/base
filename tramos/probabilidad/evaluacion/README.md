# Evaluación de Probabilidad y estadística

Cuatro piezas para comprobar lo aprendido en el tramo, sin profesor, y esta página, que dice cómo se combinan. Los casos se hacen en papel, con una calculadora común, y ninguna pieza exige un servicio pago. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién corrige |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 50 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 20. Mide si reconocés una idea, no si la sabés usar. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Cada uno trae un aviso, un sorteo y un informe, con cinco preguntas, una por criterio. Al final hay un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica en casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase o la cuenta tuya que la muestra. | Vos u otra persona |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA (está escrito para que alcance con uno gratuito). Todavía no lo probamos en ningún asistente: puede saltear una regla o equivocarse en una cuenta. Le pide que te tome un oral con casos nuevos, repregunte y te dé una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |

Todas usan los mismos cinco criterios. Salen de los objetivos y de la evaluación sin ayuda de [`tramo.json`](../tramo.json); la [lista](lista.md) dice de dónde sale cada uno. Los cinco son **esenciales**:

1. Calcular una probabilidad y decir qué supone (clases 1 a 6).
2. Elegir un umbral y defenderlo (clases 7 y 8).
3. Leer un intervalo (clases 12, 13 y 15).
4. Separar lo que un informe sostiene de lo que no (clases 11, 14, 16 y 17).
5. Predecir un cambio y comprobarlo (clases 5, 9, 10 y 12).

La clase 18 repasa los cinco.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo. Si no llegás, repasá las clases que nombra el resultado y dejá pasar al menos un día antes de otro intento.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes, con papel y calculadora, y guardá lo que escribiste. Anotá cuánta confianza tenés en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Mirá primero solo el dato nuevo y escribí si encaja con tu predicción. Después leé el resto de «Para comparar» y marcá la [lista](lista.md). Una casilla cuenta solo con tu frase o tu cuenta copiada al lado. Al final, compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que nombra la lista y probá con el otro caso, con el examinador o con un caso que te escriba otra persona. Para la regla de abajo hacen falta un caso y su variante, los dos con los cinco criterios: si uno falló, resolvé el otro par. Repetir un caso que ya comparaste sirve para practicar, pero no cuenta. Si ya usaste los cuatro, hace falta que otra persona te escriba un caso y una variante.

El examinador sirve para practicar más y para que alguien te repregunte, pero no reemplaza a la lista ni decide nada.

## Cuándo el tramo cuenta como aprobado para vos

El tramo cuenta como aprobado para vos cuando se cumplen las dos cosas:

- **Los cinco criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado**, por separado: 16 puntos o más de 20 y al menos 2 puntos en cada criterio.

No se promedia: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

Los 16 puntos, el mínimo de 2 por criterio, el día de espera y que alcance con un caso y su variante son decisiones de diseño de Paths To, no resultados de una investigación. Se van a revisar cuando haya datos de quienes cursen.

**«Aprobado para vos» y aprobar el tramo en el camino son dos cosas distintas.** La primera es la regla de arriba: dice si estás listo o lista para seguir, y hoy se puede cumplir. La segunda pide también los desafíos, el proyecto y el oral. Como no hay desafíos publicados, nadie puede aprobar todavía el tramo.

## Qué cubre y qué no reemplaza

Cubre lo que podés mostrar por tu cuenta con papel y calculadora: armar la tabla de un aviso, elegir un umbral, leer un intervalo, encontrar qué parte de un informe se sostiene y predecir un cambio.

No reemplaza nada de lo que hace falta para aprobar el tramo en el camino, según [`tramo.json`](../tramo.json) y la [guía de desafíos](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 1:

- **Los cuatro desafíos** que prevé el plan. Un desafío es un problema sin pasos ni pistas, que muestra si dominás una unidad. Todavía no hay ninguno publicado. Cuando los haya, sus pruebas automáticas también van a contar para «aprobado para vos».
- **El proyecto:** un informe de hasta dos páginas que responde una pregunta con datos públicos. Lo tienen que revisar dos pares que hayan aprobado el tramo y quien mantiene el camino. Todavía no hay pares que lo hayan aprobado, y falta decidir quién revisa los primeros proyectos.
- **El examen escrito sin asistencia.** Los casos piden lo mismo y sirven para prepararlo, pero acá te corregís vos.
- **El oral sin asistencia**, con otra persona: resolver parte de un desafío al azar, explicar una decisión, predecir el efecto de un cambio y comprobarlo. Suma preguntas de otros tramos o de otras unidades de este.

Los casos tampoco tocan todas las clases. Contar casos, «al menos uno», la segunda prueba, la mediana y el valor p aparecen sobre todo en el examen. Armar un intervalo y usar la hoja de cálculo casi no se comprueban acá: los muestra el proyecto, que pide la diferencia con su intervalo y la hoja o el programa. Por eso el examen tiene un mínimo por criterio, y aun así un intento sortea 20 afirmaciones y no toca todo.

## El examen de verdadero o falso

**Qué mide.** Si reconocés por qué grupo hay que dividir, qué umbral cuesta menos, qué permite decir un intervalo o qué le falta a una conclusión cuando los ves en un caso corto. No mide si sabés armar la cuenta desde cero ni defender una decisión: para eso están los casos y la lista. Por eso no alcanza solo para aprobar.

**Cómo es un intento.**

- Se sortean 20 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-cal-…`, `vf-umb-…`, `vf-int-…`, `vf-inf-…`, `vf-cam-…`).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **16 puntos o más de 20 y al menos 2 puntos en cada criterio**. Por ejemplo, con las 4 afirmaciones bien en cuatro criterios y, en el quinto, 1 bien y 3 en «No sé», sumás 17. Llegás al total, pero ese criterio queda en 1 y el intento no aprueba.
- Al cerrar el intento se muestran el puntaje por criterio y la respuesta y la explicación de cada afirmación que erraste o contestaste con «No sé». Las explicaciones nombran la clase para repasar. Un criterio con menos de 2 puntos se marca para repasar, y alcanza con uno para que el intento no apruebe.
- Si no se aprueba, se repasa y se vuelve a intentar con otro sorteo. El banco tiene 10 afirmaciones por criterio: si repetís enseguida, varias se repiten y el resultado dice menos.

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

- 25 afirmaciones verdaderas y 25 falsas, 5 y 5 en cada criterio. En promedio, unas y otras tienen un largo parecido.
- Cada una trae los datos que hacen falta para decidirla y tiene una sola respuesta defendible. Podés usar papel y calculadora.
- Las explicaciones dicen por qué, con la cuenta o la razón, y qué clase repasar.

## Fuentes

- Puntaje con descuento por error en exámenes de verdadero o falso: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904). No hay acuerdo sobre usarlo: Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), explica el método y advierte que suele verse como poco adecuado para la mayoría de las pruebas de aula, y que quien sabe algo y no contesta tiende a sacar menos. Acá se usa para que «No sé» sea una respuesta honesta en una prueba que se puede repetir.
- Recuperar de memoria y espaciar los intentos (por eso la variante va otro día): Carpenter, Pan y Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). Es base para practicar así, no una prueba de que un día sea la espera justa.
- Cotejar con otra persona: Double, McGrane y Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://link.springer.com/article/10.1007/s10648-019-09510-3), encontraron un efecto positivo en promedio frente a no evaluar, y no una diferencia significativa frente a la autoevaluación.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). Reúne 108 evaluaciones con cursos de universidad y escuela, y advierte que los programas de ritmo propio suelen bajar la proporción de personas que terminan los cursos universitarios. No prueba este umbral ni el estudio en soledad.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda; uno con límites lo atenuó en ese estudio: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.

Los casos, los datos y las afirmaciones son propios y ficticios.
