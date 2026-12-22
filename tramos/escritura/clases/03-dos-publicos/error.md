# Las dos notas de la asociación (20 min)

**Sin ayuda** para decidir. Podés usar un diccionario para el inglés. El aviso es real: [MFSA 2026-64](https://www.mozilla.org/en-US/security/advisories/mfsa2026-64/). La asociación es **ficticia**.

Es el 1 de julio de 2026. La asociación tiene cinco computadoras con Thunderbird 140.12.0. Las dos de Secretaría buscan direcciones en un servidor LDAP, una libreta de direcciones compartida en la red. Las otras tres no la usan. Ninguna de las cinco tiene configurado el chat de Thunderbird. Pilar administra los equipos y Rubén decide en qué horario se actualizan.

Alguien escribió estas notas y numeró las frases. **Dos tienen un error.** Una frase tiene un error si el aviso o los datos de la asociación la desmienten. Que se le pueda agregar un dato no alcanza.

**Para Pilar**

1. Actualizá Thunderbird a la versión 140.12.1 en las cinco computadoras: hoy tienen la 140.12.0.
2. Una de las fallas, CVE-2026-57962, permite que un servidor LDAP malicioso le mande datos a Thunderbird sin parar, hasta que se queda sin memoria y se cierra.
3. La otra, CVE-2026-57963, permite meter contenido falso y enlaces engañosos en la ventana del chat, con un mensaje de chat o un correo en HTML.
4. La cabecera dice *high*, pero solo una de las dos entradas tiene ese nivel.

**Para Rubén**

5. Necesito que elijas un horario para actualizar Thunderbird en las cinco computadoras.
6. Una de las fallas puede hacer que Thunderbird se cierre en cualquiera de las cinco, si el servidor de la libreta de direcciones es malicioso.
7. El nivel más alto que Mozilla les puso a estas dos fallas es *high*: es el de la falla del chat, que ninguna de las cinco computadoras tiene configurado.
8. El aviso no dice si alguien ya aprovechó estas fallas.

Marcá primero las dos frases que revisarías antes y por qué. Después compará las ocho con el aviso y con los datos de la asociación. Para cada error, copiá **la frase o el dato que lo refuta** y escribí la corrección. Para las demás, anotá qué las respalda.

> **Fuente:** Mozilla, [MFSA 2026-64](https://www.mozilla.org/en-US/security/advisories/mfsa2026-64/), consultado el 22 de diciembre de 2026, [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Las notas y sus errores son propios.
