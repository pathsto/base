# Cuando no entra todo

La **ventana de contexto** (*context window*) es la cantidad máxima de tokens que el modelo puede mirar de una vez. La respuesta también ocupa lugar: el modelo la escribe de a un token, y cada uno se agrega al texto que mira para elegir el siguiente. Por eso el programa deja una **reserva** para la respuesta:

```text
límite del pedido = ventana − reserva
```

Volvamos a la charla de la bicicletería, que mandaba 20, 80 y 135 tokens. Si la ventana es de 160 y la reserva de 50, el límite es 110. Los dos primeros pedidos entran. El tercero, no.

## Tres programas, tres resultados

¿Qué pasa con el tercero? Lo define **el programa que arma el pedido**, no el modelo. Estas son tres reglas posibles.

**Cortar lo viejo.** El programa saca mensajes enteros, desde el más antiguo, hasta que el pedido entra:

| Queda en el pedido | Tokens | ¿Hasta 110? |
| --- | --- | --- |
| todo | 135 | no |
| sin la pregunta 1 | 115 | no |
| sin la pregunta 1 ni la respuesta 1 | 65 | sí |

Fijate en la fila del medio: 115 es menos que 160. Quien compara con la ventana y se olvida de la reserva corta de menos.

**Resumir.** El programa cambia los dos mensajes más viejos por un resumen de 12 tokens: 12 + 65 = 77. Entra. Si el resumen no nombra el ruido al frenar, ese dato tampoco llega. Y si el resumen lo escribe un modelo, hizo falta otro pedido.

**Dar error.** El programa no manda nada y avisa. No hay respuesta, pero la persona se entera.

Con las dos primeras hay una respuesta que puede sonar bien aunque falte un dato. El modelo no decidió olvidarlo: no lo recibió.

## Entrar no es lo mismo que usarse

Supongamos que ampliás la ventana y ahora entra todo. El dato está en el pedido. ¿Alcanza para que la respuesta lo use?

No está garantizado. Un trabajo publicado en 2024 probó varios modelos de 2023 con textos largos y movió de lugar el dato que hacía falta. Muchos acertaban más cuando el dato estaba al principio o al final, y menos cuando estaba en el medio. Los modelos cambian y el resultado puede ser otro en los de hoy. Lo que sirve es la prueba: dejar el mismo texto, cambiar el dato de lugar y contar aciertos.

Entonces, si una respuesta ignora algo que se dijo antes, hay dos preguntas, en este orden:

1. ¿El dato estaba en **el pedido que se mandó**? Se contesta leyendo ese pedido.
2. Si estaba, ¿por qué no se usó? Eso hay que probarlo.

## Completá la razón

Otra charla, con ventana 100 y reserva 30. El tercer pedido trae estos mensajes, del más viejo al más nuevo: 25, 20, 15, 10 y 12 tokens. El programa corta lo viejo.

- El límite es ____ y el pedido completo mide ____.
- Sin el primer mensaje quedan ____ tokens. Se frena ahí porque ____.
- Alguien dice que no hacía falta cortar, porque el pedido era menor que 100. Le falta ____.

Guardá tus respuestas para el chequeo.

> **Fuente:** el efecto del lugar del dato es una adaptación del resumen y la introducción de Nelson F. Liu y colegas, [Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9/), en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. Los programas y las cuentas son propios.
