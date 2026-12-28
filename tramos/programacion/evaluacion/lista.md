# Lista para cotejar Resolución de problemas y programación

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md), una práctica con un problema nuevo o el [examinador](examinador.md), un oral de práctica opcional con tu propio asistente que no decide si aprobaste:

- **Solo o sola:** a partir de lo que escribiste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase, la fila o la cuenta tuya que la prueba**. Lo que se dijo en general, sin usar el caso, no cuenta.
3. **Si la cuenta, la traza o el hecho están mal, la casilla no se marca**, aunque la frase esté. Compará los resultados con los de «Para comparar».
4. **Otro plan, otro contraejemplo, otra función u otra razón también valen.** No importa que no se parezcan a los de «Para comparar». Tienen que cumplir lo que pide la casilla y tener lo que ahí dice «No puede faltar».
5. Cuenta lo que escribiste antes de leer «Para comparar». Si lo corregiste después, no vale para este intento. Hay dos excepciones: lo que escribís con el dato nuevo, si lo hiciste antes de leer el resto, y los resultados de probar tu función, sin cambiarla, con la tabla de pruebas.
6. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, por largo ni por escribir una función más corta. Un signo olvidado en papel no baja una casilla si se entiende qué hace cada línea.

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los cinco criterios son esenciales.** Para dar el tramo por aprobado para vos, los cinco tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

<!-- con-niveles
**Si hacés solo lo esencial, usá el caso A y su variante, A2.** B y B2 piden también clases para profundizar: son para la versión completa. Si algo queda en «todavía no», no sigas con B: repasá y pedile a tu asistente un caso nuevo y su variante sobre las clases 10 a 13, con los mismos cinco criterios. O esperá unas semanas y volvé a resolver A y A2 sin mirar lo que habías escrito. Las dos formas cuentan, siempre que el caso y su variante sean en días distintos.
-->

**El proyecto va aparte.** Lo validás vos con [este prompt o su lista corta](validar-proyecto.md), y decidís vos. Los desafíos son para practicar: no frenan esta regla.

## 1. Entender el problema y planear · esencial

Logrado:

- [ ] Calculé a mano la respuesta de la entrada dada, con la cuenta a la vista, y es la que pide la regla. <!-- c01 -->
- [ ] Resolví también la entrada límite del caso y dije por qué da eso. <!-- c02 -->
- [ ] Escribí un plan en pasos, sin código, que dice qué se recuerda o se marca, y siguiéndolo se llega a los dos resultados. <!-- c03 -->

Destacado:

- [ ] Nombré un dato del enunciado que no hace falta y dije por qué la respuesta es la misma sin él. <!-- c04 -->

## 2. Seguir código ajeno y predecir la salida · esencial

Logrado:

- [ ] Hice por lo menos una fila por vuelta, sin saltear ninguna, con el valor de cada variable al terminarla, y todos los valores son correctos. <!-- c05 -->
- [ ] Dije qué devuelve, y es lo que sale de la última fila. <!-- c06 -->
- [ ] Calculé aparte lo que pide la regla y dije si coincide. <!-- c07 -->

Destacado:

- [ ] Expliqué qué tiene esa entrada para que el error de la función no se note. <!-- c08 -->

## 3. Encontrar el contraejemplo más corto · esencial

Logrado:

- [ ] Di una entrada permitida con la que la función falla, con lo esperado según la regla y lo que devuelve. Las dos cuentas están bien y dan distinto. <!-- c09 -->
- [ ] Tiene el menor tamaño posible: el que dice «Para comparar» o, en otro problema, uno para el que ningún tamaño menor falla. <!-- c10 -->
- [ ] Expliqué por qué no falla con ninguna entrada más corta, con un motivo que cubre todos los tamaños menores. <!-- c11 -->

Destacado:

- [ ] Dije qué tienen en común todas las entradas de ese tamaño que fallan, no solo la mía. <!-- c12 -->

## 4. Escribir o corregir una función corta · esencial

Logrado:

- [ ] Escribí la función entera. Tal como la escribí, da lo esperado en todas las pruebas de la tabla del caso, y no encontré una entrada permitida con la que falle. <!-- c13 -->
- [ ] La seguí a mano con mi contraejemplo, con las cuentas a la vista, y ahora da lo esperado. <!-- c14 -->
- [ ] La seguí con otras dos entradas, una de ellas límite, con lo esperado escrito antes, y coincide. <!-- c15 -->

Destacado:

- [ ] Mostré un arreglo que parece bueno y falla, con una entrada que lo prueba. <!-- c16 -->

## 5. Defender por qué cumple y predecir un cambio · esencial

Logrado:

- [ ] Defendí la función con una razón que vale para cualquier entrada permitida: qué es cierto al empezar, por qué cada vuelta lo conserva y qué dice al terminar, u otro argumento que cubra todos los casos. <!-- c17 -->
- [ ] Escribí la predicción del cambio, con un resultado concreto y su motivo, **antes** de ver el dato nuevo. <!-- c18 -->
- [ ] Con el dato, antes de leer el resto, dije si acerté y expliqué, siguiendo las vueltas, de dónde sale ese resultado. <!-- c19 -->

Destacado:

- [ ] Dije qué no muestra esa corrida: qué afirmación más general queda sin probar. <!-- c20 -->

Una predicción equivocada no baja el criterio si la explicación posterior encuentra dónde se separó de lo que pasa.

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Entender y planear | 10 · Variables y seguimiento; 12 · Bucles y contadores; 13 · Funciones para descomponer. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 1 · Cuatro pasos para un problema que no conocés; 2 · Partir el problema; 3 · Qué datos importan; 5 · Un robot que obedece al pie de la letra; 6 · Elegir y repetir |
| 2. Seguir código ajeno | 10 · Variables y seguimiento; 12 · Bucles y contadores; 13 · Funciones para descomponer. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 8 · Una máquina de casilleros; 9 · Qué instrucción sigue |
| 3. El contraejemplo más corto | 11 · Condiciones como proposiciones; 12 · Bucles y contadores. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 4 · Hasta dónde vale la respuesta; 14 · Pruebas que buscan contraejemplos |
| 4. Escribir o corregir | 11 · Condiciones como proposiciones; 12 · Bucles y contadores; 13 · Funciones para descomponer. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 15 · Depurar por hipótesis |
| 5. Defender y predecir | 12 · Bucles y contadores. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 4 · Hasta dónde vale la respuesta; 7 · Buscar y ordenar cartas; 16 · Repaso integrador: un problema nuevo |

<!-- con-niveles Para profundizar: la--><!-- sin-niveles -->La<!-- /sin-niveles --> clase 16 mezcla los cinco: sirve para volver a practicar antes de otro caso.

## De dónde sale

- Los criterios 1, 2 y 4 salen de la evaluación sin ayuda de [el programa del tramo](../tramo.json): explicar el plan, trazar a mano código ajeno y escribir una variante. El 5 sale de lo que pide el oral: justificar una decisión y predecir el efecto de un cambio antes de comprobarlo. El 3 sale del segundo objetivo de «entender»: usar una predicción y un caso límite para localizar un error y comprobar la corrección.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de esa misma guía, sección 10.
- Que haya que mostrar la traza y la razón, además de una función que pase las pruebas, es una decisión propia. Va con lo que encontró una revisión de herramientas de corrección automática de programas: su devolución muchas veces se limita a si las pruebas pasaron y en qué difiere la salida. Messer y colegas (2024), [Automated Grading and Feedback Tools for Programming Education](https://doi.org/10.1145/3636515).
- Decir qué faltó y qué repasar, en lugar de dar solo una nota, sigue a Hattie y Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487): el tipo de devolución y la manera de darla cambian su efecto.
