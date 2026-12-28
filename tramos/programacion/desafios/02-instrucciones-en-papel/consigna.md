Escribís una hoja de instrucciones para un pedido nuevo, la seguís como si fueras la máquina y explicás por qué sirve siempre.

<!-- con-niveles
**Usa clases para profundizar en todo el desafío:** la 5, la 6 y la 7. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases.
-->

- **Ayuda permitida: tus clases.** Podés releer las clases 1 a 7. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel. Ayuda recortar 16 papelitos y escribirles un número. Si querés que un asistente lo revise, vas a tener que pasar tu trabajo a texto.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El pedido

Caso ficticio. Alguien tiene dos pilas de fotos, la **azul** y la **roja**. Cada foto lleva un número entero. En cada pila las fotos ya vienen ordenadas: **la del número más chico está arriba**. Puede haber números repetidos, en una misma pila o entre las dos. Una pila puede estar vacía, o las dos.

El pedido: pasar todas las fotos a **una sola fila**, ordenada de menor a mayor, con las iguales juntas. La fila empieza vacía.

## Qué puede decir tu hoja

Quien la sigue hace solo lo que está escrito. Solo ve la foto de arriba de cada pila.

**Órdenes.** Son dos y siempre agregan al final de la fila:

- «Pasá la de arriba de la azul».
- «Pasá la de arriba de la roja».

Si esa pila está vacía, la orden es **imposible** y la prueba se corta.

**Preguntas.** Se pueden usar estas, y también con «no»:

- «¿Quedan fotos en la azul?» y «¿Quedan fotos en la roja?».
- «¿La de arriba de la azul es menor que la de arriba de la roja?». También con «mayor», «igual», «menor o igual» y «mayor o igual». **Si una de las dos pilas está vacía, la pregunta es imposible** y la prueba se corta.

**Formas.** «Si… Si no…», «Mientras» y «Fin», con los renglones que dependen de otro corridos a la derecha. Se pueden unir dos preguntas con «y» o con «o». Se contestan de izquierda a derecha, y la segunda se saltea si la primera ya decide: con «y», cuando la primera da no; con «o», cuando da sí.

**No se puede** mirar una foto que no está arriba, ni ver la fila, ni devolver una foto a una pila, ni anotar números.

**Comparaciones.** Cada vez que se contesta una pregunta que compara las dos de arriba, se cuenta **una**. Preguntar si quedan fotos no cuenta.

Este ejemplo respeta las formas, pero **no cumple el pedido**:

```
1  Mientras queden fotos en la azul:
2      Pasá la de arriba de la azul
3  Fin
```

## Qué hay que hacer

**1. Tu hoja.** Escribila con las líneas numeradas. Después seguila al pie de la letra en dos pruebas: una con tres fotos o más en cada pila y otra en la que una pila empieza vacía. Anotá una fila cada vez que vayas a leer un «Mientras»: qué queda en cada pila, cómo está la fila y cuántas comparaciones van.

**2. Por qué termina.** Decí qué cantidad baja en cada vuelta y por qué no puede bajar para siempre. Si tu hoja tiene más de un «Mientras», contestá para cada uno.

**3. Qué se conserva.** Escribí un invariante: una frase que vale cada vez que se va a leer tu primer «Mientras». Tiene que servir para asegurar que la fila queda ordenada y que no se pierde ninguna foto. Explicá por qué vale al empezar, por qué cada vuelta la conserva y qué pasa desde que ese «Mientras» termina hasta Fin.

**4. Cuánto trabajo da.** Con **3 fotos en la azul y 5 en la roja**, ¿cuántas comparaciones hace tu hoja como mínimo y como máximo? Mostrá un par de pilas que llegue a cada número y explicá por qué no puede haber menos ni más.

## Qué entregás

Un solo texto con las cuatro partes numeradas. Escribí las pilas de arriba hacia abajo y la fila de izquierda a derecha. En la hoja, marcá con espacios los renglones corridos.

## Comprobá tu trabajo

Cuando termines, abrí «Compará tu solución», más abajo en esta página. Trae pares de pilas para probar tu hoja, dos hojas que cumplen y cómo decidir si tus razones alcanzan. No hace falta un asistente. Si querés que uno revise tu trabajo, hacelo antes de abrirla: está al final de esta sección.

1. **Compará una parte por vez.** Cada una dice cuándo su objetivo queda en «logrado».
2. **Buscá en tu trabajo el dato que lo muestra** y comprobalo. Seguí tu hoja renglón por renglón, con los papelitos.
3. **Corregí lo que falte** y volvé a comparar.

**Está cumplido cuando los cuatro objetivos quedan en «logrado» y comprobaste un dato de cada uno.** Lo decidís vos. No se promedia: si uno queda en «todavía no», corregí esa parte.

### Si querés ayuda de un asistente

Es optativo. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no», con un dato concreto de tu trabajo. Si falta algo, te nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que comprobó algo que no comprobó o dar por bueno algo que no lo está. No le creas sin mirar:

- **Si dice que tu hoja falla,** pedile las dos pilas con las que falla. Seguí tu hoja con esas pilas, renglón por renglón, con los papelitos.
- **Si dice que anda,** pedile una prueba con una pila vacía y otra con números repetidos, y seguí al menos una.
- **Si discute tu cuenta de comparaciones,** contalas vos con el par de pilas que te muestre.
- **Si dice que una razón no alcanza,** pedile qué deja sin explicar.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés qué escribir primero.** Hacelo con papelitos, mirando solo las dos de arriba. ¿Cuál pasás y qué miraste para decidirlo? Escribí eso, y recién después pensá cuándo se repite.
- **Tu hoja anda en una prueba y en otra se corta.** Marcá el renglón imposible y buscá qué pregunta tendría que haber estado antes. Volvé a la [lectura 3 de la clase 6](../../clases/06-elegir-y-repetir/lectura-3.md).
- **Quedan fotos sin pasar.** Seguí la hoja hasta Fin y mirá qué hay en cada pila en ese momento.
- **No encontrás el invariante.** Mirá tu tabla y preguntate qué es cierto en todas las filas. Que la fila esté ordenada no alcanza: ¿qué relación hay entre la fila y lo que todavía está en las pilas? Volvé a la [lectura 2 de la clase 7](../../clases/07-buscar-y-ordenar/lectura-2.md).
- **No encontrás el mínimo o el máximo.** Probá pilas en las que una se termine muy pronto y pilas en las que las dos duren hasta el final.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la primera parte.

> **Fuente:** el caso, las reglas y las hojas son propios. La procedencia del método está en «Compará tu solución», porque muestra la solución. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
