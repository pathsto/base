# Desafío 4 · Decidir si una diferencia puede ser azar y qué no permite concluir

**Estado: borrador.** Cubre las clases 13 a 17 y se resuelve con lo visto hasta la 17.

**Si hiciste solo las clases esenciales, hay una versión más corta.** El valor p usa la clase 14; mayo, la 16, y julio, la 17. Son para profundizar: podés saltearlos. Hacé solo la compra: la diferencia de junio, su intervalo y qué le recomendás al campamento. Validá con «esencial».

Un campamento quiere saber si una lona evita que se mojen las carpas. Tiene dos pruebas con sorteo, un registro sin sorteo y un informe con cuatro conclusiones. Decidís qué se sostiene. Después validás tu trabajo con un agente o con los resultados para comparar. No hay parte escrita para corregir y no hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la ayuda de tu hoja de cálculo. El asistente entra recién para validar.
- **Dónde se hace.** Con papel y calculadora alcanza. Si preferís, usá una hoja de cálculo o la consola de [python.org/shell](https://www.python.org/shell/), que es gratis y no pide cuenta.
- **Cuánto lleva.** Alrededor de una hora y media. Es una estimación: todavía no la medimos. Podés cortar cuando quieras y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 18 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Un campamento quiere que se mojen menos carpas por dentro cuando llueve. En mayo probó varias ideas, en junio volvió a probar una y en julio miró qué hacían las familias.

**Mayo: seis ideas.** Cada idea se probó con 40 carpas distintas: un sorteo eligió 20 con la idea y 20 como siempre. Antes de empezar anotaron la regla: tomar en serio las que dieran un valor p de 5 de cada 100 o menos, contando diferencias a favor de cualquiera de los dos grupos.

| Idea | Mojadas con la idea, de 20 | Mojadas como siempre, de 20 | Valor p, de cada 100 |
|---|---|---|---|
| Lona por debajo | 3 | 10 | 4 |
| Estacas más largas | 8 | 10 | 75 |
| Puerta contra el viento | 6 | 10 | 33 |
| Techo más tenso | 7 | 10 | 52 |
| Piedras en los bordes | 8 | 9 | 100 |
| Cuerdas dobles | 9 | 12 | 53 |

**Junio: solo la lona.** Sortearon otras 100 carpas, 50 con lona y 50 sin lona. Se mojaron **9 de 50 con lona y 20 de 50 sin lona**. Antes de empezar anotaron dos cosas: que contarían las diferencias a favor de cualquiera de los dos grupos y que la lona vale la pena si evita al menos 10 carpas mojadas de cada 100, porque hay que comprar 400.

Un programa hizo dos cosas con los datos de junio. Las dos tablas restan **sin lona menos con lona**.

*Mil mezclas.* Juntó las 100 carpas, las repartió de nuevo al azar en dos grupos de 50 y anotó la diferencia, en carpas:

| Diferencia en carpas | −13 | −11 | de −9 a 9 | 11 | 13 |
|---|---|---|---|---|---|
| Mezclas | 2 | 11 | 976 | 10 | 1 |

*Mil remuestras.* Volvió a muestrear cada grupo por separado, devolviendo cada carpa, y anotó la diferencia en puntos porcentuales:

| Diferencia en puntos | 2 o menos | 4 | 6 | de 8 a 36 | 38 | 40 o más |
|---|---|---|---|---|---|---|
| Remuestras | 16 | 8 | 14 | 915 | 22 | 25 |

**Julio: sin sorteo.** Hubo 200 carpas y cada familia decidió, al llegar y ver su lugar, si ponía una lona. Después de una tormenta se anotó cuántas se mojaron:

| | Con lona | Sin lona |
|---|---|---|
| Terreno bajo | 28 de 80 | 10 de 20 |
| Terreno alto | 2 de 20 | 10 de 80 |
| Todas | 30 de 100 | 20 de 100 |

**El informe del campamento** dice:

1. «En mayo, la lona dio un valor p de 4 de cada 100. Con eso ya estaba demostrado que sirve».
2. «En junio, el valor p dio cerca de 2 de cada 100. O sea que hay 98 de cada 100 de que la lona sirva».
3. «La lona evita 22 carpas mojadas de cada 100, más del doble de lo que pedíamos. Compremos las 400».
4. «Pero en julio se mojaron más carpas con lona que sin lona. Quizás la lona junta agua y empeora las cosas».

## Qué tenés que lograr

1. **Junio está bien leído.** La diferencia, el valor p contado en las mezclas y el intervalo del 95 % sacado de las remuestras. Una frase dice qué significa ese valor p, sin darlo vuelta.
2. **La decisión sale del intervalo.** Decís qué lugar ocupan el 0 y el 10 respecto del intervalo, qué se puede afirmar de los 22 puntos y qué harías con la compra.
3. **Mayo se lee completo.** Contás cuántas ideas se probaron, qué se esperaría si ninguna sirviera, y qué lugar le queda a la lona después de mayo y de junio.
4. **Julio no se lee por el total.** Mostrás con porcentajes por qué el total engaña, qué factor hay detrás, y qué sigue sin poder concluirse de julio aunque separes.

## Qué entregás

Un solo texto con cuatro partes, una por conclusión del informe. En cada una escribí **la cuenta o el dato**, **qué está mal** y **la frase que sí firmarías**.

- **Mayo.** Cuántos hallazgos se esperarían en seis pruebas si ninguna idea sirviera, y en cuántas de cada 100 tandas así aparecería al menos uno. Decí también por qué junio pesa más que mayo.
- **El valor p de junio.** El número, contado en la tabla de mezclas, y una frase que diga qué significa.
- **La compra.** El intervalo del 95 %, sacando las 25 remuestras más bajas y las 25 más altas. Después, qué le recomendás al campamento.
- **Julio.** Los porcentajes que hacen falta y qué dato pedirías o qué prueba harías.

No hace falta sortear nada. Si querés repetir las mil mezclas o las mil remuestras con las hojas de las clases 14 y 15, tu valor p puede dar entre 1,2 y 4,3 de cada 100. La punta baja del intervalo puede caer entre 2 y 8, y la alta, entre 36 y 42. Anotá que contaste los dos lados. Es otro sorteo, no un error.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegalo sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con el dato de tu trabajo que lo muestra. Si falta algo, te da pistas y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que calculó algo que no calculó o aprobar de más. No le creas sin mirar:

- Pedile de qué tabla sacó cada número y qué filas sumó. Hacelo también cuando diga «logrado».
- **El valor p y el intervalo** los comprobás sumando en las dos tablas de junio. **Los porcentajes de julio**, con la calculadora.
- **Una frase** la comprobás así: buscá en ella qué se da por supuesto y qué se concluye, y compará con las lecturas.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa datos, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los resultados, una respuesta posible y cómo decidir cada objetivo. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste al menos un dato de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **No sabés qué mezclas contar.** Las que dan una diferencia igual o más grande que la de junio, a favor de cualquiera. Volvé a la [lectura 1 de la clase 14](../../clases/14-pudo-ser-azar/lectura-1.md).
- **No sabés dónde termina el intervalo.** Sumá remuestras desde una punta hasta pasar las 25. La [lectura 1 de la clase 15](../../clases/15-cuanto-es-la-diferencia/lectura-1.md) lo hace paso a paso.
- **El intervalo deja afuera el 0 y tiene adentro el 10.** Buscá ese caso en la [lectura 2 de la clase 15](../../clases/15-cuanto-es-la-diferencia/lectura-2.md).
- **No sabés qué hacer con seis ideas.** Volvé a la [lectura 1 de la clase 16](../../clases/16-muchas-comparaciones/lectura-1.md).
- **En julio cada fila dice una cosa y el total, otra.** Preguntá qué estaba antes: ¿el terreno o la lona? Volvé a la [lectura 1](../../clases/17-asociacion-y-causa/lectura-1.md) y a la [lectura 2 de la clase 17](../../clases/17-asociacion-y-causa/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, los datos y las preguntas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
