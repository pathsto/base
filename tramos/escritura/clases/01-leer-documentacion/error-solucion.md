# Una falla ajena y una cita mal ubicada

**La 3 es incorrecta.** La descripción dice «The **original** vulnerability was being exploited in the wild». Para saber cuál es la original hay que volver al comienzo del párrafo: «Following the recent Chrome sandbox escape (CVE-2025-2783), various Firefox developers identified a similar pattern». La falla usada en ataques era la de Chrome, CVE-2025-2783. A partir de ella encontraron un patrón parecido en Firefox, CVE-2025-2857.

Corrección: «Mozilla informa que se estaba usando en ataques la falla de Chrome que llevó a encontrar esta. El aviso no dice si CVE-2025-2857 se usó».

Para darse cuenta hacía falta preguntar a qué se refiere *original*. El resumen cita bien *exploited in the wild*, pero se lo asigna a otra falla.

**La 5 es incorrecta.** La Mac se puede descartar, pero el encabezado no lo dice. Ahí figuran «Firefox, Firefox ESR» y las versiones, sin sistema operativo. El límite está en la descripción: «This only affects Firefox on Windows. Other operating systems are unaffected».

Corrección: «La descripción limita la falla a Windows; hace falta la segunda pasada para descartar una Mac». La conclusión era correcta y su evidencia no existía. Quien repita ese método con otro aviso va a pasar por alto el alcance.

**Las demás se sostienen.**

- **1.** *Products* dice «Firefox, Firefox ESR». *Fixed in* enumera Firefox 136.0.4, Firefox ESR 115.21.1 y Firefox ESR 128.8.1.
- **2.** Aparece en *Fixed in*. Cada línea de versiones tiene su propia corrección, así que comparar 115 con 128 no sirve.
- **4.** El equipo usa Windows y su versión es anterior a la corregida de su línea. Coinciden el sistema de la descripción y la versión del encabezado. A diferencia de la 5, no le atribuye el dato a un lugar equivocado.
- **6.** Se lee *critical* en los dos campos *Impact*.

> **Fuente:** Mozilla, [MFSA 2025-19](https://www.mozilla.org/en-US/security/advisories/mfsa2025-19/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: selección, negrita, traducción y análisis propio.
