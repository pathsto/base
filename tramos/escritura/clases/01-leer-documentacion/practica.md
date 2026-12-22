# Cuatro lecturas con evidencia

**Ayuda permitida:** sin ayuda en la primera vuelta de cada tramo, solo las páginas indicadas, papel y lápiz. En la segunda vuelta, **documentación**: un diccionario para palabras sueltas. No uses traductores de páginas ni asistentes. No hace falta crear cuentas ni instalar nada.

En cada tramo, **anotá qué esperás encontrar antes de abrir la página**. Conservá la primera versión de tus fichas. Si corregís algo, escribí al lado qué frase te hizo cambiar.

Usá esta ficha para cada dato:

| Dato | Valor | Cita textual en inglés | Lugar en la página | Dice, condiciona o no dice |
|---|---|---|---|---|

Los equipos y el formulario de la práctica son ficticios. Los avisos y la documentación son reales.

## Ubicar (30 min)

Abrí [MFSA 2026-111](https://www.mozilla.org/en-US/security/advisories/mfsa2026-111/).

1. Hacé la primera pasada en cinco minutos, con reloj. Anotá producto, versión corregida e impacto del encabezado. Todavía no leas las descripciones.
2. Hacé una lista de las entradas con su código y su nivel. Señalá cuáles tienen *Description* y cuáles no.
3. Buscá la entrada con el nivel más bajo. Compará su título con la definición de ese nivel en [Impact key](https://www.mozilla.org/en-US/security/advisories/). ¿Qué palabras coinciden?
4. Escribí una frase que sería falsa si alguien copiara el impacto del encabezado para todas las entradas.

**Para retomar**, guardá la ficha y la lista. Al volver, reconstruí de memoria en qué orden recorriste la página.

## Comprobar condiciones (45 min)

Abrí [MFSA 2026-115](https://www.mozilla.org/en-US/security/advisories/mfsa2026-115/). Es un aviso de Thunderbird, un programa de correo.

1. Primera pasada: producto, versión corregida, impacto y lista de entradas.
2. Segunda pasada: para cada una de las cuatro entradas, copiá la frase que indica **en qué situación** ocurre la falla o **a quién** alcanza. Si una entrada tiene dos condiciones distintas, separalas. Si una entrada no lo dice, anotalo.
3. Mientras leés, armá dos columnas de palabras desconocidas: «me frena» y «puede esperar». Una palabra va en la primera si cambia quién, qué versión o en qué condición. Buscá en el diccionario solo esas.
4. Debajo del encabezado hay una nota que empieza con *Many of these flaws*. Alguien la lee y dice: «Entonces, si solo uso el correo, ninguna de estas fallas me toca». Respondé con una cita de la nota y otra de una entrada.

**Para retomar**, guardá lo que anotaste de las cuatro entradas. Al volver, tapá las citas y explicá una con tus palabras. Después compará.

## Elegir la versión (40 min)

Abrí [MFSA 2024-51](https://www.mozilla.org/en-US/security/advisories/mfsa2024-51/). Firefox ESR (*Extended Support Release*) es una edición de Firefox con soporte extendido. El aviso la nombra como un producto aparte.

Antes de abrirlo, anotá cuántas versiones corregidas esperás encontrar.

| Equipo | Programa instalado |
|---|---|
| A | Firefox 131.0.1 |
| B | Firefox ESR 128.3.1 |
| C | Firefox ESR 115.15.0 |
| D | Thunderbird 128.3.0 |

1. Para cada equipo, escribí qué versión corregida le corresponde según el aviso, o por qué el aviso no alcanza. Agregá la cita.
2. Si el aviso no alcanza para alguno, buscá ese programa en los títulos de los avisos de los días siguientes, dentro de la [lista de Mozilla](https://www.mozilla.org/en-US/security/advisories/). Abrí el que corresponda, confirmá que trae el mismo CVE y completá la fila.
3. Encontrá la frase con *in the wild*. Es una expresión hecha: traducila por lo que comunica. Después anotá qué dato sobre los ataques te gustaría tener y el aviso no da.
4. Probá la regla «si mi número es mayor que alguno de los corregidos, ya estoy bien». Inventá una versión que la haga fallar.

**Para retomar**, guardá la tabla. Al volver, decidí de nuevo el equipo C sin mirar.

## Otro tipo de documento (40 min)

Este tramo no tiene preguntas guía. Usá las dos pasadas para decidir. Un *radio button* es una opción de un grupo en el que se elige una sola. Un *checkbox* es una casilla que se marca o no.

Un formulario web ficticio pide datos para inscribirse en un club. Quien lo armó usó `required`, un atributo que marca un campo como obligatorio. Un **atributo** es una palabra que se le agrega a un campo para cambiar cómo se comporta. En MDN, casi todos los campos de un formulario aparecen como `input`. No necesitás saber programar: la respuesta está en la documentación de [`required` en MDN](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required).

Decidí si cada afirmación es correcta:

1. «El campo Número de socio tiene `required` y también `readonly`, que impide cambiarlo. Está vacío, así que el formulario no se va a poder enviar.»
2. «Hay tres turnos en un grupo de *radio buttons* con el mismo nombre. Solo Mañana tiene `required`. Entonces hay que elegir Mañana.»
3. «Hay tres *checkboxes* con el mismo nombre. Solo Acepto las reglas tiene `required`. Con marcar cualquiera de los tres alcanza.»
4. «El color de la camiseta se elige en un campo de tipo *color*. Ponerle `required` no agrega ninguna exigencia.»

Entregá un dictamen por afirmación, con la cita, la sección donde está y un cambio en el caso que daría vuelta tu respuesta.

**Para retomar**, guardá los cuatro dictámenes y marcá el que te dé menos seguridad.

## Contrastá (10 min)

Antes de abrir la resolución, anotá en qué fila esperás encontrar una diferencia. En el campo de práctica dejá las fichas de los tres avisos, la tabla de equipos y los cuatro dictámenes. Después compará. Si algo difiere, buscá la primera frase que leíste de otra manera. Si todo coincide, elegí una cita y comprobá que esté palabra por palabra en la página.

> **Fuentes:** Mozilla, [MFSA 2026-111](https://www.mozilla.org/en-US/security/advisories/mfsa2026-111/), [MFSA 2026-115](https://www.mozilla.org/en-US/security/advisories/mfsa2026-115/), [MFSA 2024-51](https://www.mozilla.org/en-US/security/advisories/mfsa2024-51/) e [Impact key](https://www.mozilla.org/en-US/security/advisories/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). MDN contributors, [HTML attribute: required](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required), [CC BY-SA 2.5 o posterior](https://creativecommons.org/licenses/by-sa/2.5/). Páginas consultadas el 22 de diciembre de 2026. Los equipos, el formulario y las consignas son propios.
