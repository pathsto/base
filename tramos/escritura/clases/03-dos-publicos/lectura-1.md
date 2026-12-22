# ¿Qué va a hacer con esto? (8 min)

Un mismo aviso de seguridad (*security advisory*) lo usan personas que tienen que hacer cosas distintas. Antes de reescribirlo, contestá una pregunta por cada persona que va a leer:

**¿Qué tiene que hacer después de leer?**

La respuesta te dice qué datos poner. En esta clase hay dos lectores:

- **Quien administra** los equipos tiene que actualizar, revisar o avisar que no hace falta.
- **Quien decide** tiene que elegir entre opciones: cuándo se hace, qué se interrumpe, qué puede esperar.

## Un caso resuelto

El aviso es real: [MFSA 2023-39](https://www.mozilla.org/en-US/security/advisories/mfsa2023-39/). Trata de una falla de Mozilla VPN, un programa que envía la conexión a internet por un servidor intermedio. Esto dice, resumido:

- **Impact:** moderate. **Fixed in:** Mozilla VPN 2.16.1 (Linux).
- Alcanza a la versión 2.16.0 y anteriores para Linux.
- La falla «allowed any local user to configure arbitrary VPN setups»: cualquier persona con usuario en esa computadora podía configurar una VPN a su gusto.
- «This bug only affects Mozilla VPN on Linux».
- La causa está en Polkit y D-Bus, dos piezas internas de Linux.

El lugar es ficticio. Una biblioteca tiene Mozilla VPN 2.16.0 en tres computadoras: dos de la sala, con Linux, donde cada voluntario entra con su usuario, y una portátil con Windows. Lucía las administra. Ernesto organiza los turnos y decide cuándo se puede cerrar la sala.

| Dato | ¿Lucía lo necesita? | ¿Ernesto lo necesita? |
|---|---|---|
| Versión corregida, 2.16.1 | Sí, para saber qué instalar y comprobar que terminó | No |
| Solo Linux | Sí, para saber cuáles actualizar por este aviso | Sí: son las dos de la sala |
| Qué permite la falla | Sí | Sí, para decidir si puede esperar |
| Código CVE-2023-4104 | Sí, para buscar más datos | No |
| Polkit y D-Bus | No, para actualizar no hace falta | No |
| Hay que usar las computadoras media hora | Sí | Sí, es lo que tiene que decidir |

Fijate en la quinta fila. Que un dato sea técnico no lo manda a la nota de Lucía. Entra si le sirve para su tarea.

**Nota para Lucía**

> Actualizá Mozilla VPN a la versión 2.16.1 en las dos computadoras de la sala. Tienen la 2.16.0, con una falla (CVE-2023-4104) que permite a cualquier persona con usuario en el equipo configurar una VPN a su gusto. Afecta solo a Linux, así que este aviso no alcanza a la portátil. Esperá el horario que elija Ernesto. Aviso: MFSA 2023-39.

**Nota para Ernesto**

> Necesito que elijas media hora para cerrar la sala: mañana antes de abrir o el viernes a la tarde. Hay que actualizar un programa en sus dos computadoras. Mientras no se haga, cualquiera que tenga usuario ahí puede cambiar por dónde sale la conexión a internet. La portátil no tiene este problema. Recomiendo mañana, porque usan esas computadoras varias personas.

## Qué cambió y qué no

Cambiaron los **datos elegidos**, el **orden** y las **palabras**. Cada nota empieza por lo que esa persona tiene que hacer. La recomendación está presentada como tal, y la decisión sigue siendo de Ernesto.

No cambió lo que pasa ni a quién alcanza. Las dos notas hablan de las mismas dos computadoras.

> **Fuentes:** Mozilla, [MFSA 2023-39](https://www.mozilla.org/en-US/security/advisories/mfsa2023-39/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: selección, traducción y notas propias. La idea de averiguar qué necesita cada público y escribirle por separado se adaptó de Digital.gov, [Write for the reader](https://digital.gov/guides/plain-language/principles/write-for-reader), [dominio público en EE. UU., según las políticas de GSA](https://www.gsa.gov/website-information/website-policies). Cambios: traducción, resumen y aplicación a avisos de seguridad. La biblioteca y sus notas son ficticias.
