# Desafío 1 · Resolver y explicar con los cuatro pasos

Cubre las clases 1 a 4 y se resuelve con lo visto hasta la 4.

**Usa clases para profundizar en todo el desafío:** la 1, la 2, la 3 y la 4. Las cuentas son sumas, así que podés intentarlo aunque hayas hecho solo las esenciales. Si te trabás al buscar la regla general, dejalo para cuando hagas esas clases. Es para practicar y no frena nada.

Resolvés un problema nuevo con los cuatro pasos de Pólya: entender, planear, ejecutar y mirar atrás. Escribís cada respuesta con su razón y validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: tus clases.** Podés releer las clases 1 a 4. El asistente entra recién para validar.
- **Dónde se hace.** En papel. Para validar con un agente vas a tener que pasar tu trabajo a texto.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar cuando quieras y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 5 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Un almacén arma pilas de latas en la vidriera, con estas reglas:

1. Cada fila tiene **exactamente una lata más** que la fila de arriba.
2. Una pila tiene **dos filas o más**. La fila de arriba tiene una lata o más: no hace falta que termine en una sola.
3. Se usan **todas** las latas del pedido. No sobra ni falta ninguna.
4. Una pila se escribe con las latas de cada fila, de arriba hacia abajo. `4, 5, 6` es una pila de tres filas que usa 15 latas. Dos pilas son la misma si se escriben igual.

Cada lata pesa 400 gramos. En la vidriera entra cualquier pila, por alta o ancha que sea.

## Qué hay que hacer

Antes de cada cuenta, anotá qué esperás. Esa predicción es para vos: no se valida.

**1. Entender y planear.** Escribí qué hay que encontrar en la parte 2 y qué dato del caso no cambia la respuesta. Después escribí cómo vas a separar las posibilidades para no saltearte ninguna.

**2. Treinta latas.** Escribí **todas** las pilas que usan exactamente 30 latas. Explicá por qué no falta ninguna.

**3. Cuatro filas.** El encargado dice: «Con cuatro filas puedo usar justo cualquier cantidad par de latas, desde 10». Decidí si tiene razón. Escribí con qué cantidades se puede armar una pila de cuatro filas y con cuáles no, y explicá por qué vale para cualquier cantidad, también para las que no probaste.

**4. Mirar atrás: qué anotar.** El almacén desarma las pilas a la noche y quiere volver a armarlas iguales. Hay dos cuadernos posibles:

- **Cuaderno A:** guarda solo el total de latas.
- **Cuaderno B:** guarda el total de latas y cuántas había en la fila de abajo.

Para cada cuaderno, decidí si alcanza para reconstruir **cualquier** pila, y mostrá por qué.

## Qué tenés que lograr

1. **Entendiste y planeaste.** Decís qué se busca, qué dato sobra y cómo separás las posibilidades.
2. **La lista de 30 está completa y defendida.** Están todas las pilas, no hay ninguna de más, y tu razón cubre también las cantidades de filas que descartaste.
3. **La regla de cuatro filas vale para cualquier cantidad.** Dice exactamente cuáles sirven, y explica por qué esas se pueden armar y por qué las otras no.
4. **La decisión sobre los cuadernos tiene prueba.** Si un cuaderno no alcanza, mostrás dos pilas que lo prueban. Si alcanza, das una razón que vale para cualquier pila.

## Qué entregás

Un solo texto con las cuatro partes numeradas. Escribí las pilas con números y comas, como `4, 5, 6`. Un dibujo ayuda a pensar, pero contá con palabras lo que muestra.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con un dato concreto de tu trabajo. Si falta algo, te nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que comprobó algo que no comprobó o aprobar de más. No le creas sin mirar:

- **Una pila** la comprobás sumando sus filas y mirando que cada una tenga una lata más que la de arriba.
- **Si dice que te falta una pila,** no te la va a mostrar. Volvé a la cantidad de filas que te nombre y hacé la cuenta de nuevo.
- **Si dice que una razón no alcanza,** pedile un caso que esa razón deje sin explicar, y comprobalo en papel.
- Hacelo también cuando diga «logrado»: pedile el dato en el que se basó.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae la lista, una explicación de cada parte y cómo decidir si la tuya alcanza. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No sabés por dónde empezar la lista.** Resolvé antes uno chico: todas las pilas de 9 latas. Después preguntate qué elegiste primero en cada una. Volvé a la [lectura 1 de la clase 2](../../clases/02-partir-el-problema/lectura-1.md).
- **Tenés varias pilas y no sabés si falta alguna.** Hacé una fila por cada posibilidad de tu plan, también por las que no salen, y anotá el motivo. Buscá a partir de dónde ya no puede salir ninguna.
- **Probaste muchas cantidades con cuatro filas y no encontrás la regla.** Ordenalas de menor a mayor y mirá qué le pasa al total cuando agregás una lata a cada fila. Volvé a la [lectura 1 de la clase 4](../../clases/04-hasta-donde-vale/lectura-1.md).
- **No sabés cómo probar que un cuaderno no alcanza.** Buscá dos pilas distintas que dejen escrito lo mismo. Volvé a la [lectura 2 de la clase 3](../../clases/03-que-datos-importan/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, las preguntas y las soluciones son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
