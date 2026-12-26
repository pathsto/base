# Desafío 2 · Escribir y justificar instrucciones en papel

Cubre las clases 5 a 7 y se resuelve con lo visto hasta la 7.

**Usa clases para profundizar en todo el desafío:** la 5, la 6 y la 7. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases. Es para practicar y no frena nada.

Escribís una hoja de instrucciones para un pedido nuevo, la seguís como si fueras la máquina y explicás por qué sirve siempre. Después validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: tus clases.** Podés releer las clases 1 a 7. El asistente entra recién para validar.
- **Dónde se hace.** En papel. Ayuda recortar 16 papelitos y escribirles un número. Para validar con un agente vas a tener que pasar tu trabajo a texto.
- **Cuánto lleva.** Alrededor de una hora y media. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 8 o con otro tramo aunque no lo hayas terminado.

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

## Qué tenés que lograr

1. **Tu hoja cumple con cualquier par de pilas permitido.** Llega a Fin sin nada imposible, con todas las fotos en la fila y en orden. Tus dos pruebas muestran lo que dice la hoja, no lo que querías que hiciera.
2. **Explicás por qué termina,** con una cantidad que baja en cada vuelta.
3. **Explicás qué se conserva,** y de ahí sale que la fila final está ordenada y completa.
4. **Contás el trabajo.** El mínimo y el máximo son los de tu hoja, con un par de pilas para cada uno y la razón de que no haya menos ni más.

## Qué entregás

Un solo texto con las cuatro partes numeradas. Escribí las pilas de arriba hacia abajo y la fila de izquierda a derecha. En la hoja, marcá con espacios los renglones corridos.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con un dato concreto de tu trabajo. Si falta algo, te nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que comprobó algo que no comprobó o aprobar de más. No le creas sin mirar:

- **Si dice que tu hoja falla,** pedile las dos pilas con las que falla. Seguí tu hoja con esas pilas, renglón por renglón, con los papelitos.
- **Si dice que anda,** pedile una prueba con una pila vacía y otra con números repetidos, y seguí al menos una.
- **Si discute tu cuenta de comparaciones,** contalas vos con el par de pilas que te muestre.
- **Si dice que una razón no alcanza,** pedile qué deja sin explicar.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae pares de pilas para probar tu hoja, dos hojas que cumplen y cómo decidir si tus razones alcanzan. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No sabés qué escribir primero.** Hacelo con papelitos, mirando solo las dos de arriba. ¿Cuál pasás y qué miraste para decidirlo? Escribí eso, y recién después pensá cuándo se repite.
- **Tu hoja anda en una prueba y en otra se corta.** Marcá el renglón imposible y buscá qué pregunta tendría que haber estado antes. Volvé a la [lectura 3 de la clase 6](../../clases/06-elegir-y-repetir/lectura-3.md).
- **Quedan fotos sin pasar.** Seguí la hoja hasta Fin y mirá qué hay en cada pila en ese momento.
- **No encontrás el invariante.** Mirá tu tabla y preguntate qué es cierto en todas las filas. Que la fila esté ordenada no alcanza: ¿qué relación hay entre la fila y lo que todavía está en las pilas? Volvé a la [lectura 2 de la clase 7](../../clases/07-buscar-y-ordenar/lectura-2.md).
- **No encontrás el mínimo o el máximo.** Probá pilas en las que una se termine muy pronto y pilas en las que las dos duren hasta el final.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, las reglas y las hojas son propios. La procedencia del método está en `comparar.md`, porque muestra la solución. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
