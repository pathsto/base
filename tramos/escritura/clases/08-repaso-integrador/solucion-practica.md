# Compará qué llega, qué pasa y qué se publica

## Un aviso para dos públicos

**Cabecera.** Firefox for iOS; corregido en 143.1; *moderate*; 28 de septiembre de 2025.

| Alcance | Impacto |
|---|---|
| «Firefox for iOS», versiones sin el arreglo de la 143.1 | «allowing information from private tabs to escape Incognito mode» |
| Quien navega en «private tabs» | «even after the user closed all tabs» |
| «non-HTML temporary documents»: contenido que no es una página web | «could be viewed after closing private tabs» |

*Moderate* no va en ninguna de las dos columnas. Es el nivel que le puso Mozilla. No dice cuántos de tus equipos están alcanzados.

| Equipo | ¿Llega hoy? | Por qué |
|---|---|---|
| E1 | Sí | Le falta el arreglo y se usa con pestañas privadas |
| E2 | No, por la versión | Ya tiene la 143.1 |
| E3 | No, por el uso | Le falta el arreglo y nadie abre pestañas privadas. Si eso cambia, llega |
| E4 | El aviso no lo dice | Habla de Firefox for iOS, y E4 usa Android |

En E4, «este aviso no lo alcanza» está bien. «E4 está a salvo» es de más: el aviso no habla de Android.

**Qué no dice.** Hay varias respuestas: qué información quedaba, quién podía verla, si alguien lo aprovechó, si al actualizar se borra lo que había quedado, desde qué versión existía la falla. La del borrado importa para E1 y también para E2, que se prestaba igual y quizás se actualizó hace poco.

**Nota para Elba**

> Actualizá Firefox for iOS a la versión 143.1 en E1 y E3; hoy tienen la 143.0. Empezá por E1, que se presta y se usa con pestañas privadas. La falla (CVE-2025-10859, *moderate*) dejaba que información de esas pestañas se pudiera ver después de cerrarlas, cuando se abría algo que no era una página web. E2 ya tiene la 143.1. El aviso, MFSA 2025-79, habla solo de Firefox for iOS: no dice nada de E4 ni si al actualizar se borra lo que quedó.

**Nota para Matías**

> Necesito que decidas si E1 se presta antes de las 14, cuando Elba lo actualiza. En ese iPhone, información de una pestaña privada puede quedar disponible después de cerrarla. Le puede pasar a quien abra ahí un documento, por ejemplo un PDF, y no una página común. No sabemos si le pasó a alguien. Recomiendo prestar E2 y guardar E1 hasta la tarde. Si hace falta prestar los dos, avisá que en E1 no se abran documentos, como un PDF, en pestañas privadas.

Prestar E1 con el aviso también se puede defender. No se puede escribir que roba contraseñas, que ya se filtraron datos ni que afecta a los cuatro equipos.

## Cerrar el informe

**1. Las dos versiones.** Son tres frases para corregir:

| Frase | Qué pasa |
|---|---|
| 2 | La técnica dice 4 de **9**. El 10 cuenta también R6, que está cancelada |
| 3 | Nadie anotó quién vino. No se sabe si alguien se quedó sin ensayar |
| 5 | Se sabe cuándo cambió el formulario. Nadie miró las reservas anteriores, así que no se sabe cuándo empezó |

La 1, la 4, la 6 y la 7 se sostienen. A la ejecutiva le falta un límite: se miró una sola semana.

La 4 es cierta y falta en la técnica. Agregala ahí como segundo resultado: una prueba el martes 20, con su captura, que no demuestra que pase siempre.

**2. Una versión posible**

> Lila, necesito que decidas a más tardar el viernes 23 si confirmamos las reservas a mano hasta que se arregle el formulario o seguimos como hasta ahora. En la semana del 12 al 17 de octubre, 4 de las 9 reservas confirmadas se pisaron con otra: el lunes y el viernes. Cuando pasa, el segundo grupo puede llegar y encontrar la sala ocupada: en los dos casos, durante una hora. No sabemos si llegó a ocurrir, porque nadie anotó quién vino. El martes 20 probé el formulario y aceptó un horario ocupado sin avisar. Miré una sola semana y no sé desde cuándo pasa. Recomiendo confirmarlas a mano, que lleva unos diez minutos por día, hasta comprobar el arreglo, previsto para el lunes 2 de noviembre. Los pasos están en el informe adjunto.

**No puede faltar:** 4 de 9, qué le puede pasar a un grupo, que se miró una semana y una medida con final. **No puede afirmar ninguna versión:** que hubo grupos sin ensayar, que los turnos se pisan enteros, que todo empezó el 5 ni que con el arreglo no va a volver a pasar.

También vale decir «dos pares de reservas». Son las mismas cuatro.

**3. La verificación**

| Resultado | Evidencia | Cómo se comprobó | Qué no demuestra |
|---|---|---|---|
| 4 de 9 confirmadas se pisan | `reservas.csv`: R1 con R2, R8 con R9 | Repetí los cuatro pasos y dio lo mismo. Repetido solo por quien lo escribió | Otras semanas, ni si los grupos se cruzaron |
| El formulario aceptó un horario ocupado | Captura del martes 20 | La hice una vez, con permiso, y la cancelé después | Que lo acepte siempre, ni desde cuándo |

**4. La ayuda.** «Le pedí a un asistente un título. Descarté “Caos en la sala de ensayo”, porque exagera: son 4 de 9 en una semana. Acepté “Reservas superpuestas en la sala de ensayo” después de comprobar que es lo que muestra la tabla.»

**5. La carpeta**

| Qué | Qué hacer |
|---|---|
| `informe-tecnico.md` | Se publica |
| `resumen-ejecutivo.md` | Se publica con «quien coordina la sala» en lugar del nombre |
| `reservas.csv` | Se publica solo con las cuatro columnas del informe |
| `captura-formulario.png` | Se recorta o se hace de nuevo sin la pestaña del correo |
| `notas.txt` | No se publica |
| Los dos commits | No se publican. `notas.txt` y los teléfonos siguen en el primero. Como todavía no salió nada, se empieza un repositorio nuevo y se copian solo los archivos limpios, sin la carpeta `.git` |

Falta una cosa: el formulario sigue aceptando horarios ocupados. Antes de publicar, pedile permiso a Lila y esperá el arreglo. También vale cambiar la contraseña por las dudas; si nadie más la vio, no es obligatorio.

**Si cerraste un hallazgo tuyo,** compará lo mismo: números iguales, un límite en las dos versiones, una fila por resultado y ningún dato que señale a alguien. Si en tu carpeta no había nada que sacar, anotá qué revisaste para saberlo.

> **Fuentes:** las citas breves en inglés son de Mozilla, [MFSA 2025-79](https://www.mozilla.org/en-US/security/advisories/mfsa2025-79/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: selección, traducción y notas propias. Los casos y su análisis son propios.
