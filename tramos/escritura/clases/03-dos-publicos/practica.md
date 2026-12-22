# Tres avisos, dos notas por aviso

**Ayuda permitida: sin ayuda** para elegir los datos y escribir. **Documentación** para el inglés: podés usar un diccionario. No uses traductores de páginas ni asistentes. Alcanza con papel o con un archivo de texto. No hace falta crear cuentas ni instalar nada.

Los avisos son reales. Los lugares, las personas y los equipos son **ficticios**. Conservá la primera versión de cada nota. Si corregís algo, escribí al lado qué te hizo cambiar.

## Comparar las cabeceras (25 min)

Vas a trabajar con dos avisos: [MFSA 2026-67](https://www.mozilla.org/en-US/security/advisories/mfsa2026-67/), de Firefox, y [MFSA 2026-08](https://www.mozilla.org/en-US/security/advisories/mfsa2026-08/), de Thunderbird, un programa de correo.

Antes de abrirlos, anotá qué datos esperás encontrar en la cabecera y cuál creés que le sirve más a cada lector.

1. Copiá de cada cabecera producto, versión corregida e impacto. Ponelos en una tabla, un aviso por columna.
2. Al lado de cada dato, escribí para qué lo usaría quien administra y para qué lo usaría quien decide. Si alguno no lo usaría, anotalo.
3. Leé las descripciones completas. Buscá en cada aviso un dato que no está en la cabecera y que puede cambiar lo que se decide. Copiá la frase en inglés.
4. ¿Cuál de las dos cabeceras te daría una idea más equivocada si no leyeras lo demás? Justificá con la frase que copiaste.

**Para retomar**, guardá la tabla y las dos frases. Al volver, explicá de memoria qué dato no estaba en cada cabecera.

## Primer aviso: la computadora de la caja (45 min)

Un taller de costura tiene cinco computadoras. Rosa las administra. Omar coordina el taller y decide cuándo se puede interrumpir la caja. Las otras computadoras se pueden actualizar en cualquier momento. Es la mañana del miércoles 15 de julio de 2026. Esta es la lista de Rosa:

| Equipo | Uso | Firefox |
|---|---|---|
| C1 | Caja, abierta de 9 a 18 | 152.0.5 |
| C2 | Diseño | 152.0.5 |
| C3 | Pedidos | 152.0.6 |
| C4 | Depósito | 152.0.4 |
| C5 | Reserva, apagada | sin revisar |

Para actualizar hay que cerrar Firefox. Rosa calcula diez minutos por equipo. La caja se maneja con Firefox. Se puede interrumpir hoy a las 13, con clientes en el local, o después de las 18.

Usá [MFSA 2026-67](https://www.mozilla.org/en-US/security/advisories/mfsa2026-67/) y la [clave de impacto](https://www.mozilla.org/en-US/security/advisories/).

1. Escribí en una frase qué tiene que hacer Rosa después de leer y, en otra, qué tiene que decidir Omar.
2. Armá una tabla con todos los datos que tenés, del aviso y del taller. Marcá si van en la nota de Rosa, en la de Omar, en las dos o en ninguna. En tres filas, explicá por qué.
3. Escribí la nota para Rosa, de hasta seis frases.
4. Escribí la nota para Omar, de hasta seis frases. Si recomendás algo, que se note que es una recomendación.
5. Las dos entradas traen la misma *Description*. Separá sus dos partes y comprobá que ninguna se haya perdido en la nota de Omar.

**Para retomar**, guardá las dos notas. Al volver, tapá el aviso y subrayá en cada una la acción o la decisión. Si no la encontrás en la primera frase, reescribila.

## Segundo aviso: los correos cifrados (45 min)

Un estudio de traducción recibe algunos correos cifrados con OpenPGP: su contenido solo se puede leer después de descifrarlo. Nadia administra las computadoras. Iván coordina al equipo y tiene que decidir si alguien deja de abrir esos correos hasta que Nadia actualice, mañana a primera hora. Es el lunes 2 de febrero de 2026.

| Equipo | Thunderbird | ¿Descifra correos con OpenPGP? | ¿Permite cargar contenido remoto? |
|---|---|---|---|
| T1 | 140.7.0 | Sí | Sí, de algunos remitentes |
| T2 | 140.7.0 | Sí | No, nunca |
| T3 | 140.7.0 | No | Sí |
| T4 | 140.7.1 | Sí | Sí, de algunos remitentes |

*Contenido remoto* es lo que el correo va a buscar a internet cuando lo abrís, como una imagen.

Usá [MFSA 2026-08](https://www.mozilla.org/en-US/security/advisories/mfsa2026-08/). La descripción es una sola idea larga: separala por las palabras *when*, *if* y *and*.

1. Hacé una lista de todo lo que tiene que pasar para que se pueda extraer el contenido del correo. Al lado, copiá la parte de la frase que lo dice.
2. Sin volver a la tabla de equipos, anotá cuántos esperás que cumplan todo. Después revisalos uno por uno.
3. Escribí las dos notas, de hasta seis frases cada una.
4. Tomá la frase de la nota de Iván que cuenta la falla. Escribí una versión que la agrande y otra que la achique. Decí qué palabra de cada una cambió el hecho.
5. Poné lado a lado las cuatro cosas de las dos notas: qué pasa, a quién alcanza, en qué condición y qué falta hacer.

**Para retomar**, guardá la lista de condiciones y las notas. Al volver, decí de memoria por qué T2 y T3 no están en la misma situación que T1.

## Tercer aviso: la salida del jueves (35 min)

Este tramo no tiene preguntas guía. Es el miércoles 17 de diciembre de 2025. Una radio comunitaria cubre mañana una feria con cuatro iPhones. Alguien del equipo leyó el título de [MFSA 2025-97](https://www.mozilla.org/en-US/security/advisories/mfsa2025-97/) y propone suspender la salida hasta actualizar los teléfonos.

Irma dirige la radio y decide si se sale. Es ingeniera y conoce bien los sistemas. Teo es voluntario y no tiene formación técnica. Hoy a la tarde va a revisar y actualizar los teléfonos.

| Teléfono | Firefox for iOS |
|---|---|
| M1 | 143.0 |
| M2 | 144.0 |
| M3 | 144.2 |
| M4 | 145.1 |

*Right-to-Left Override* es un carácter invisible que hace que parte de un texto se muestre de derecha a izquierda. *Spoof* es imitar o falsear.

Entregá una nota para Irma y otra para Teo. Explicá con qué criterio elegiste los datos de cada una y qué frase del aviso responde a la propuesta de suspender.

**Para retomar**, guardá las notas y marcá la que te dé menos seguridad.

## Probá y contrastá (25 min)

1. Elegí un par de notas. Si alguien puede ayudarte, dale una sola y preguntale: «¿Qué harías ahora?». Después dale la otra. Si no hay nadie, dejá pasar un rato y contestá vos, usando solo lo que dice la nota.
2. Antes de escuchar cada respuesta, anotá cuál esperás. Si es otra, buscá la frase que la provocó y corregila.
3. En el campo de práctica dejá la tabla de cabeceras, los tres pares de notas, la lista de condiciones y la corrección que hiciste.
4. Antes de abrir la resolución, anotá en qué nota esperás una diferencia. Después compará los hechos, no las palabras: tus notas pueden estar bien y sonar distintas.

> **Fuentes:** Mozilla, [MFSA 2026-67](https://www.mozilla.org/en-US/security/advisories/mfsa2026-67/), [MFSA 2026-08](https://www.mozilla.org/en-US/security/advisories/mfsa2026-08/), [MFSA 2025-97](https://www.mozilla.org/en-US/security/advisories/mfsa2025-97/) e [Impact key](https://www.mozilla.org/en-US/security/advisories/), consultados el 22 de diciembre de 2026, [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Los casos, las listas de equipos y las consignas son propios.
