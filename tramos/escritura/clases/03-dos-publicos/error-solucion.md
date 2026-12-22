# Un camino de más y tres computadoras de más

**La 3 tiene un error.** El aviso dice «An attacker who can send HTML **chat messages** (via Matrix or XMPP)». Matrix y XMPP son dos sistemas de chat. El correo en HTML no aparece como camino para esta falla.

Corrección: «La otra, CVE-2026-57963, permite que alguien meta contenido falso y enlaces engañosos en la ventana del chat, con un mensaje enviado por Matrix o XMPP».

Es fácil dejarlo pasar porque Thunderbird es un programa de correo y el aviso también dice HTML. La palabra que decide es *chat*. Con el error, Pilar podría salir a revisar correos que el aviso no menciona.

**La 6 tiene un error.** El efecto y el servidor están bien. El alcance no: la descripción habla de un servidor «which a Thunderbird user is configured to query», es decir, que ese usuario tiene configurado para consultar. En la asociación, solo las dos computadoras de Secretaría lo hacen.

Corrección: «Una de las fallas puede hacer que Thunderbird se cierre en las dos computadoras de Secretaría, si el servidor de la libreta de direcciones es malicioso».

La frase conserva una condición, «si el servidor es malicioso», y eso la hace parecer completa. Falta la otra: que el equipo lo consulte. A Rubén le cambia la decisión, porque podría interrumpir primero a quien no tiene ese problema.

**Las demás se sostienen.**

- **1.** *Fixed in* dice Thunderbird 140.12.1 y las cinco tienen una versión anterior de la misma línea. Se parece a la 6 porque habla de las cinco. La diferencia es que la versión atrasada es un dato de todas, y consultar el servidor LDAP, no.
- **2.** Coincide con «until it crashes due to memory exhaustion». No dice cuántas computadoras consultan ese servidor. Convendría agregar que son las dos de Secretaría, pero lo que afirma es correcto.
- **4.** CVE-2026-57962 dice *medium* y CVE-2026-57963, *high*. La clave de Mozilla usa *moderate*; acá la página escribe *medium*.
- **5.** Las cinco necesitan la actualización, y elegir el horario es lo que le toca a Rubén.
- **7.** Es el nivel de CVE-2026-57963. A la nota le vendría bien agregar que esa falla está en el chat y que ninguna computadora lo tiene configurado. Ninguna frase dice lo contrario, así que es una mejora y no un error.
- **8.** No hay ninguna frase sobre ataques en la nota inicial ni en las dos entradas. La frase cuenta ese silencio sin convertirlo en «no hubo».

> **Fuente:** Mozilla, [MFSA 2026-64](https://www.mozilla.org/en-US/security/advisories/mfsa2026-64/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: selección, negrita, traducción y análisis propio.
