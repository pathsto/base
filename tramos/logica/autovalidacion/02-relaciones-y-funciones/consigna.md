# Desafío 2 · Decidir si una relación entre conjuntos es una función

Cubre las clases 4 a 6 y se resuelve con lo visto hasta ahí.

**Usa clases para profundizar en todo el desafío:** la 4, la 5 y la 6. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases. Es para practicar y no frena nada.

Recibís dos planillas que no coinciden del todo. Decidís si juntas forman una función, armás una que sí lo sea y corregís una regla general que alguien dio por buena. Validás tu trabajo con un agente o con las soluciones para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. No hay que instalar nada ni crear una cuenta.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar cuando quieras y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 7 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Un museo de pueblo tiene seis piezas y cuatro vitrinas numeradas:

- A = {ánfora, brújula, campana, daga, espejo, farol}
- B = {1, 2, 3, 4}

Dos personas recorrieron el museo por separado y anotaron en qué vitrina vieron cada pieza.

- **Planilla de Abril:** el ánfora en la 2, la brújula en la 1, la campana en la 2 y la daga en la 4.
- **Planilla de Tomás:** la campana en la 2, la daga en la 3 y el espejo en la 1.

Nadie anotó el farol. Llamá **D** al conjunto de piezas que anotó Abril y **f** al conjunto de sus pares (pieza, vitrina). Llamá **E** al conjunto de piezas que anotó Tomás y **g** al de sus pares. La planilla del museo es **R = f ∪ g**.

Tomás dejó esta nota, para cualquier museo: «Si f es una función de D en B y g es una función de E en B, entonces f ∪ g es una función de D ∪ E en B».

## Qué tenés que hacer

1. **La planilla del museo.** Escribí D, E y R por extensión y decí cuántos pares tiene R. Decidí si f es una función de D en B, si g es una función de E en B y si R es una función de A en B. Cuando no lo sea, nombrá todas las piezas que lo impiden y qué condición falla en cada una.
2. **La parte que sirve.** Encontrá el conjunto H más grande de piezas tal que los pares de R que empiezan en H formen una función de H en B. Explicá por qué no se le puede agregar ninguna otra pieza. Decidí si esa función es inyectiva y si es sobreyectiva, con las preimágenes que lo deciden.
3. **El arreglo.** Un cambio es sacar un par de R o agregarle uno. Convertí R en una función de A en B que además sea sobreyectiva, con la menor cantidad de cambios. Explicá por qué con menos no alcanza. Decí también si alguna función de A en B puede ser inyectiva.
4. **La nota.** Mostrá que la nota de Tomás es falsa. Corregila agregando una condición sobre D y E, o sobre las piezas que están en los dos, y demostrá la nota corregida para conjuntos y funciones cualesquiera, no solo para este museo. La condición no puede repetir la conclusión ni obligar a que f y g sean la misma función.

## Qué tenés que lograr

1. **La relación está decidida.** Los conjuntos y los pares son los del caso, y están todas las piezas que impiden que R sea función, cada una con la condición que falla (punto 1).
2. **La función está bien armada.** H es el más grande posible, el arreglo cumple lo pedido con la menor cantidad de cambios, y cada afirmación nombra la pieza, la vitrina o la preimagen que la decide (puntos 2 y 3).
3. **La nota corregida está demostrada.** Hay un contraejemplo de la original, una condición que la arregla y una demostración general de la existencia y la unicidad (punto 4).

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus respuestas a los cuatro puntos, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con el dato de tu trabajo que lo muestra. Si falta algo, nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar el trabajo entero.

Si escribiste en papel, pasalo a texto. No hacen falta los símbolos: podés escribir «está en», «unión», «intersección» y los pares así: (daga, 4).

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, leer mal lo que escribiste o aprobar de más. No le creas sin mirar:

- **Un par o una pieza:** buscala en las planillas del caso. Si el par no está ahí, el agente lo inventó.
- **Una condición:** aplicá la definición a la pieza que nombra. ¿Está en algún par? ¿Está en dos con vitrinas distintas?
- **Un «logrado» en la demostración:** pedile en qué renglón tuyo se usa la condición que agregaste. Si no lo encuentra, la demostración todavía no está completa.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si cambia el caso, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los pares, las decisiones, una demostración y los errores más comunes. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste, para cada uno, el dato que lo muestra. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No sabés si una pieza anotada dos veces rompe la función.** Escribí los pares como conjunto y fijate si quedó uno o dos. Volvé a la [lectura 1 de la clase 4](../../clases/04-conjuntos/lectura-1.md).
- **Dudás entre las dos condiciones.** Armá la tabla con una fila por pieza y recorré las filas. Volvé a la [lectura 1 de la clase 6](../../clases/06-funciones/lectura-1.md).
- **Mezclás inyectiva con función.** Una mira las columnas y la otra, las filas. Volvé a la [lectura 2 de la clase 6](../../clases/06-funciones/lectura-2.md).
- **No sabés cómo empezar la demostración.** Tomá un elemento cualquiera de D ∪ E y preguntate de dónde sale su par. Después suponé que tiene dos pares y separá en casos según de qué planilla viene cada uno.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte 1.

> **Fuente:** el caso y las preguntas son propios. Usa las definiciones de las clases 4 a 6.
