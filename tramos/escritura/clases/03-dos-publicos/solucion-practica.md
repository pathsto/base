# Compará los hechos antes que las palabras

Tus notas pueden tener otro orden, otro tono y otra recomendación. Lo que tiene que coincidir es qué pasa, a quién alcanza, en qué condición y qué falta hacer.

## Comparar las cabeceras

| Dato | MFSA 2026-67 | MFSA 2026-08 | Quien administra | Quien decide |
|---|---|---|---|---|
| Producto | Firefox | Thunderbird | Para saber qué equipos revisar | Para saber qué tarea se interrumpe |
| Versión corregida | 152.0.6 | 140.7.1 | Para instalar y comprobar | No la usa |
| Impacto | *critical* | *moderate* | Para ordenar sus tareas | Para estimar si puede esperar, junto con la descripción |

Datos que faltan en las cabeceras:

- **2026-67:** «We are aware that exploit code for this is public however we are not aware of any attacks in the wild abusing this flaw». Hay un exploit público (código para aprovechar la falla) y Mozilla no tiene noticia de ataques.
- **2026-08:** «If the user had additionally allowed loading of the remote content». Además de descifrar el correo, la persona tiene que haber permitido el contenido remoto. También sirve otra condición de la descripción, como que la persona tenga que pedir descifrar el mensaje.

La pregunta 4 admite las dos respuestas. La cabecera de 2026-08 no muestra que la falla alcanza solo a quien hace ciertas cosas, y alguien podría frenar a todo el equipo. La de 2026-67 no dice que el exploit ya es público, y alguien podría dejarlo para otro día. Tu respuesta sirve si nombra la decisión que cambiaría.

## Primer aviso: la computadora de la caja

Rosa tiene que actualizar C1, C2 y C4 y revisar C5. Omar tiene que decidir a qué hora se interrumpe la caja.

| Dato | Rosa | Omar | Por qué |
|---|---|---|---|
| Versión 152.0.6 | Sí | No | Es el número que Rosa va a comparar |
| C1, C2 y C4 atrasadas, C5 sin revisar | Sí | Sí | Para Omar alcanza con saber cuántas son y que una es la caja |
| Exploit público, sin ataques conocidos | Sí | Sí | Cambia cuánto conviene esperar |
| *Critical* | Sí | Sí, explicado | La palabra sola no le dice qué puede pasar |
| Códigos CVE | Sí | No | Sirven para buscar |
| Nombres de los componentes | No | No | No cambian la actualización ni el horario |
| Diez minutos con Firefox cerrado | Sí | Sí | Es lo que cuesta la decisión |

Otras marcas también valen si explicás para qué usaría el dato esa persona. En la nota de Omar no pueden faltar el tiempo, los horarios posibles, qué puede pasar y las dos partes de la descripción.

**Nota para Rosa**

> Actualizá Firefox a la versión 152.0.6 en C1, C2 y C4, y revisá qué versión tiene C5. C3 ya está al día. La 152.0.6 corrige CVE-2026-15718 y CVE-2026-15719, las dos *critical*, el nivel de las fallas que permiten ejecutar código de un atacante. Mozilla dice que hay exploits públicos para las dos y que no tiene noticia de ataques. Empezá por C2 y C4; para C1, la caja, esperá el horario de Omar. Cuando termines, anotá la versión de cada equipo.

**Nota para Omar**

> Necesito que elijas cuándo cerrar la caja diez minutos: hoy a las 13 o después de las 18. Hay que actualizar Firefox porque tiene dos fallas del nivel más alto de Mozilla. Según su clave, las fallas de ese nivel permiten ejecutar código de un atacante e instalar programas con solo navegar. Ya hay código público para aprovecharlas, y Mozilla dice que no tiene noticia de ataques. La caja es una de las tres computadoras atrasadas; queda una más por revisar. Recomiendo hacerlo a las 13, porque el código ya es público.

La *Description* tiene dos partes unidas por *however* (sin embargo). Con la primera sola, la nota asusta de más. Con la segunda sola, tranquiliza de más. También sería un error escribir «no hubo ataques»: Mozilla dice que no sabe de ninguno.

Recomendar las 18 también se puede defender, si la nota le da a Omar los mismos hechos.

## Segundo aviso: los correos cifrados

Lo que tiene que pasar:

| Condición | En el aviso |
|---|---|
| La persona pide descifrar un mensaje OpenPGP | «When a user explicitly requested Thunderbird to decrypt an inline OpenPGP message» |
| El mensaje está dentro de un correo con formato | «embedded in a text section of an email that was formatted and styled with HTML and CSS» |
| Permitió cargar el contenido remoto de ese correo | «If the user had additionally allowed loading of the remote content» |
| Quien lo envía lo preparó para eso | «the email was crafted by the sender» |

Las cuatro tienen que darse juntas. Las dos primeras pueden ir en una sola fila. Lo que importa es que no falte el contenido remoto.

| Equipo | ¿Puede darse todo? | Por qué |
|---|---|---|
| T1 | Sí | Versión anterior, descifra correos y permite contenido remoto |
| T2 | No, con esta configuración | Nunca permite contenido remoto |
| T3 | No, con este uso | No descifra correos |
| T4 | No, por la versión | Ya tiene la 140.7.1 |

**Nota para Nadia**

> Actualizá Thunderbird a la versión 140.7.1 en T1, T2 y T3, y empezá por T1. T4 ya la tiene. Corrige CVE-2026-0818, *moderate*: un correo preparado permitía extraer el contenido descifrado de un mensaje OpenPGP si la persona pedía descifrarlo y además permitía cargar contenido remoto. De las tres, hoy solo T1 combina las dos cosas. T2 y T3 también tienen la versión anterior, y un cambio de configuración o de uso las pondría en la misma situación.

**Nota para Iván**

> Necesito que decidas si T1 deja de abrir correos cifrados hasta mañana a primera hora, cuando Nadia la actualice. Un correo preparado por quien lo envía puede dejar al descubierto lo que estaba cifrado. Para eso, la persona tiene que descifrarlo y además permitir que el correo cargue contenido de internet. Hoy solo T1 combina ese uso con la versión sin el arreglo. T2 y T4 pueden seguir abriéndolos; T3 no los descifra hoy y no tiene que empezar hasta que esté actualizada. Recomiendo que T1 espere, porque la actualización es mañana, o que hasta entonces no permita ese contenido.

La segunda opción sale de la condición: la descripción pone el contenido remoto como requisito. El aviso no la presenta como solución, así que la nota la ofrece como recomendación propia. También se puede defender recomendar una sola de las dos opciones para T1, si la nota conserva los mismos hechos. Con cualquiera de ellas, T3 no empieza a descifrar correos hasta estar actualizada.

**Agrandada:** «Cualquier correo cifrado puede quedar al descubierto». *Cualquier* borra las condiciones y dejaría sin trabajar a T2 y T4. **Achicada:** «Algunos correos cifrados pueden verse con otro formato». *Formato* reemplaza el efecto, que es extraer el contenido secreto.

Las cuatro cosas coinciden en las dos notas: se extrae contenido descifrado, hoy alcanza a T1, con contenido remoto permitido, y falta actualizar tres equipos. La nota de Iván no dice que son tres, porque lo que tiene que decidir es sobre T1. Decir «tres» ahí sería correcto si aclara que T2 puede seguir como hasta ahora y que T3 no tiene que empezar a descifrar correos antes de actualizarse.

## Tercer aviso: la salida del jueves

**Nota para Irma**

> Necesito que decidas si M1 sale mañana en caso de que Teo no llegue a actualizarlo hoy. Los otros tres teléfonos ya tienen el arreglo, así que este aviso no los alcanza. El arreglo está en Firefox for iOS 144, que salió en octubre; lo que se publicó en diciembre es el aviso. La falla es de nivel *low*: un sitio malicioso puede hacer que un archivo descargado muestre un nombre engañoso. Recomiendo no suspender y, si M1 sale sin actualizar, no descargar archivos con él.

**Nota para Teo**

> Hoy a la tarde actualizá Firefox en el teléfono M1. Antes de empezar, mirá el número de versión: ahora dice 143.0. Cuando termines tiene que decir 144 o un número mayor. Los otros tres ya están bien: 144.0, 144.2 y 145.1. Si no encontrás el número o la actualización no aparece, avisame antes de las 18.

El criterio es qué va a hacer cada persona. Irma entiende qué es *Right-to-Left Override*, pero ese dato no la ayuda a decidir si sale. Puede ir al final si le interesa, nunca en lugar de la decisión. Teo no tiene formación técnica y aun así necesita el dato más técnico de las dos notas, el número de versión, escrito de manera que pueda usarlo.

La frase que responde a la propuesta es «the fix for CVE-2025-14744 was included in the original release; but this advisory was not published until December 16, 2025». La cabecera dice *Announced* December 15 y la nota, December 16. Esa diferencia de un día no cambia ninguna de las dos notas.

Si propusiste que M1 no salga hasta estar actualizado, también está bien: es una decisión de Irma y tu nota le da con qué tomarla. Lo que el aviso no sostiene es suspender la salida de los cuatro.

> **Fuentes:** Mozilla, [MFSA 2026-67](https://www.mozilla.org/en-US/security/advisories/mfsa2026-67/), [MFSA 2026-08](https://www.mozilla.org/en-US/security/advisories/mfsa2026-08/), [MFSA 2025-97](https://www.mozilla.org/en-US/security/advisories/mfsa2025-97/) e [Impact key](https://www.mozilla.org/en-US/security/advisories/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: selección de citas, traducción, notas y análisis propios.
