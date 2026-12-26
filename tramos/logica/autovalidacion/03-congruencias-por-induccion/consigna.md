# Desafío 3 · Justificar una congruencia por inducción

Cubre las clases 7 a 10 y se resuelve con lo visto hasta ahí.

**Usa clases para profundizar en todo el desafío:** la 7, la 8, la 9 y la 10. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases. Es para practicar y no frena nada.

Recibís dos congruencias que valen para todo n. Demostrás una por inducción y la otra por inducción fuerte, y revisás qué sostiene cada parte de tu demostración. Validás tu trabajo con un agente o con las soluciones para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. No hay que instalar nada ni crear una cuenta.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar cuando quieras y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 11 o con otro tramo aunque no lo hayas terminado.

## El caso

Casos propios. Son dos afirmaciones, y las dos son verdaderas. Tu trabajo es demostrarlas.

**Afirmación 1.** Para todo entero n ≥ 0,

$$
2 \cdot 5^{2n} + 3^{n+2} \equiv 0 \pmod{11}
$$

**Afirmación 2.** Sea t la sucesión con t(0) = 5, t(1) = 11 y t(n) = 4 · t(n − 1) + 3 · t(n − 2) para todo n ≥ 2. Para todo entero n ≥ 0,

$$
t(n) \equiv 5 \pmod{6}
$$

## Qué tenés que hacer

1. **La primera demostración.** Demostrá la afirmación 1 por inducción.
2. **La segunda demostración.** Demostrá la afirmación 2 por inducción fuerte.
3. **La prueba con números.** En cada demostración, hacé el primer paso con números: el primer k + 1 al que se llega con el paso, con la cuenta a la vista.
4. **Un caso menos.** Alguien entrega la segunda demostración con el mismo paso, pero solo comprueba t(0). Decí para qué valores de n queda demostrada la afirmación 2 con ese trabajo, y por qué.

En cada demostración escribí P(n), el caso base o los casos base, la hipótesis con los valores que cubre, el paso y la conclusión. **Marcá el renglón donde usás la hipótesis.** El ejercicio pide usarla: una demostración que llega sin ella puede ser correcta, pero no es la que se pide acá.

## Qué tenés que lograr

1. **El arranque está completo.** En las dos demostraciones, P(n) habla de un solo n y están comprobados, con números, todos los casos base que el paso necesita.
2. **El paso usa la hipótesis.** En las dos, la hipótesis se supone para un k cualquiera, con los valores que cubre. Se usa en un renglón marcado, cada cuenta es correcta y se llega a P(k + 1).
3. **El cierre dice lo justo.** En las dos, la conclusión dice desde qué n vale y por qué alcanza con lo hecho. La prueba con números es correcta, y también la respuesta del punto 4.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus respuestas a los cuatro puntos, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con el dato de tu trabajo que lo muestra. Si falta algo, nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar el trabajo entero.

Si escribiste en papel, pasalo a texto. No hacen falta los símbolos: podés escribir 5^(2k), 3^(k+2) y «congruente con 5 módulo 6».

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, leer mal lo que escribiste o aprobar de más. No le creas sin mirar:

- **Una cuenta:** hacela de nuevo en papel. Para una congruencia, restá los dos lados y fijate si el módulo divide la diferencia.
- **Un renglón del paso:** probalo con un k chico, como 0, 1 o 2. Si falla con uno, el renglón está mal. Si no falla, todavía hay que justificarlo para cualquier k.
- **Un «logrado» en el paso:** pedile qué renglón usa la hipótesis. Tapalo. Si la demostración llega igual a P(k + 1), ahí no se usaba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si cambia el caso, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae dos demostraciones de la primera afirmación, una de la segunda y los errores más comunes. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste, para cada uno, el dato que lo muestra. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No encontrás P(k) adentro de P(k + 1).** Escribí las dos, una debajo de la otra, y separá una potencia: 3^(k+3) es 3 · 3^(k+2). Volvé a la [lectura 2 de la clase 7](../../clases/07-induccion/lectura-2.md).
- **Te queda un número grande adelante de una potencia.** Podés cambiarlo por otro congruente. Volvé a la [lectura 1 de la clase 10](../../clases/10-calculo-modular/lectura-1.md).
- **No sabés cuántos casos base van.** Anotá qué casos anteriores usa el paso y buscá el primer k + 1 en el que todos existen. Volvé a la [lectura 2 de la clase 8](../../clases/08-induccion-fuerte/lectura-2.md).
- **Te salió en un renglón, sin hipótesis.** Sirve para comprobar que la afirmación es verdadera. Guardala y escribí también la que usa P(k).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte 1.

> **Fuente:** las afirmaciones y las preguntas son propias. Usa las definiciones y las reglas de las clases 7 a 10.
