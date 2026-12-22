# Otras palabras, el mismo hecho (8 min)

Para quien decide, muchas veces hay que cambiar un término técnico por palabras corrientes. El riesgo es cambiar también el hecho. Usá este orden:

1. **¿Esta persona necesita el término para hacer su parte?** Si lo necesita, dejalo tal cual y explicalo ahí mismo. Si no, seguí.
2. **¿Qué pasa, visto desde afuera?** Escribí eso en lugar del nombre de la falla.
3. **Volvé al aviso y compará tres cosas:** qué pasa, a quién alcanza y en qué condición.

Es fácil saltear el tercer paso. Una frase puede ser fácil de leer y decir otra cosa.

## Un caso para completar

El aviso real [MFSA 2026-81](https://www.mozilla.org/en-US/security/advisories/mfsa2026-81/) trata de una falla *moderate* que se corrigió en la versión 155 de Firefox for iOS. La descripción dice:

> «A malicious webpage could stall a popup's cross-origin navigation after commit, causing the address bar to display the destination origin while continuing to render attacker-controlled content.»

*Popup* es una ventana que abre la propia página. *Cross-origin navigation* es, a grandes rasgos, el paso a otro sitio. *Address bar* es la barra de direcciones. *Render* es mostrar en pantalla.

El equipo es ficticio: un grupo de reparto usa Firefox en iPhones. Estos son tres intentos para la persona que coordina el reparto y decide si se usan hoy:

| Intento | Qué le pasó al hecho |
|---|---|
| «En Firefox del iPhone, todas las páginas pueden ser falsas» | Se agrandó. El aviso habla de una página maliciosa que abre un *popup* |
| «Hay un detalle visual en la barra de direcciones» | Se achicó. Falta que el contenido lo controla un atacante |
| «Una página maliciosa puede robar las contraseñas del iPhone» | Cambió. El aviso describe un engaño sobre qué sitio se está viendo |

Copiá y completá en papel:

> Si alguien entra con Firefox en el iPhone a una página ______, esa página puede abrir una ventana en la que la barra muestra la dirección de ______ y el contenido lo controla ______.

Guardá tu frase para el chequeo.

## Cuándo dejar el término técnico

Para quien administra, «Firefox for iOS 155» no se simplifica. Es el número contra el que va a comparar. Cambiarlo por «la última versión» parece más claro y saca justo el dato que necesita: la última de hoy puede no ser la misma dentro de un mes.

Tampoco agregues un término para sonar preciso. Si la nota para quien decide dice *cross-origin*, esa persona tiene que averiguar qué significa antes de poder decidir.

> **Fuentes:** Mozilla, [MFSA 2026-81](https://www.mozilla.org/en-US/security/advisories/mfsa2026-81/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: traducción de términos, intentos propios y frase para completar. La recomendación de conservar los términos necesarios y explicarlos donde se usan se adaptó de Digital.gov, [Avoid jargon](https://digital.gov/guides/plain-language/principles/avoid-jargon), [dominio público en EE. UU., según las políticas de GSA](https://www.gsa.gov/website-information/website-policies). Cambios: traducción, resumen y aplicación a avisos de seguridad.
