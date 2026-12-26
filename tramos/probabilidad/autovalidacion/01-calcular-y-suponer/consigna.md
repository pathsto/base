# Desafío 1 · Calcular la probabilidad de un suceso y decir qué supone la cuenta

**Estado: borrador.** Cubre las clases 1 a 4 y se resuelve con lo visto hasta la 4.

**Si hiciste solo la clase esencial, la 5, hay una versión más corta.** La frase 1 y la 4 usan las clases 3 y 4, para profundizar: podés saltearlas. Hacé la 2 y la 3 y validá con «esencial».

Recibís un plan con cuatro cuentas de probabilidad. Las rehacés, ponés a prueba una multiplicación con un registro y decís qué supone cada número. Después validás tu trabajo con un agente o con los resultados para comparar. No hay parte escrita para corregir y no hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la ayuda de tu hoja de cálculo. El asistente entra recién para validar.
- **Dónde se hace.** Con papel y calculadora alcanza. Si preferís, usá una hoja de cálculo o la consola de [python.org/shell](https://www.python.org/shell/), que es gratis y no pide cuenta.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar cuando quieras y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 5 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Un pueblo hace una caminata de noche. El camino se marca con puestos y en cada puesto hay **dos faroles**, con una vela cada uno. Al final se anota cuántos siguen encendidos. Si no queda ninguno, el puesto quedó **a oscuras**.

**El registro del año pasado.** Fueron 200 puestos. Las dos velas de un mismo puesto salieron siempre de la misma caja.

| Velas | Los dos encendidos | Uno solo encendido | Ninguno: **a oscuras** | Puestos |
|---|---|---|---|---|
| De cajas nuevas | 84 | 24 | 12 | 120 |
| De cajas viejas | 28 | 24 | 28 | 80 |
| Todos | 112 | 48 | 40 | 200 |

**Las cajas de este año.** Hay 8 cajas iguales por fuera: 6 son nuevas y 2, viejas. Nadie sabe cuáles son.

**El plan de la organización** tiene cuatro frases:

1. «Para probar, abrimos dos cajas distintas al azar. La probabilidad de que aparezca al menos una vieja es 2/8 + 2/8 = 50 %».
2. «El año pasado, 35 de cada 100 puestos a oscuras tenían velas viejas».
3. «Este año, para cada puesto se elige al azar una de las 8 cajas, se sacan sus dos velas y la caja vuelve con las demás. El año pasado quedaron a oscuras 40 de 200 puestos, así que cada puesto tiene un 20 % de probabilidad de quedar a oscuras».
4. «Si algún año usamos solo velas nuevas y ponemos **tres** faroles por puesto, va a quedar alguno encendido en el 99,2 % de los puestos. Una vela nueva se apaga 20 de cada 100 veces, y 0,2 × 0,2 × 0,2 = 0,8 %».

Ninguna de las cuatro se puede firmar como está.

## Qué tenés que lograr

1. **Las tres primeras cuentas están bien.** Para las frases 1, 2 y 3 hay un número corregido, con la fracción o los pasos, y se entiende de qué total sale.
2. **La multiplicación de la frase 4 se puso a prueba.** Mostrás con el registro si las dos velas de un puesto se apagan de forma independiente. Después das el rango más angosto que el registro permite sostener para tres faroles.
3. **Cada número lleva su supuesto.** Para cada una de las cuatro frases decís una cosa concreta que tiene que ser cierta para que tu número valga, y qué pasaría si no lo fuera.

## Qué entregás

Un solo texto con cuatro partes, una por frase. En cada parte:

- **La cuenta**, con la fracción antes del porcentaje. Redondeá a un decimal.
- **La frase corregida**, para que la organización la pueda usar.
- **Qué supone** y qué pasaría si no se cumple.

En la frase 4 sumá la comparación con el registro. El registro es de puestos con dos faroles. Pensá qué te dice de un puesto que tiene tres.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegalo sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con el dato de tu trabajo que lo muestra. Si falta algo, te da pistas y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que calculó algo que no calculó o aprobar de más. No le creas sin mirar:

- Pedile la fracción completa de cada número: qué contó arriba y qué contó abajo. Hacelo también cuando diga «logrado».
- **Las frases 2, 3 y 4** las comprobás contando en la tabla del registro. **La 1**, escribiendo los pares de cajas o con un árbol de dos pasos.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa datos, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los resultados, una respuesta posible y cómo decidir cada objetivo. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste al menos un dato de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **No sabés por dónde empezar la frase 1.** Hacé un árbol con la primera caja y la segunda. Cuando sacaste una, ¿cuántas quedan? Volvé a la [lectura 2 de la clase 4](../../clases/04-al-menos-uno/lectura-2.md).
- **En la 2 te da el mismo 35.** Fijate qué puestos quedaron abajo en tu fracción. Volvé a la [lectura 2 de la clase 3](../../clases/03-cuando-un-dato-cambia/lectura-2.md).
- **En la 3 te da 20.** ¿Qué parte de los puestos del año pasado tenía velas viejas? ¿Y qué parte va a tenerlas este año?
- **En la 4 no sabés qué hacer sin el dato de tres faroles.** Imaginá un puesto del registro y agregale un farol. ¿Qué puestos pueden cambiar y cuáles no? La [lectura 3 de la clase 4](../../clases/04-al-menos-uno/lectura-3.md) muestra cómo se arma un rango.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, los números y las preguntas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
