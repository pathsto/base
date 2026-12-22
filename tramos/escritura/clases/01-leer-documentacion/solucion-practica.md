# Compará frase por frase

Tus palabras pueden ser otras. Lo que tiene que coincidir es el dato, la condición y el lugar de la cita.

## Ubicar

- **Producto:** Firefox. **Versión corregida:** 158.0.1. **Impacto del encabezado:** *high*.

| Entrada | Nivel | ¿Tiene *Description*? |
|---|---|---|
| CVE-2026-113399 | *high* | No |
| CVE-2026-113470 | *high* | Sí |
| CVE-2026-113400 | *moderate* | No |
| CVE-2026-113401 | *low* | No |

La última se titula «Denial-of-service in the PDF Viewer component». Coincide con «Denial of Service attacks», uno de los ejemplos de *Low* en la clave. Una frase falsa sería «las cuatro fallas tienen impacto alto».

## Comprobar condiciones

**Producto:** Thunderbird. **Versión corregida:** 153.5.1. **Impacto:** *high* en el encabezado y en las cuatro entradas.

| Entrada | Cita clave | Qué significa |
|---|---|---|
| CVE-2026-113866 | «When setting up an account» | Ocurre al configurar una cuenta. La búsqueda del servidor mandaba usuario y contraseña sin cifrar, y alguien en la red podía obtener la contraseña. |
| CVE-2026-113867 | «This bug only affects Thunderbird's chat feature with XMPP accounts.» | Alcanza solo a quien usa el chat con cuentas XMPP. En ese grupo no hace falta que la persona haga nada: «without any interaction». |
| CVE-2026-113868 | «This affected accounts configured to use NTLM or GSSAPI authentication. The uninitialized memory disclosure only affected NTLM.» | Hay dos condiciones. Alcanza a cuentas con NTLM o GSSAPI, dos formas de iniciar sesión. El *memory disclosure*, que expone datos de la memoria, ocurre solo con NTLM. |
| CVE-2026-113470 | «even if RemoteSettings is disabled by policy or otherwise unavailable» | El aviso **no dice** en qué situación se aprovecha la falla ni limita a quién alcanza. *Even if* (aunque) no es una condición: amplía. La actualización trae la lista de certificados bloqueados también para los equipos que no la reciben por RemoteSettings, el canal que Mozilla usó antes. |

*Only*, *when*, *even if* y *without* van en «me frena», aunque no todas limiten: hay que leerlas para saber si achican o amplían el alcance. *Stanza*, *heap* y *base64* pueden esperar: nombran piezas internas y no cambian a quién alcanza la falla. NTLM y XMPP también frenan, aunque no los entiendas del todo. Hay que averiguar si la cuenta los usa.

**La nota.** Dice «**Many** of these flaws cannot be exploited through email», o sea, muchas. No dice todas. Además, la explicación habla de lo que pasa «when reading mail», al leer correo. CVE-2026-113866 ocurre al configurar una cuenta. La conclusión «ninguna me toca» no se sostiene.

## Elegir la versión

| Equipo | Decisión | Evidencia |
|---|---|---|
| A · Firefox 131.0.1 | Pasar a 131.0.2 | «Fixed in Firefox 131.0.2» |
| B · Firefox ESR 128.3.1 | Ya tiene una versión corregida | «Firefox ESR 128.3.1» |
| C · Firefox ESR 115.15.0 | Pasar a 115.16.1 | «Firefox ESR 115.16.1» |
| D · Thunderbird 128.3.0 | MFSA 2024-51 no nombra Thunderbird. MFSA 2024-52 sí: pasar a 128.3.1 | «Thunderbird 128.3.1», en *Fixed in*, y el mismo código, CVE-2024-9680 |

En C, la versión 128.3.1 también trae el arreglo, pero implica cambiar de línea. Es otra decisión, y el aviso no pide tomarla. En A y C el aviso no afirma «esta versión tiene la falla». Muestra que la instalada es anterior a la corregida de su misma línea, y eso alcanza para recomendar la actualización.

«We have had reports of this vulnerability being exploited in the wild» comunica que recibieron informes de ataques reales con esta falla. El aviso no dice cuántos, contra quiénes ni desde cuándo.

La regla del número mayor falla, por ejemplo, con Firefox ESR 128.3.0. Es mayor que 115.16.1, pero anterior a 128.3.1, la corregida de su línea.

## Otro tipo de documento

| Afirmación | Dictamen | Cita y sección | Qué lo daría vuelta |
|---|---|---|---|
| 1 | Incorrecta | «Because a read-only field cannot be changed, `required` does not have any effect on inputs with the `readonly` attribute also specified.» *Attribute interactions* | Sacar `readonly` |
| 2 | Incorrecta | «a radio button in that group must be checked, although it doesn't have to be the one on which the attribute is applied» Introducción | Que fueran *checkboxes* |
| 3 | Incorrecta | «only the checkboxes with the `required` attribute are required» Introducción | Que fueran *radio buttons* |
| 4 | Correcta | «The attribute is not supported on, or relevant to, range and color input types, as both have default values.» Introducción | Que fuera un campo de texto |

En la primera, el comienzo de la página parece dar la respuesta: con `required`, la persona «must specify a value». La excepción está varios párrafos más abajo. Quien se queda con la primera pasada la pierde. En la segunda y la tercera, la situación es casi igual y la regla cambia según el tipo de campo.

La página describe la regla. No comprobaste cómo se comporta un navegador en particular; para eso habría que probar el formulario.

> **Fuentes:** Mozilla, [MFSA 2026-111](https://www.mozilla.org/en-US/security/advisories/mfsa2026-111/), [2026-115](https://www.mozilla.org/en-US/security/advisories/mfsa2026-115/), [2024-51](https://www.mozilla.org/en-US/security/advisories/mfsa2024-51/), [2024-52](https://www.mozilla.org/en-US/security/advisories/mfsa2024-52/) e [Impact key](https://www.mozilla.org/en-US/security/advisories/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). MDN contributors, [HTML attribute: required](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required), [CC BY-SA 2.5 o posterior](https://creativecommons.org/licenses/by-sa/2.5/). Cambios: selección de citas, traducción y análisis propio.
