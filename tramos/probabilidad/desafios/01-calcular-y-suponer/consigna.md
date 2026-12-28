Recibís un plan con cuatro cuentas de probabilidad. Las rehacés, ponés a prueba una multiplicación con un registro y decís qué supone cada número.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** La frase 1 y la 4 usan las clases 3 y 4, para profundizar: podés saltearlas. Hacé la 2 y la 3. En esta página se la llama «esencial», y a la otra, «completa».
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la ayuda de tu hoja de cálculo. El asistente entra recién cuando terminaste, si querés pistas.
- **Dónde se hace.** Con papel y calculadora alcanza. Si preferís, usá una hoja de cálculo o la consola de [python.org/shell](https://www.python.org/shell/), que es gratis y no pide cuenta.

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

## Qué entregás

Un solo texto con cuatro partes, una por frase. En cada parte:

- **La cuenta**, con la fracción antes del porcentaje. Redondeá a un decimal.
- **La frase corregida**, para que la organización la pueda usar.
- **Qué supone** y qué pasaría si no se cumple.

En la frase 4 sumá la comparación con el registro. El registro es de puestos con dos faroles. Pensá qué te dice de un puesto que tiene tres.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola: trae los resultados, una respuesta posible y qué hace falta para que cada objetivo quede en «logrado».

1. **Abrila con tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Empezá por la parte 1,** que trae los resultados. Si algo no coincide, buscá el error en tu cuenta antes de seguir.
3. **Seguí objetivo por objetivo.** Buscá en tu trabajo el dato que muestra cada uno y comprobalo.
4. **Si uno queda en «todavía no»,** corregí y volvé a comparar. No se promedia.

Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste al menos un dato de cada uno. Lo decidís vos. <!-- con-niveles En la esencial son dos: el 1 y el 3, con las frases 2 y 3.-->

**Para comprobar un dato:**

- **Las frases 2, 3 y 4** las comprobás contando en la tabla del registro. **La 1**, escribiendo los pares de cajas o con un árbol de dos pasos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles - **Completá la línea «Versión que hice»,** cerca del comienzo del texto, antes de mandarlo.-->
- **Cuando te pida el trabajo,** pegá tus cuatro partes<!-- con-niveles , o solo las de las frases 2 y 3 si hiciste la esencial,--> en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o <!-- con-niveles «todavía no» (o «no corresponde», si hiciste la esencial),--><!-- sin-niveles -->«todavía no»,<!-- /sin-niveles --> con el dato de tu trabajo que lo muestra. Si falta algo, nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que calculó algo que no calculó o dar por logrado algo que no lo está. No le creas sin mirar:

- Pedile la fracción completa de cada número: qué contó arriba y qué contó abajo. Hacelo también cuando diga «logrado».
- Comprobá lo que diga con la lista de arriba. Si no coincide, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa datos, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés por dónde empezar la frase 1.** Hacé un árbol con la primera caja y la segunda. Cuando sacaste una, ¿cuántas quedan? Volvé a la [lectura 2 de la clase 4](../../clases/04-al-menos-uno/lectura-2.md).
- **En la 2 te da el mismo 35.** Fijate qué puestos quedaron abajo en tu fracción. Volvé a la [lectura 1 de la clase 1](../../clases/01-que-quiere-decir-un-30/lectura-1.md) o, si hiciste la clase 3, a su [lectura 2](../../clases/03-cuando-un-dato-cambia/lectura-2.md).
- **En la 3 te da 20.** ¿Qué parte de los puestos del año pasado tenía velas viejas? ¿Y qué parte va a tenerlas este año?
- **En la 4 no sabés qué hacer sin el dato de tres faroles.** Imaginá un puesto del registro y agregale un farol. ¿Qué puestos pueden cambiar y cuáles no? La [lectura 3 de la clase 4](../../clases/04-al-menos-uno/lectura-3.md) muestra cómo se arma un rango.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte 1.

> **Fuente:** el caso, los números y las preguntas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
