# Lista para cotejar Cómo funcionan los modelos de IA

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md), una práctica con un caso nuevo o el [examinador](examinador.md), un oral de práctica opcional con tu propio asistente que no decide si aprobaste:

- **Solo o sola:** a partir de lo que escribiste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase o la cuenta tuya que la prueba**. Una casilla sin frase ni cuenta no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu respuesta es distinta de la de «Para comparar», buscá en la tuya lo que dice **No puede faltar**, con otras palabras o por otro camino. Vale si sale de los datos del caso. Una causa o una prueba distintas valen igual si cumplen las casillas del criterio 4.
4. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni cantidad de cuentas. Un error chico de redondeo no baja una casilla. Una cuenta mal planteada sí, aunque el resultado se parezca.

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado». En los criterios 1 a 4 tiene que salir de vos, sin que te lo pidan; en el 5, el caso lo pregunta y cuenta la respuesta. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los cinco criterios son esenciales.** Para dar el tramo por aprobado para vos, los cinco tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

<!-- con-niveles
**Si hacés solo lo esencial, usá el caso A y su variante, A2.** B y B2 piden también clases para profundizar: son para la versión completa. Si algo queda en «todavía no», no sigas con B: repasá y pedile a tu asistente un caso nuevo y su variante sobre las clases 5, 14 y 15, con los mismos cinco criterios. O esperá unas semanas y volvé a resolver A y A2 sin mirar lo que habías escrito. Las dos formas cuentan, siempre que el caso y su variante sean en días distintos.
-->

**El proyecto va aparte.** Lo validás vos con [este prompt o su lista corta](validar-proyecto.md), y decidís vos. Los desafíos son para practicar: no frenan esta regla.

## 1. Predecir el próximo token · esencial

Logrado:

- [ ] Mostré la cuenta que lleva de la fila, o de los puntajes, a las probabilidades, dividiendo por el total. <!-- c01 -->
- [ ] Dije qué sale con la más probable y qué número lo decide. <!-- c02 -->
- [ ] Dije qué sale en el sorteo, con las sumas acumuladas y la primera que supera el número. <!-- c03 -->

Destacado:

- [ ] Sin que me lo pidieran, dije qué no asegura esa probabilidad, o qué cambio no movería la respuesta y por qué. <!-- c04 -->

## 2. Medir el error en lo que no vio · esencial

Logrado:

- [ ] Usé la probabilidad que tenía cada token que de verdad siguió, con la misma regla para todos y sin saltear ninguno de los que correspondía medir. <!-- c05 -->
- [ ] Busqué la sorpresa de cada uno y dividí la suma por la cantidad de tokens medidos. <!-- c06 -->
- [ ] Comparé el promedio con una referencia o con otro modelo en los mismos tokens, y dije cuál predice mejor. <!-- c07 -->

Destacado:

- [ ] Sin que me lo pidieran, dije qué token decide el resultado, o qué no alcanza a mostrar esa medida. <!-- c08 -->

## 3. Seguir qué entra del contexto y qué hace el modelo con eso · esencial

Logrado:

- [ ] Dije qué partes del texto entran en la cuenta del modelo y cuáles no, si alguna queda afuera. <!-- c09 -->
- [ ] Hice la cuenta del caso (tokens, filas, pesos o unidades) paso por paso. <!-- c10 -->
- [ ] Decidí si la afirmación se sostiene o no, con un número mío o con la regla del modelo que lo muestra. <!-- c11 -->

Destacado:

- [ ] Sin que me lo pidieran, dije qué tendría que cambiar en el modelo, en la ventana o en el texto para que el resultado fuera otro. <!-- c12 -->

## 4. Proponer una causa y una prueba que la distinga · esencial

Logrado:

- [ ] Propuse una causa que lleva a la salida que se vio y nombré el dato del caso que la apoya. <!-- c13 -->
- [ ] Propuse otra causa que lleva a la misma salida. <!-- c14 -->
- [ ] Describí una prueba y escribí qué resultado espero con cada causa. Los dos resultados son distintos. <!-- c15 -->

Destacado:

- [ ] Sin que me lo pidieran, di una tercera causa, una prueba que parece servir y no las separa, o lo que queda sin probar aunque salga lo que espero. <!-- c16 -->

## 5. Decidir con la medida y predecir un cambio · esencial

Logrado:

- [ ] Decidí con las cuentas del caso y dije qué dato me haría cambiar. <!-- c17 -->
- [ ] Escribí la predicción del cambio, con su motivo, **antes** de ver el dato nuevo. <!-- c18 -->
- [ ] Con el dato, dije si acerté y expliqué la diferencia o la coincidencia. <!-- c19 -->

Destacado:

- [ ] Dije qué no demuestra el dato. <!-- c20 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Predecir el próximo token | 5 · Medir cuánto se equivoca; 14 · De completar a responder. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 1 · Adivinar qué sigue; 2 · Del texto a los tokens; 3 · Contar para predecir; 4 · Elegir el próximo token; y, si te trabaste al pasar de puntajes a probabilidades, 7 · Entrenar la tabla de pares |
| 2. Medir el error | 5 · Medir cuánto se equivoca. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 6 · Ajustar un número con el error; 7 · Entrenar la tabla de pares; 8 · Memorizar no es aprender |
| 3. Qué entra del contexto | 14 · De completar a responder, sobre todo si fallaste en qué texto entra; 15 · Por qué inventa. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 13 · La ventana de contexto y su costo, si fallaste en qué texto entra; 10 · Atención: qué mirar del contexto y 12 · El modelo completo y sus parámetros, si fallaste en los pesos o la suma de los values; 11 · Capas: combinar señales, si fallaste en las unidades; 9 · Palabras como vectores, que se pregunta solo en el examen |
| 4. Causa y prueba | 14 · De completar a responder; 15 · Por qué inventa. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 13 · La ventana de contexto y su costo |
| 5. Decisión y predicción | 5 · Medir cuánto se equivoca; 15 · Por qué inventa. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 16 · Medir un modelo |

<!-- con-niveles Para profundizar: la--><!-- sin-niveles -->La<!-- /sin-niveles --> clase 17 · Repaso integrador mezcla los cinco: sirve para volver a practicar antes de otro caso.

## De dónde sale

- Los criterios 1, 2 y 4 salen de la evaluación sin ayuda de [el programa del tramo](../tramo.json): predecir el próximo token con una tabla nueva, calcular el error en un caso no visto, y proponer una causa y la prueba que la distinguiría de otra. El 5 sale de la misma evaluación (predecir el efecto de un cambio y comprobarlo) y del objetivo de medir cuánto se equivoca un modelo antes de confiar en él. El 3 sale de los contenidos: vectores, atención, capas y ventana de contexto.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de esa misma guía, sección 10.
- Decir qué faltó y qué repasar es una decisión de diseño. Hattie y Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487), muestran que el efecto de una devolución depende de su tipo y de cómo se da.
