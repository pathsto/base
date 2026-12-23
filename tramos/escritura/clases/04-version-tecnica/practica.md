# Un informe, un intento y una corrección

**Ayuda permitida: sin ayuda** para escribir, contar y decidir. **Documentación** para el inglés: podés usar un diccionario. No uses traductores de páginas ni asistentes. Alcanza con papel o con un archivo de texto. No hace falta crear cuentas ni instalar nada.

Conservá la primera versión de todo. Si corregís algo, escribí al lado qué te hizo cambiar.

## Leer sobre quién lee (30 min)

Abrí [«Audience»](https://developers.google.com/tech-writing/one/audience), de *Technical Writing One*. Está en inglés y la página calcula 10 minutos de lectura. Vas a tardar más, porque también vas a escribir.

Antes de leer, anotá qué tres cosas averiguarías sobre la persona que va a seguir un informe tuyo.

1. Copiá la ecuación del comienzo y escribila con tus palabras.
2. Copiá la frase que dice que el oficio (*role*) no alcanza. Anotá qué otras dos cosas influyen en lo que alguien sabe. Buscá *proximity*, que es cercanía, y *time*.
3. Explicá en dos frases qué es la *curse of knowledge*, la maldición del conocimiento.
4. Hacé el primer ejercicio, el del párrafo sobre el lenguaje C. Escribí tu lista antes de abrir la respuesta. Después anotá una palabra que se te haya pasado y por qué creés que pasó.

Si la página no abre, trabajá con la primera lectura de esta clase, salteá los puntos 3 y 4 y anotá que quedaron pendientes.

**Para retomar**, guardá las dos frases copiadas. Al volver, decí la ecuación de memoria.

## Escribir para una persona definida (50 min)

Si ya tenés un hallazgo en tu dossier de Pensamiento crítico, usalo y elegí a una persona real que pueda repetirlo. Si no, usá este caso.

El aviso es real: [MFSA 2026-75](https://www.mozilla.org/en-US/security/advisories/mfsa2026-75/), de Firefox ESR 115.39. Alguien lo leyó y dijo: «Casi todo lo que arreglaron es de gráficos». El título de casi todas las entradas nombra un **componente** (*component*), que es la parte del programa donde está la falla.

El lector es ficticio. Abel atiende la mesa de ayuda de una escuela. Usa el navegador todo el día, lee inglés con diccionario y nunca abrió un aviso de Mozilla. Mañana tiene que repetir tu cuenta sin poder preguntarte.

1. Convertí la frase en una pregunta que se conteste contando. Escribí tu regla y anotá qué número esperás. Después contá y guardá el resultado en otra hoja, con los códigos.
2. Hacé la resta para Abel. Armá una tabla con al menos seis cosas que hace falta saber para repetir la cuenta. Al lado de cada una, poné si Abel la sabe y si va en el informe. Incluí al menos una que no vaya.
3. Escribí el informe con estas partes: para quién, qué se verifica, material, pasos, resultado y qué no demuestra.
4. En cada paso, subrayá dónde, qué hacer y qué se tiene que ver. Si no pusiste control, escribí al margen por qué: el error se notaría solo, o el único control posible contaría el resultado.
5. Revisá los controles: pueden decir cuántas entradas hay que revisar, no cuántas cumplen tu regla.

En **Material**, anotá la fecha en que abriste el aviso y guardá una copia, por ejemplo en PDF. Si la página no abre o ya no coincide, usá esta copia de los títulos, del 22 de diciembre de 2026:

| Código | Título |
|---|---|
| CVE-2026-74934 | Site isolation issue in the Graphics: CanvasWebGL component |
| CVE-2026-74935 | Privilege escalation in the DOM: Networking component |
| CVE-2026-74939 | Privilege escalation in the DOM: Navigation component |
| CVE-2026-74943 | Use-after-free in the Graphics: ImageLib component |
| CVE-2026-74945 | Information disclosure in the Graphics: Text component |
| CVE-2026-74948 | Information disclosure in the Graphics component |
| CVE-2026-74940 | Use-after-free in the Graphics: Text component |
| CVE-2026-74969 | Race condition, use-after-free in the Layout: Text and Fonts component |
| CVE-2026-74942 | Privilege escalation in the Remote Settings Client component |
| CVE-2026-74946 | Information disclosure due to incorrect boundary conditions in the Graphics: CanvasWebGL component |
| CVE-2026-74973 | Race condition, use-after-free in the Graphics component |
| CVE-2026-74974 | Same-origin policy bypass in the Graphics: ImageLib component |
| CVE-2026-74990 | Internally found bugs fixed in Firefox ESR 115.39, Firefox ESR 140.14, Firefox ESR 153.1 and Firefox 154 |

**Para retomar**, guardá el informe y, aparte, la hoja con el resultado.

## Probar y corregir el primer paso (45 min)

Antes de empezar, anotá en qué paso esperás la primera diferencia. Después elegí un camino.

**Con otra persona.** Dale el informe y el material, sin el resultado. Pedile que anote qué hizo y qué le quedó en cada paso. No expliques nada. Si se parece poco a tu lector, anotá en qué: alguien que conoce estos avisos puede completar solo lo que a Abel le faltaría.

**Sin otra persona.** Tomate un descanso, que no cuenta en estos minutos. Cerrá todo y seguí el informe al pie de la letra. Anotá qué dice cada paso y qué hiciste que el paso no dice.

Con cualquiera de los dos:

1. Armá el registro en una tabla: paso, qué hizo, qué le quedó, qué tenía que quedar.
2. Marcá el primer paso donde quedó algo distinto, o el primero donde hiciste algo que el texto no dice y que podría cambiar lo que queda.
3. Decidí si el texto lo permitía. Si es así, corregilo.
4. Volvé a probar desde ese paso. Anotá quién lo hizo y si ya había escuchado tu explicación.

**Si algo no sale:**

- Si la persona no puede seguir, anotá el paso y sus palabras. Después ayudala y marcá el resto como «con ayuda».
- Si no aparece ninguna diferencia, anotalo: a esa persona el texto le alcanzó. Después buscá un paso que admita otra lectura y probala. Si tampoco encontrás, no inventes una corrección. La vas a hacer en la parte que sigue.

**Para retomar**, guardá el registro y las dos versiones del paso.

## Dos personas siguen el mismo informe (40 min)

Esta parte no tiene preguntas guía. Caso ficticio. Mirta escribió este informe sobre la alarma de un club. El registro de la alarma se copió el lunes 10 de agosto de 2026.

> **Qué se verifica.** ¿Cuánto movimiento hubo fuera del horario del club, de 8:00 a 22:00?
>
> **Material.** `alarma.csv`, guardado junto con este informe.
>
> **Pasos.**
> 1. Abrí `alarma.csv`. Tienen que verse 12 filas.
> 2. Dejá solo los eventos que importan.
> 3. Marcá los que están fuera del horario del club.
> 4. Exportá la lista con el formato de siempre.
> 5. Contá los marcados y el total que dejaste. Anotá los números de fila.

| N.º | Día | Hora | Puerta | Evento |
|---|---|---|---|---|
| 1 | Lunes 3 | 08:55 | Principal | Apertura |
| 2 | Lunes 3 | 23:10 | Depósito | Apertura |
| 3 | Martes 4 | 07:40 | Principal | Apertura |
| 4 | Martes 4 | 22:30 | Principal | Cierre |
| 5 | Miércoles 5 | 00:20 | Depósito | Apertura |
| 6 | Miércoles 5 | 00:25 | Depósito | Cierre |
| 7 | Jueves 6 | 09:05 | Principal | Apertura |
| 8 | Jueves 6 | 22:05 | Principal | Apertura |
| 9 | Viernes 7 | 21:50 | Depósito | Apertura |
| 10 | Viernes 7 | 22:40 | Depósito | Prueba |
| 11 | Sábado 8 | 06:15 | Principal | Apertura |
| 12 | Sábado 8 | 23:30 | Principal | Cierre |

El resultado de Mirta, en otra hoja, es 5 de 8: filas 2, 3, 5, 8 y 11.

Noemí es tesorera desde esta semana. Usa planillas a diario y nunca vio la alarma. Ciro instaló la alarma y arma con Mirta el resumen de cada mes. Lo intentaron por separado:

| Paso | Noemí | Ciro |
|---|---|---|
| 1 | «12 filas» | «12 filas» |
| 2 | «Listo. Saqué la prueba. Quedaron 11» | «Quedaron 8» |
| 3 | «Listo. Marqué 8» | «Marqué 5» |
| 4 | «¿Qué formato es el de siempre? Perdí un buen rato. Este es el paso que hay que arreglar» | «Exportada» |
| 5 | «Lo conté sin exportar: 8 de 11. Filas 2, 3, 4, 5, 6, 8, 11 y 12» | «5 de 8: filas 2, 3, 5, 8 y 11» |

Entregá el informe corregido hasta donde lo puedas justificar con estos dos intentos. Explicá qué cambiaste primero y qué dato te llevó ahí, qué dejaste como estaba, qué muestra el intento de Ciro y qué falta probar.

**Para retomar**, guardá el informe corregido y marcá la decisión que te dé menos seguridad.

## Contrastá (10 min)

En el campo de práctica dejá la resta para tu lector, el informe, el registro del intento, las dos versiones del paso y el informe corregido de la alarma. Antes de abrir la resolución, anotá en qué parte esperás una diferencia. Si tu número es otro, compará primero las reglas.

> **Fuentes:** Google, [«Audience»](https://developers.google.com/tech-writing/one/audience), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Mozilla, [MFSA 2026-75](https://www.mozilla.org/en-US/security/advisories/mfsa2026-75/), consultado el 22 de diciembre de 2026, [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: lista de los códigos y los títulos, sin los demás campos. Los casos y las consignas son propios.
