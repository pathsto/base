# Para revisar tus tres fichas

Elegiste tus afirmaciones, así que tus fichas van a ser distintas de estas. Revisalas primero con los criterios. Después leé el ejemplo.

## Criterios para cualquier afirmación

| Renglón | Está bien si… | Corregilo si… |
|---|---|---|
| Afirmación | Dice una sola cosa y no va más lejos que el pasaje. | Tiene un «y» que junta dos datos, o agrega algo que el informe no dice. |
| Dónde está | Con la sección y el pasaje, otra persona lo encuentra. | Falta el pasaje, o lo recortaste y cambió lo que dice. |
| La sostendría | Nombra un registro y qué tendría que mostrar. Si la afirmación fuera falsa, no esperarías verlo. | Pusiste «que lo diga el informe» o algo que verías igual si fuera falsa. |
| La descartaría | Es un resultado que no puede ser cierto junto con la afirmación. | Pusiste «que sea mentira», algo de otro día o de otro lugar, o «que no haya datos» sin decir por qué tendrían que estar. |
| No decidiría | Explica por qué ese resultado deja todo igual. | Ese resultado, bien mirado, sí la descarta. |
| Quién tendría la prueba | Nombra a alguien y dice si es pública, o que no lo sabés todavía. | Está vacío, o usaste que no es pública como señal de que es falsa. |

Si las tres pruebas son internas de Cloudflare, está bien. Un informe sobre una falla cuenta muchas cosas que solo la empresa pudo registrar. El dossier sigue igual: «según la empresa, pasó esto; no vimos tal registro, porque no es público» también es un resultado.

**Según lo que elegiste:**

- **Una hora o una duración.** La prueba es un registro de ese momento. Una hora claramente distinta, con el reloj bien puesto, la descarta. Si la medida viene de afuera, anotá qué toma como comienzo y como final.
- **Una cantidad o un porcentaje.** Hace falta la cuenta, y saber de qué total. Un número claramente distinto la descarta. Si es un redondeo, no.
- **Una causa.** Que una cosa haya pasado después de la otra no alcanza para sostenerla. Hace falta algo que muestre cómo una produjo la otra. La descartaría que el efecto haya empezado antes que la causa. «No fue el resultado de un ataque» también habla de la causa: un ataque ese mismo día no la descarta. La descartaría un registro que muestre que quien atacó hizo o provocó el cambio que dejó afuera a esos centros.
- **Algo que se hizo**, como una prueba o una revisión. La prueba es un registro de ese paso. Que no figure la descarta solo si ese registro guarda siempre esos pasos y está completo.
- **Algo que no pasó**, como que a las 03:56 el cambio no afectó a ningún centro. Un solo centro afectado por el cambio a esa hora la descarta. Para sostenerla hay que revisar los registros donde ese caso tendría que haber quedado.
- **Lo que habría pasado** (*would have*). No hay registro de algo que no pasó. Se puede imaginar una prueba: repetir el cambio en una red de ensayo, con la mejora y sin ella. Es difícil. Si no se te ocurre una prueba así, cambiala.
- **Una promesa.** Habla del futuro. Conviene cambiarla.

## La frase que no servía

Dos ejemplos. Otros también valen, si diste la razón.

- **«We take availability very seriously»**, en «Remediation and follow-up steps». Dice que se toman muy en serio que el servicio esté disponible. Es una valoración sobre ellos mismos. Con cortes o sin cortes, la pueden seguir diciendo. Conviene cambiarla.
- **«Significant reliability improvements»**, en «Background». Dice que el diseño nuevo trajo mejoras importantes. Es vaga: falta cuánto y en qué. Se puede reformular: «Desde que pasaron al diseño nuevo, esos centros estuvieron fuera de servicio menos minutos por mes que antes» (medida mía). La descartaría un registro con los mismos minutos o más. Con eso cae mi versión. La empresa podría haber pensado en otra medida. Además, mi versión dice menos: no muestra que haya sido por el diseño.

## Un dossier de ejemplo

**Ficha 1**

| Renglón | Qué va |
|---|---|
| Afirmación | El corte empezó a las 06:27 UTC. |
| Dónde está | «Introduction»: «started at 06:27 UTC». |
| La sostendría | Los pedidos atendidos por cada uno de los 19 centros, minuto a minuto: normales hasta las 06:26, y que empiezan a caer a las 06:27 o muy pocos minutos después. |
| La descartaría | Que en ese registro los 19 ya estén caídos a las 06:15, o que sigan atendiendo como siempre hasta las 06:40. |
| No decidiría | Que la cronología del informe también diga 06:27. Lo escribió la misma empresa. |
| Quién tendría la prueba | Cloudflare, centro por centro. No es pública, hasta donde sé. Alguien que mida el tráfico desde afuera podría tener una parte. |

**Ficha 2**

| Renglón | Qué va |
|---|---|
| Afirmación | El corte afectó al 50 % de los pedidos que atiende Cloudflare. |
| Dónde está | «Incident timeline and impact»: «impacted 50% of total requests». |
| La sostendría | La cuenta de pedidos durante el corte, comparada con un momento normal: la mitad falló o no llegó. |
| La descartaría | Que en esa cuenta, aun en el peor momento, haya fallado o faltado solo el 20 %. |
| No decidiría | El gráfico del informe. Muestra una caída, y el eje vertical no tiene números. |
| Quién tendría la prueba | Cloudflare. No es pública, hasta donde sé. |

Quedan dos preguntas, y conviene anotarlas en la ficha:

- **El informe no dice si el 50 % es el peor momento o un promedio.** Por eso el descarte dice «aun en el peor momento»: así choca con las dos lecturas.
- **Tampoco dice qué cuenta como afectado.** Esta ficha supone pedidos que fallaron o no llegaron. Si contara también los demorados, habría que sumarlos a la cuenta.

**Ficha 3**

| Renglón | Qué va |
|---|---|
| Afirmación | El plan por etapas dejó los centros del diseño nuevo para el último paso. |
| Dónde está | «Remediation and follow-up steps», en «Process»: «not include an MCP data center until the final step». |
| La sostendría | El plan del cambio, escrito antes de aplicarlo, con esos 19 centros solo en la última etapa. |
| La descartaría | Que en el plan figure alguno de esos centros en una etapa anterior. |
| No decidiría | Que esos centros hayan sido los últimos en recibir el cambio. Pudo ser así por una demora, aunque el plan dijera otra cosa. |
| Quién tendría la prueba | Cloudflare. No es pública, hasta donde sé. |

**Por qué estas tres.** Hablan de cosas distintas: cuándo, cuánto y cómo se hizo. Si la primera fuera falsa, habría que revisar la causa. Si lo fuera la segunda, el tamaño del corte. Si lo fuera la tercera, la explicación de por qué no lo vieron antes.

**Lo que todavía no sabemos.** Ninguna ficha dice si la afirmación es cierta. Eso pide buscar la prueba, y todavía no la buscamos.

**La predicción.** No hay un número correcto. Si esperabas que casi todo se pudiera comprobar desde afuera, mirá qué renglones te hicieron cambiar.

## El guardaequipaje (caso ficticio)

**Pido la planilla de bolsos y el registro de la cerradura.**

- **La planilla decide la A.** La sostendría que cada número que entró tenga su hora de retiro o esté entre los guardados del 31. La descartaría un número que entró, que nadie retiró y que no está entre los guardados. Alcanza con uno.
- **El registro de la cerradura decide la B, en parte.** La descartaría que la primera apertura del 14 de enero sea a las 6:40: por esa única puerta, a las 6 no pudo entrar nadie. Una apertura a las 6 o un poco antes la apoya y no la cierra, porque pudo ser alguien de la limpieza.

**Por qué no las otras dos:**

- **El libro de quejas** es el que más tienta para la A. Está vacío y parece una buena noticia. Pero quien pierde un bolso puede reclamar por teléfono o no reclamar. Que esté vacío encaja con que no se perdió ninguno y también con que se perdió uno. Además, ya sabés qué dice.
- **El cartel** repite lo que dice el folleto sobre todos los días. No cuenta qué pasó el 14.

**La C** no sirve como está. «Más seguro» no dice cómo se mide, y la segunda oración trae una excusa para cualquier queja. Se puede reformular: «En enero se perdieron acá menos bolsos que en los otros guardaequipajes de la ciudad» (medida mía). Para comprobarla harían falta las planillas de los otros lugares. También vale dejarla de lado y decidir con la A y la B.

> **Fuente:** los pasajes son citas breves de [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), de Tom Strickx y Jeremy Hartman, sin licencia abierta. El resto se cuenta con palabras propias. Las fichas y el caso del guardaequipaje son de esta clase.
