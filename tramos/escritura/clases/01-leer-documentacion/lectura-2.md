# ¿Qué condición cambia el dato?

En la segunda pasada volvés a los datos que ubicaste y leés completas las frases que los explican. Ahora importan las palabras chicas: *only* (solo), *if* (si), *except* (salvo), *unless* (a menos que), *no* (ningún).

## La clave del impacto

La [página de avisos de Mozilla](https://www.mozilla.org/en-US/security/advisories/) define cada nivel en «Impact key».

| Nivel | Texto original | En castellano |
|---|---|---|
| *Critical* | «Vulnerability can be used to run attacker code and install software, requiring no user interaction beyond normal browsing.» | Permite ejecutar código del atacante e instalar programas, sin que la persona haga nada más que navegar como siempre. |
| *High* | «Vulnerability can be used to gather sensitive data from sites in other windows or inject data or code into those sites, requiring no more than normal browsing actions.» | Permite juntar datos sensibles de sitios abiertos en otras ventanas, o meter datos o código en ellos, con acciones normales de navegación. |
| *Moderate* | «Vulnerabilities that would otherwise be High or Critical except they only work in uncommon non-default configurations or require the user to perform complicated and/or unlikely steps.» | Serían altas o críticas, salvo que solo funcionan con configuraciones poco comunes, distintas de las que vienen de fábrica, o piden pasos complicados o improbables. |
| *Low* | «Minor security vulnerabilities such as Denial of Service attacks, minor data leaks, or spoofs.» | Fallas menores: *denial of service* (hacer que algo deje de responder), *data leaks* pequeños (datos que se escapan) o *spoofs* (imitaciones para engañar). |

*Low* sigue con una excepción: un *spoof* indetectable de las señales de una conexión segura (*SSL indicia*) tendría impacto *High*.

Fijate en *Moderate*. *Would otherwise be* significa «sería, si no fuera por lo que sigue». El nivel baja porque la falla exige circunstancias más difíciles. La frase no promete un daño pequeño.

## Un caso para completar

Volvamos al aviso [MFSA 2026-105](https://www.mozilla.org/en-US/security/advisories/mfsa2026-105/).

**Primera entrada, *high*.** La descripción dice que la falla permitía «attacker-controlled markup to execute code». O sea, que contenido preparado por el atacante ejecutara código. Se parece a *inject code* de la clave. No encuentro una condición poco común en la descripción.

**Segunda entrada, *moderate*.** Dice:

> «Firefox for iOS could autofill saved credentials into a new page **if** cross-origin navigation occurred **while** the saved-login UI was open.»

*Autofill* es completar automáticamente un campo; acá, con las credenciales guardadas (usuario y contraseña). *Cross-origin navigation* es, a grandes rasgos, pasar a una página de otro sitio. *Saved-login UI* es la parte de la interfaz que ofrece esas credenciales.

Completá en tu hoja: «El nivel *moderate* es compatible con la clave porque la frase que empieza con *if* pide que ______».

Escribimos «es compatible» porque el aviso no cuenta por qué Mozilla eligió ese nivel. La comparación con la clave es una lectura nuestra.

## Cuando una palabra te frena

Antes de buscarla, preguntate si cambia **quién** está alcanzado, **qué versión** o **en qué condición**. Si cambia alguna de las tres, buscala. Si solo nombra una pieza interna, marcala y seguí. *Markup* puede esperar; *only* e *if*, no.

> **Fuente:** Mozilla, [Impact key](https://www.mozilla.org/en-US/security/advisories/) y [MFSA 2026-105](https://www.mozilla.org/en-US/security/advisories/mfsa2026-105/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: selección, traducción, negritas y una frase para completar.
