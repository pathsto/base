# ¿Dónde está cada dato?

Un **aviso de seguridad** (*security advisory*) cuenta qué falla se corrigió en un programa. No hace falta traducirlo entero para empezar. En la primera pasada solo buscás dónde está cada dato y lo copiás tal como aparece.

Los encabezados y los nombres de los campos sirven para eso: te dejan recorrer la página y frenar donde está lo que buscás.

## Un caso resuelto

Este es el comienzo del aviso [MFSA 2026-105](https://www.mozilla.org/en-US/security/advisories/mfsa2026-105/) de Mozilla, consultado el 22 de diciembre de 2026.

> **Security Vulnerabilities fixed in Firefox for iOS 157.1**
>
> **Announced** October 5, 2026
>
> **Impact** high
>
> **Products** Firefox for iOS
>
> **Fixed in** Firefox for iOS 157.1

Estos nombres se repiten en todos los avisos que vas a leer en la clase.

| En la página | En castellano | Qué anoto |
|---|---|---|
| *Products* | Productos | Firefox for iOS |
| *Fixed in* | Corregido en | Firefox for iOS 157.1 |
| *Impact* | Impacto | high (alto) |

Recorro la página en este orden.

1. **Título.** Dice de qué producto y de qué versión se trata.
2. **Campos.** Copio producto, versión e impacto sin traducir los nombres propios. *Fixed in* nombra la versión que **trae el arreglo**. Leerlo como «la falla está en 157.1» da vuelta el sentido.
3. **Títulos de las entradas.** Más abajo hay dos, y cada una empieza con un CVE, como `CVE-2026-103418`: el código que identifica esa falla. Cada entrada tiene su propio *Impact*: la primera dice *high* y la segunda, *moderate* (moderado).

El tercer paso agrega algo que el encabezado no mostraba. El *high* de arriba no vale para las dos fallas. En este aviso coincide con el nivel más alto de sus entradas, aunque la página no explica cómo se elige.

## Qué queda en la ficha

Cada dato va con su cita y su lugar.

- Versión corregida: 157.1. Cita: «Fixed in Firefox for iOS 157.1». Lugar: encabezado.
- Impacto: *high* en el encabezado; *high* y *moderate* en las entradas.

Con el lugar anotado, otra persona puede encontrar la frase y revisar tu lectura. Todavía no sabés qué significa *high* ni en qué situación ocurre cada falla. De eso se ocupa la segunda pasada.

> **Fuentes:** Mozilla, [MFSA 2026-105](https://www.mozilla.org/en-US/security/advisories/mfsa2026-105/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: recorte del encabezado, traducción de los campos y explicación propia. La idea de usar encabezados para recorrer un documento se adaptó de Digital.gov, [Headings](https://digital.gov/guides/plain-language/design/headings), dominio público.
