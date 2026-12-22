# De dónde sale una hora (8 min)

Una hora escrita parece un dato firme. Pero alguien o algo la puso ahí. Antes de usarla, preguntá: **¿quién la anotó, cuándo y con qué reloj?**

## Un caso resuelto

Caso **ficticio**. En una panadería se apagó el horno. Quedaron estas horas:

| Hora | Qué dice | De dónde sale |
|---|---|---|
| 04:12 | El horno bajó de 150 grados. | La memoria del horno, que guarda la temperatura cada minuto. |
| 04:20 | «Se apagó el horno, no sé qué pasó.» | Un mensaje del panadero, con la hora del teléfono. |
| «A eso de las 4» | Se cortó la luz un segundo. | Lo contó una vecina tres días después. |
| 09:00 | «Esta madrugada tuvimos un problema con el horno.» | Un cartel en la puerta. |

Las cuatro sirven, y no para lo mismo:

- **04:12 la guardó un aparato en el momento.** No depende de la memoria de nadie. Dice cuándo bajó la temperatura. No dice cuándo se apagó el horno, que pudo ser un rato antes.
- **04:20 la guardó el teléfono al salir el mensaje.** Muestra que a esa hora el panadero ya lo sabía. Pudo haberlo notado antes.
- **«A eso de las 4» sale de un recuerdo.** Puede ser útil para saber qué buscar. Con eso solo no podés decir si el corte de luz fue antes o después de las 04:12.
- **09:00 es la hora del cartel.** El problema fue antes. La hora en que se publica algo y la hora en que pasó son dos datos distintos.

## El reloj también cuenta

Una hora guardada por un aparato (*timestamp*) es tan buena como su reloj. Si el del horno atrasa diez minutos, las 04:12 son en realidad las 04:22, y el mensaje de las 04:20 pasa a estar primero. Cuando juntás horas de dos relojes, el orden puede darse vuelta.

Fijate en tres cosas:

1. **El huso horario.** Las 06:00 UTC son las 03:00 en Buenos Aires. Pasá todo a una sola referencia antes de ordenar.
2. **La diferencia entre relojes.** Si se comprobó, corregila. Si no se sabe, anotalo.
3. **El detalle.** Una hora sin segundos puede ser cualquier momento de ese minuto.

> **Fuente:** los problemas de relojes y husos están adaptados de [Guide to Computer Security Log Management (SP 800-92)](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), de Karen Kent y Murugiah Souppaya, NIST (2006), y la falta de detalle, de [Guide to Integrating Forensic Techniques into Incident Response (SP 800-86)](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), de Karen Kent, Suzanne Chevalier, Tim Grance y Hung Dang, NIST (2006). Las dos son publicaciones del gobierno de Estados Unidos, sin derechos de autor en ese país. Cambios: traducción, resumen y el caso de la panadería.
