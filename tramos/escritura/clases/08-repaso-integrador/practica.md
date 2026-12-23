# El aviso y tu informe

**Ayuda permitida: sin ayuda** para decidir, corregir y escribir. **Documentación** para el inglés: podés usar un diccionario. No uses traductores de páginas ni asistentes. Alcanza con papel o con un archivo de texto. No hace falta crear cuentas, instalar nada ni publicar.

Conservá la primera versión de todo. Si la vas a hacer en dos sesiones, cortá después de «Un aviso para dos públicos».

## Un aviso para dos públicos (40 min)

El aviso es real: [MFSA 2025-79](https://www.mozilla.org/en-US/security/advisories/mfsa2025-79/), publicado el 28 de septiembre de 2025. Es de Firefox for iOS, el navegador de Mozilla para iPhone. *Incognito* y *private tabs* se refieren a la navegación privada. Una *cookie* es un dato que un sitio guarda en el navegador. *Non-HTML* es lo que no es una página web, como un PDF.

El lugar es ficticio. Un centro vecinal presta cuatro dispositivos. Es la mañana del lunes 29 de septiembre de 2025.

| Equipo | Qué es | Navegador | Cómo se usa |
|---|---|---|---|
| E1 | iPhone | Firefox for iOS 143.0 | Lo piden varias personas por día. Usan pestañas privadas para sus trámites |
| E2 | iPhone | Firefox for iOS 143.1 | Igual que E1 |
| E3 | iPhone | Firefox for iOS 143.0 | Lo usa solo una persona del centro, sin pestañas privadas |
| E4 | Tableta con Android | Firefox 143.0 | Igual que E1 |

Elba administra los equipos y llega a las 14. Actualizar uno lleva diez minutos. Matías atiende desde las 10 y decide si E1 se presta antes de que llegue Elba.

Antes de abrir el aviso, anotá cuántos de los cuatro equipos esperás que alcance.

1. Copiá de la cabecera el producto, la versión corregida, el impacto y la fecha.
2. Leé la descripción y armá dos columnas: **alcance** e **impacto**. En cada una, copiá las palabras del aviso que lo dicen.
3. Revisá los equipos uno por uno. ¿Llega hoy? Escribí sí, no o no se sabe, y qué palabra del aviso o dato de la tabla lo muestra.
4. Anotá tres cosas que querrías saber y el aviso no dice. No las completes con lo que te parezca probable.
5. Escribí una nota para Elba y otra para Matías, de hasta seis frases cada una. Si recomendás algo, que se note.
6. Poné las dos notas lado a lado. ¿Coinciden en qué pasa, a quién llega y en qué condición?

Si la página no abre, usá esta copia del 22 de diciembre de 2026 y anotalo:

> **Impact** moderate. **Products** Firefox for iOS. **Fixed in** Firefox for iOS 143.1.
>
> **CVE-2025-10859: Data stored in cookies for non-HTML content while browsing Incognito could be viewed after closing private tabs.** Cookie storage for non-HTML temporary documents was being shared incorrectly with normal browsing content, allowing information from private tabs to escape Incognito mode even after the user closed all tabs.

**Para retomar**, guardá las dos columnas y las notas.

## Cerrar el informe (60 min)

**Si tenés las dos versiones de un hallazgo tuyo**, cerralas acá con los seis puntos de abajo. En el 1, compará todas las frases de tu versión ejecutiva con la técnica. Si te falta una versión, o no tenés un hallazgo, cerrá este.

Caso ficticio. Una sociedad de fomento presta una sala de ensayo. Las reservas entran por un formulario. Lila coordina la sala y te dio permiso para revisar. Escribiste esta **versión técnica**, con la cuenta bien hecha:

> **Para quién.** Para alguien que usa planillas y no conoce la sala.
>
> **Qué se verifica.** ¿Cuántas reservas confirmadas de la semana del 12 al 17 de octubre de 2026 se pisan con otra?
>
> **Material.** `reservas.csv`, copiado el lunes 19 de octubre de 2026.
>
> **Pasos.** Si en algún paso no ves lo que dice, no sigas. Anotá el número del paso y qué ves.
> 1. Abrí `reservas.csv`. Tienen que verse 10 filas, de R1 a R10.
> 2. Dejá solo las que dicen «Confirmada» y anotá cuántas quedan.
> 3. Compará las del mismo día. Dos reservas se pisan si comparten alguna hora. Si una empieza cuando termina la otra, no se pisan.
> 4. Contá las reservas que se pisan con otra y anotá sus números.
>
> **Resultado** (en otra hoja)**.** 4 de 9: R1 con R2 y R8 con R9.
>
> **Qué no demuestra.** Qué pasó en otras semanas. Tampoco si los grupos se cruzaron en la sala: nadie anotó quién vino.

| N.º | Día | Horario | Estado |
|---|---|---|---|
| R1 | Lunes 12 | 18 a 20 | Confirmada |
| R2 | Lunes 12 | 19 a 21 | Confirmada |
| R3 | Martes 13 | 18 a 20 | Confirmada |
| R4 | Martes 13 | 20 a 22 | Confirmada |
| R5 | Miércoles 14 | 17 a 19 | Confirmada |
| R6 | Miércoles 14 | 18 a 20 | Cancelada |
| R7 | Jueves 15 | 19 a 21 | Confirmada |
| R8 | Viernes 16 | 18 a 21 | Confirmada |
| R9 | Viernes 16 | 20 a 22 | Confirmada |
| R10 | Sábado 17 | 10 a 12 | Confirmada |

Datos del lugar:

- El martes 20 pediste en el formulario, con permiso de Lila, un horario que ya estaba ocupado. Lo aceptó sin avisar. Después lo cancelaste. Guardaste una captura.
- El lunes 5 de octubre se cambió el formulario. Nadie miró las reservas anteriores.
- El viernes 23, Lila les confirma a los grupos los horarios de la semana siguiente.
- Confirmar las reservas a mano lleva unos diez minutos por día.
- El arreglo del formulario estaría listo el lunes 2 de noviembre.

Este es el borrador de la **versión ejecutiva**:

> (1) Lila, necesito que decidas a más tardar el viernes 23 si confirmamos las reservas a mano hasta que se arregle el formulario o seguimos como hasta ahora. (2) En la semana del 12 al 17 de octubre se pisaron 4 de las 10 reservas. (3) Dos grupos se quedaron sin ensayar. (4) El formulario aceptó un horario ocupado sin avisar cuando lo probé el martes 20. (5) El problema empezó el lunes 5, con el cambio del formulario. (6) Confirmar a mano lleva unos diez minutos por día. (7) El arreglo estaría listo el lunes 2 de noviembre.

Un asistente te propuso dos títulos: «Caos en la sala de ensayo» y «Reservas superpuestas en la sala de ensayo». Usaste el segundo.

En la carpeta que pensás publicar hay esto:

- `informe-tecnico.md`, la versión técnica.
- `resumen-ejecutivo.md`, dirigido a Lila, con su nombre y apellido.
- `reservas.csv`. Además de las cuatro columnas de arriba, tiene el nombre y el teléfono de quien reservó.
- `captura-formulario.png`. Arriba de todo se ve una pestaña con el correo de Lila.
- `notas.txt`, con la dirección y la contraseña del panel del formulario.
- Dos commits. En el primero guardaste todo. En el segundo borraste `notas.txt`. Todavía no publicaste nada.

1. **Las dos versiones.** Anotá cuántas frases del borrador esperás corregir. Después revisalas una por una. Buscá también qué le falta a cada versión.
2. **La ejecutiva.** Escribila corregida, de hasta ocho frases, con el alcance, el impacto y una medida.
3. **La verificación.** Armá la tabla de cuatro columnas de la segunda lectura, con una fila por resultado. Con este caso, al menos dos: las reservas que se pisan y lo que hizo el formulario.
4. **La ayuda.** Escribí qué se pidió, qué se descartó y por qué, y cómo se comprobó lo que se aceptó. Si con tu hallazgo no tuviste ayuda, escribí eso.
5. **La carpeta.** Decidí qué hacés con cada archivo y con el historial. No publiques nada como parte de esta práctica.
6. **La última lectura.** Elegí un camino:
   - **Con otra persona:** dale la técnica sin el resultado. Pedile que repita los pasos y compará.
   - **Sin otra persona:** tomate un descanso, que no cuenta en estos minutos. Poné el reloj en diez minutos y seguí los pasos al pie de la letra. Después contestá la lista.

**Lista para la última lectura.** Contestá sí o no y señalá dónde está.

- ¿Repetí la cuenta con los pasos escritos y dio lo mismo?
- ¿Los números son iguales en las dos versiones?
- ¿El límite que puede cambiar la decisión está en las dos?
- ¿Cada resultado tiene su evidencia y dice quién lo comprobó?
- ¿Se entiende a quién llega y qué le pasa?
- ¿Queda algún dato que señale a una persona real o abra algo privado?

Si una respuesta es no, corregí eso y volvé a contestar esa pregunta. Si la cuenta no da lo mismo, buscá el primer paso donde te separaste. Si no aparece nada, anotalo: no inventes una corrección.

La lista te ayuda a encontrar lo que falta. **No reemplaza la revisión de dos pares y de quien mantiene el camino.** Si lo cerraste sin otra persona, escribí en el informe de verificación «repetido solo por quien lo escribió».

**Para retomar**, guardá la carpeta como quedó y lo que falta.

## Contrastá (10 min)

En el campo de práctica dejá las dos columnas del aviso con sus notas, la ejecutiva corregida, la tabla de verificación y lo que decidiste sobre la carpeta. Antes de abrir la resolución, anotá en qué parte esperás una diferencia. Después compará los hechos, no las palabras.

> **Fuentes:** Mozilla, [MFSA 2025-79](https://www.mozilla.org/en-US/security/advisories/mfsa2025-79/), consultado el 22 de diciembre de 2026, [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: selección de campos y explicación de términos. El centro vecinal, la sala de ensayo y las consignas son propios.
