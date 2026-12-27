Recibís dos congruencias que valen para todo n. Demostrás una por inducción y la otra por inducción fuerte, y revisás qué sostiene cada parte de tu demostración.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases. El asistente entra recién cuando terminaste, si querés pistas.
- **Dónde se hace.** En papel o en un archivo de texto. No hay que instalar nada ni crear una cuenta.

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

## Comprobá tu trabajo

Usá «Compará tu solución». Alcanza sola: trae dos demostraciones de la primera afirmación, una de la segunda y los errores más comunes.

1. **Abrila cuando tengas escritos los cuatro puntos:** contiene la solución.
2. **Empezá por la parte 1,** que trae controles. Si algo no coincide, corregí antes de seguir.
3. **Seguí objetivo por objetivo.** Ahí dice qué hace falta para que cada uno quede en **«logrado»**. Buscá en tu trabajo el dato que lo muestra.
4. **Si uno queda en «todavía no»,** corregí y volvé a comparar. No se promedia.

Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste, para cada uno, el dato que lo muestra. Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas y no decide si lo lograste. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo antes de abrir la solución.

- **Cuando te pida el trabajo,** pegá en un solo mensaje tus respuestas a los cuatro puntos. Si escribiste en papel, pasalo a texto. No hacen falta los símbolos: podés escribir 5^(2k), 3^(k+2) y «congruente con 5 módulo 6».
- **Por cada objetivo contesta «logrado» o «todavía no»,** con el dato de tu trabajo que lo muestra. Si falta algo, nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar el trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, leer mal lo que escribiste o dar por logrado algo que no lo está. No le creas sin mirar:

- **Una cuenta:** hacela de nuevo en papel. Para una congruencia, restá los dos lados y fijate si el módulo divide la diferencia.
- **Un renglón del paso:** probalo con un k chico, como 0, 1 o 2. Si falla con uno, el renglón está mal. Si no falla, todavía hay que justificarlo para cualquier k.
- **Un «logrado» en el paso:** pedile qué renglón usa la hipótesis. Tapalo. Si la demostración llega igual a P(k + 1), ahí no se usaba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si cambia el caso, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No encontrás P(k) adentro de P(k + 1).** Escribí las dos, una debajo de la otra, y separá una potencia: 3^(k+3) es 3 · 3^(k+2). Volvé a la [lectura 2 de la clase 7](../../clases/07-induccion/lectura-2.md).
- **Te queda un número grande adelante de una potencia.** Podés cambiarlo por otro congruente. Volvé a la [lectura 1 de la clase 10](../../clases/10-calculo-modular/lectura-1.md).
- **No sabés cuántos casos base van.** Anotá qué casos anteriores usa el paso y buscá el primer k + 1 en el que todos existen. Volvé a la [lectura 2 de la clase 8](../../clases/08-induccion-fuerte/lectura-2.md).
- **Te salió en un renglón, sin hipótesis.** Sirve para comprobar que la afirmación es verdadera. Guardala y escribí también la que usa P(k).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte 1.

> **Fuente:** las afirmaciones y las preguntas son propias. Usa las definiciones y las reglas de las clases 7 a 10.
