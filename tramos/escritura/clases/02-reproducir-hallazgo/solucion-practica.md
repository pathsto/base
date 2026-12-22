# Compará la regla antes que el número

En los archivos que escribiste hay más de un resultado correcto. Lo que tiene que cumplirse es que tu regla esté escrita y que, al seguirla, salgan tus filas.

## Ubicar las partes de un informe

1. «it must allow any reader to perfectly replicate your method»: cualquier persona tiene que poder repetir tu método. El libro usa *replicate* en el sentido común de repetir. En The Turing Way, *replicable* es otra cosa: los mismos pasos con otros datos.
2. La lista de los materiales y una descripción detallada del procedimiento, en orden cronológico.
3. Los datos van en *Results* y la interpretación, en *Discussion*. La frase es «In the Results section, you should avoid interpreting or explaining your data, as this belongs in your Discussion section».
4. Las frases:

| Frase | Sección | Por qué |
|---|---|---|
| a | *Materials and Methods* | Dice qué se miró |
| b | *Materials and Methods* | Es una regla del procedimiento |
| c | *Results* | Es lo que se obtuvo |
| d | *Discussion* | Interpreta; la lista no lo muestra |
| e | *Appendices* o *Materials and Methods* | El libro manda al apéndice las tablas completas. También es el material de partida, así que las dos ubicaciones sirven |

## Escribir el archivo

Un archivo posible:

- **Hallazgo.** De las 10 herramientas devueltas hasta el 17 de abril de 2026, 3 volvieron después de su vencimiento.
- **Material.** Planilla de préstamos del centro, copiada el viernes 17 de abril de 2026 al cerrar, con 12 filas (P01 a P12). La copia está guardada junto con este archivo.
- **Pasos.**
  1. Apartar las filas que tienen vacía la columna Volvió. Tienen que quedar 10.
  2. En cada fila, tomar la fecha de Vence. Si la nota dice que se renovó, usar la fecha nueva.
  3. Marcar las filas en las que Volvió es posterior a esa fecha. Si es el mismo día, no se marca.
  4. Contar las marcadas y anotar sus números.
- **Resultado.** 3 de 10: P02, P06 y P09. Las otras 7 volvieron a tiempo.
- **Interpretación.** Quizá quien lo dijo recordaba las demoras más largas: la sierra, de 4 días, y la escalera, de 3.
- **Qué no demuestra.** Por qué volvieron tarde, ni si pasa lo mismo en otros meses. Tampoco que las fechas estén bien anotadas.

Con ese resultado, «siempre» no se sostiene. La interpretación, en cambio, es una suposición: la planilla no muestra en qué pensaba esa persona.

## Buscarle otra lectura

| Si la regla es… | Total | Filas |
|---|---|---|
| La del archivo de arriba | 3 de 10 | P02, P06, P09 |
| El mismo día también es tarde | 6 de 10 | Se suman P01, P05, P07 |
| No se mira la renovación | 4 de 10 | Se suma P04 |
| También cuenta lo vencido que no volvió | 4 de 12, o 4 de 11 si se aparta P11, que todavía no venció | Se suma P08 |
| Se dividen las devueltas tarde por todos los préstamos | 3 de 12 | P02, P06, P09 |
| Se revisa de abajo hacia arriba | 3 de 10 | P02, P06, P09 |

La última lectura no cambia nada, así que no hace falta aclarar el orden. Las demás cambian el total de tardías o el total general, y el paso tiene que decidir entre ellas.

La tercera y la cuarta dan 4 herramientas tarde. Una agrega P04 y la otra, P08. Si el archivo dijera solo «4 tarde», nadie notaría que contaron cosas distintas. Lo que permite verlo es la lista de filas.

## Un hallazgo sobre una fuente real

El aviso tiene 14 entradas.

| Regla | Total | Entradas |
|---|---|---|
| El título dice *use-after-free* | 5 de 14 | CVE-2026-84119, 84120, 84121, 84122 y 84124 |
| Lo dice el título o la descripción | 6 de 14 | Las anteriores y CVE-2026-84641 |
| El título **empieza** con *Use-after-free* | 3 de 14 | CVE-2026-84120, 84122 y 84124 |

Las tres cuentas están bien hechas y responden preguntas distintas. La tercera deja afuera dos títulos que dicen «Sandbox escape due to use-after-free», así que sirve solo si el hallazgo habla de cómo empieza el título.

El buscador encuentra 6 apariciones. Si contaste solo títulos, la que sobra está en la descripción de CVE-2026-84641: «A malicious IMAP server can trigger use-after-free and heap-memory disclosure».

Un hallazgo posible: «En MFSA 2026-87, consultado el 22 de diciembre de 2026, 5 de las 14 entradas nombran *use-after-free* en el título».

**Qué no podés afirmar:** que las otras 8 o 9 entradas sean de otro tipo de falla. Hay entradas sin descripción, y dos hablan de errores de memoria (*memory corruption*) sin decir cuáles. El aviso dice cómo las describe Mozilla. No comprobaste las fallas en el programa.

## Cuatro personas repiten el mismo archivo

| Persona | Qué se puede decir | Primera diferencia | Cambio en el archivo |
|---|---|---|---|
| Bruno | Reprodujo el resultado: mismo material, mismo total, mismos ingresos | Ninguna | Ninguno necesario por su resultado |
| Carla | No lo reprodujo, aunque el total coincide. Incluyó E5 y le faltó E1 | Paso 2, por E5. Lo de E1 fue de ejecución | Escribir: «Marcar los ingresos anteriores a las 9:00 y los posteriores a las 17:00. Las 9:00 y las 17:00 en punto están dentro del horario» |
| Darío | No contradice a Lola. Contó sobre otra versión del libro | Material | Ninguno indispensable: el archivo ya indicaba usar la foto. Se puede reforzar en el paso 1: «En la foto, mirar la hora…» |
| Elsa | Reprodujo el conteo. La conclusión sobre el horario no sale de esos pasos | Ninguna en el resultado | Separar resultado e interpretación. Para decidir el horario harían falta otros datos, como más días o los motivos de los ingresos |

El caso de Carla es el que más engaña. E5 llegó a las 17:00 en punto y el paso original no aclaraba qué hacer con ese borde. E1, a las 8:40, sí estaba fuera de horario con cualquier lectura: ahí hubo un descuido. El nuevo paso ayuda con las dos cosas, porque nombra los dos extremos.

El resultado de Darío sirve para otro hallazgo: «Con las anotaciones del domingo, fueron 5 de 9». Si las dos horas agregadas son correctas, ese describe mejor el sábado. Aun así, el de Lola sigue diciendo lo que había en la foto. Le convendría aclarar en la frase «según el libro, el sábado a las 20:00».

> **Fuentes:** The Turing Way Community, [«Definitions»](https://book.the-turing-way.org/reproducible-research/overview/overview-definitions/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Suzan Last, [Technical Writing Essentials](https://openlibrary-repo.ecampusontario.ca/jspui/bitstream/123456789/636/6/Technical-Writing-Essentials-1563391799.html), §7.6 (2019), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Mozilla, [MFSA 2026-87](https://www.mozilla.org/en-US/security/advisories/mfsa2026-87/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: selección de citas, traducción, conteo y análisis propio.
