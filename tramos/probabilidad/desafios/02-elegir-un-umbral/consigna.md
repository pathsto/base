Un micrófono avisa qué colmenas están por perder la mitad de sus abejas. Elegís desde qué puntaje conviene que avise en dos campos distintos y defendés la elección.

<!-- con-niveles
**Alcanza con las clases esenciales.** La 6 y la 7 también practican esto, pero son para profundizar: no hacen falta.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la ayuda de tu hoja de cálculo. El asistente entra recién cuando terminaste, si querés pistas.
- **Dónde se hace.** Con papel y calculadora alcanza. Si preferís, usá una hoja de cálculo o la consola de [python.org/shell](https://www.python.org/shell/), que es gratis y no pide cuenta.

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

## Qué entregás

Un solo texto con cuatro partes:

- **La tabla.** Una fila por umbral, del 1 al 7: falsos positivos y falsos negativos en la prueba, costo por semana en el monte y costo por semana en la llanura. Escribí completa la cuenta de una fila.
- **La recomendación para la cooperativa:** qué umbral pondrías en cada campo, si conviene uno solo o dos, y con qué números.
- **La respuesta a Nadia,** en tres o cuatro frases. Tiene que decir qué parte de lo que dice es cierta.
- **Qué te haría cambiar** y qué supone tu cuenta.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola: trae los resultados, una respuesta posible y qué hace falta para que cada objetivo quede en «logrado».

1. **Abrila con tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Empezá por la parte 1,** que trae los resultados. Si algo no coincide, buscá el error en tu cuenta antes de seguir.
3. **Seguí objetivo por objetivo.** Buscá en tu trabajo el dato que muestra cada uno y comprobalo.
4. **Si uno queda en «todavía no»,** corregí y volvé a comparar. No se promedia.

Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste al menos un dato de cada uno. Lo decidís vos.

**Para comprobar un dato:**

- **Los errores** los comprobás sumando en la tabla de puntajes. **Los costos**, rehaciendo una fila con la calculadora.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no», con el dato de tu trabajo que lo muestra. Si falta algo, nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que calculó algo que no calculó o dar por logrado algo que no lo está. No le creas sin mirar:

- Pedile la cuenta completa de un umbral: cuántos errores contó en la prueba, a cuántas colmenas del campo representan y cuántas horas cuestan. Hacelo también cuando diga «logrado».
- Comprobá lo que diga con la lista de arriba. Si no coincide, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa datos, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés si un puntaje igual al umbral avisa.** Avisa. Mirá la [lectura 1 de la clase 8](../../clases/08-donde-poner-el-umbral/lectura-1.md).
- **Tus errores no cierran.** Con cada umbral, las que están por enjambrar con aviso más las que no tienen aviso tienen que sumar 20.
- **No sabés cómo pasar de 80 colmenas a 1000.** Empezá por cuántas de las 1000 están por enjambrar. ¿A cuántas representa cada una de las 20 de la prueba? Volvé a la [lectura 3 de la clase 8](../../clases/08-donde-poner-el-umbral/lectura-3.md).
- **No sabés qué decirle a Nadia.** Compará cuántas colmenas se van sin aviso con su umbral y con el tuyo. La [lectura 3 de la clase 5](../../clases/05-de-la-tasa-base-a-la-alarma/lectura-3.md) explica qué no decide ese porcentaje.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte 1.

> **Fuente:** el caso, los números y las preguntas son propios, y no describen un aparato real. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
