# Desafío 2 · Elegir un umbral según la tasa base y el costo de cada error

**Estado: borrador.** Cubre las clases 5 a 8 y se resuelve con lo visto hasta la 8.

**Alcanza con las clases esenciales.** La 6 y la 7 también practican esto, pero son para profundizar: no hacen falta.

Un micrófono avisa qué colmenas están por perder la mitad de sus abejas. Elegís desde qué puntaje conviene que avise en dos campos distintos y defendés la elección. Después validás tu trabajo con un agente o con los resultados para comparar. No hay parte escrita para corregir y no hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la ayuda de tu hoja de cálculo. El asistente entra recién para validar.
- **Dónde se hace.** Con papel y calculadora alcanza. Si preferís, usá una hoja de cálculo o la consola de [python.org/shell](https://www.python.org/shell/), que es gratis y no pide cuenta.
- **Cuánto lleva.** Alrededor de una hora y media. Es una estimación: todavía no la medimos. Podés cortar cuando quieras y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 9 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Una cooperativa cuida 2000 colmenas: 1000 en el **monte** y 1000 en la **llanura**. Cada tanto, una colmena **enjambra**: la mitad de las abejas se va y no vuelve. Un micrófono escucha cada colmena y le pone un puntaje entero de 1 a 6. Más alto, más parecido a una que está por enjambrar.

**La regla.** Se avisa si el puntaje es **mayor o igual al umbral**. Con umbral 1 se avisa por todas y con umbral 7, por ninguna.

**La prueba.** Abrieron 80 colmenas para saber cómo estaban. 20 estaban por enjambrar y 60, tranquilas.

| Puntaje | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|---|---|---|---|---|---|---|---|
| Por enjambrar | 1 | 1 | 2 | 4 | 5 | 7 | 20 |
| Tranquilas | 22 | 15 | 11 | 7 | 4 | 1 | 60 |

**Los campos.** En una semana de primavera están por enjambrar 10 de cada 100 colmenas del monte y 4 de cada 100 de la llanura.

**Los costos.** Ir a ver una colmena tranquila cuesta 2 horas. Una que enjambra sin aviso cuesta 20 horas más que si se la atiende a tiempo.

**La configuración.** Los 2000 micrófonos vienen con un mismo umbral. Se puede poner uno distinto en cada campo, y mantenerlo así lleva 30 horas más por semana.

**Lo que dice Nadia**, que trabaja en el monte: «Con umbral 6 son ciertos 7 de cada 10 avisos. Con cualquier otro son ciertos menos. Pongamos 6».

## Qué tenés que lograr

1. **Los errores están contados y pasados a cada campo.** Para los siete umbrales, los falsos positivos y los falsos negativos de la prueba. Después, el costo semanal de cada umbral en el monte y en la llanura.
2. **La decisión sale de los costos.** Decís qué umbral conviene en cada campo, si vale la pena tener dos distintos y qué le contestás a Nadia, con números.
3. **Decís qué la haría cambiar y qué supone.** Un cambio concreto en un costo o en una tasa base que movería tu elección, con la cuenta que lo muestra. Y algo que tiene que ser cierto para que la prueba sirva en los campos.

## Qué entregás

Un solo texto con cuatro partes:

- **La tabla.** Una fila por umbral, del 1 al 7: falsos positivos y falsos negativos en la prueba, costo por semana en el monte y costo por semana en la llanura. Escribí completa la cuenta de una fila.
- **La recomendación para la cooperativa:** qué umbral pondrías en cada campo, si conviene uno solo o dos, y con qué números.
- **La respuesta a Nadia,** en tres o cuatro frases. Tiene que decir qué parte de lo que dice es cierta.
- **Qué te haría cambiar** y qué supone tu cuenta.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegalo sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con el dato de tu trabajo que lo muestra. Si falta algo, te da pistas y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que calculó algo que no calculó o aprobar de más. No le creas sin mirar:

- Pedile la cuenta completa de un umbral: cuántos errores contó en la prueba, a cuántas colmenas del campo representan y cuántas horas cuestan. Hacelo también cuando diga «logrado».
- **Los errores** los comprobás sumando en la tabla de puntajes. **Los costos**, rehaciendo una fila con la calculadora.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa datos, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los resultados, una respuesta posible y cómo decidir cada objetivo. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste al menos un dato de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No sabés si un puntaje igual al umbral avisa.** Avisa. Mirá la [lectura 1 de la clase 8](../../clases/08-donde-poner-el-umbral/lectura-1.md).
- **Tus errores no cierran.** Con cada umbral, las que están por enjambrar con aviso más las que no tienen aviso tienen que sumar 20.
- **No sabés cómo pasar de 80 colmenas a 1000.** Empezá por cuántas de las 1000 están por enjambrar. ¿A cuántas representa cada una de las 20 de la prueba? Volvé a la [lectura 3 de la clase 8](../../clases/08-donde-poner-el-umbral/lectura-3.md).
- **No sabés qué decirle a Nadia.** Compará cuántas colmenas se van sin aviso con su umbral y con el tuyo. La [lectura 3 de la clase 5](../../clases/05-de-la-tasa-base-a-la-alarma/lectura-3.md) explica qué no decide ese porcentaje.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, los números y las preguntas son propios, y no describen un aparato real. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
