# Desafío 3 · Describir datos y decir cuánto puede variar una estimación

**Estado: borrador.** Cubre las clases 9 a 12 y se resuelve con lo visto hasta la 12.

**Si hiciste solo las clases esenciales, hay una versión más corta.** La mediana, los cuartiles y qué hacer con los datos raros usan la clase 9, que es para profundizar: podés saltearlos. En el resumen usá los 16 pesos medidos y calculá solo la media y el desvío estándar. Hacé completas las otras tres partes y validá con «esencial».

Recibís unos pocos pesos anotados en la salida de un parque. Los resumís, tomás dos decisiones con ellos y decís cuánto confiar en lo que estimaste. Después validás tu trabajo con un agente o con los resultados para comparar. No hay parte escrita para corregir y no hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la ayuda de tu hoja de cálculo. El asistente entra recién para validar.
- **Dónde se hace.** Con papel y calculadora alcanza. Si preferís, usá una hoja de cálculo o la consola de [python.org/shell](https://www.python.org/shell/), que es gratis y no pide cuenta.
- **Cuánto lleva.** Alrededor de una hora y media. El desvío estándar a mano es lo más largo. Es una estimación: todavía no la medimos. Podés cortar cuando quieras y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 13 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Un parque no tiene cestos: cada persona baja su basura en la mochila. En un fin de semana largo suben 2000. El parque quiere elegir una bolsa para regalar en la entrada y contratar un camión.

**La muestra.** Sorteó 17 números entre los 2000 boletos y pesó la basura de esas personas a la salida. Son gramos, en el orden en que bajaron:

```
90, 130, 0, 50, 160, 30, 550, (sin pesar), 100, 50, 130, 80, 110, 50, 170, 90, 130
```

- El **0** es de una persona que no trajo nada para tirar.
- **(sin pesar)** es de una persona que bajó cuando la balanza no tenía pilas.
- El **550** es de una familia que le dio toda su basura a una sola persona. Pasa todos los fines de semana.

**La bolsa.** Hay tres tamaños: hasta 100, hasta 150 y hasta 200 gramos. El parque quiere la más chica que le alcance a **por lo menos 3 de cada 4 personas**.

**El camión.** Carga hasta 250 kilos por viaje. Hay que contratar antes uno o dos viajes. Si contratan uno y no alcanza, la basura queda en la entrada.

**Dos propuestas** para mejorar la estimación:

- **Rita:** «Sorteemos más boletos, hasta tener 64 pesos. El error estándar baja a la mitad. Además, con más gente los pesos se van a parecer más entre sí y va a alcanzar con la bolsa de 100».
- **Omar:** «Pesemos a las 400 personas de las excursiones guiadas. A mitad de camino, la guía junta la basura de todas en un contenedor del mirador. Con 400 datos, el error es mucho más chico que con 64».

## Qué tenés que lograr

1. **El resumen está bien calculado.** Cuántos datos entran, media, mediana, Q1, Q3, rango intercuartil y desvío estándar, con su unidad. Decís qué hiciste con el 0, con el dato sin pesar y con el 550.
2. **Cada decisión usa el número que le corresponde.** La bolsa sale de contar a cuántas personas les alcanza. El camión sale de un total estimado, con cuánto suele errar esa estimación.
3. **Distinguís qué mejora con más datos y qué no.** Separás lo cierto de lo falso en lo que dice Rita y en lo que dice Omar, con una razón de este caso.

## Qué entregás

Un solo texto con cuatro partes:

- **El resumen**, con los datos ordenados y los siete números. Mostrá de dónde sale el desvío estándar: la suma de los cuadrados o la fórmula que usaste en la hoja.
- **La bolsa:** cuál elegís y a cuántas de las personas pesadas les alcanza cada tamaño.
- **El camión:** cuántos kilos estimás para las 2000 personas, cuánto suele errar esa estimación y cuántos viajes contratarías. El error estándar es de la media de una persona: pensá cuánto es en el total.
- **La respuesta a Rita y a Omar:** qué parte de cada propuesta aceptás y cuál no, y por qué.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegalo sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con el dato de tu trabajo que lo muestra. Si falta algo, te da pistas y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que calculó algo que no calculó o aprobar de más. No le creas sin mirar:

- Pedile la cuenta de cada número. Hacelo también cuando diga «logrado».
- **El resumen** lo comprobás con una hoja de cálculo: `PROMEDIO`, `MEDIANA`, `CUARTIL.INC` y `DESVEST.P`. **La bolsa**, contando en la lista ordenada.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa datos, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los resultados, una respuesta posible y cómo decidir cada objetivo. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste al menos un dato de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **No sabés cuántos datos hay.** Preguntate cuál se midió y cuál no. Volvé a la [lectura 3 de la clase 9](../../clases/09-mediana-y-cuartiles/lectura-3.md).
- **No recordás los cuartiles con una cantidad par.** Se parte la lista en dos mitades iguales. Está en la [lectura 2 de la clase 9](../../clases/09-mediana-y-cuartiles/lectura-2.md).
- **No recordás el desvío estándar.** Los cuatro pasos están en la [lectura 2 de la clase 10](../../clases/10-cuanto-varia/lectura-2.md).
- **Tenés el error de la media y no sabés qué hacer con el camión.** Si la media se corre 10 gramos por persona, ¿cuántos kilos se corre el total de 2000? El error estándar está en la [lectura 2 de la clase 12](../../clases/12-variacion-entre-muestras/lectura-2.md).
- **No sabés qué contestarle a Omar.** Preguntá qué lleva en la mochila, a la salida, alguien de una excursión guiada. Volvé a la [lectura 1 de la clase 11](../../clases/11-a-quien-representa-la-muestra/lectura-1.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, los datos y las preguntas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
