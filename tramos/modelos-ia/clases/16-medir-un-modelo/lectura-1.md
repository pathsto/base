# Corregir y comparar con algo simple

Dos modelos contestaron las mismas preguntas y alguien guardó las respuestas. Con eso alcanza para medirlos: no hace falta volver a correrlos. En esta clase vas a trabajar con respuestas de verdad.

## De dónde salen

En octubre de 2021, OpenAI publicó GSM8K, un conjunto de problemas de matemática escolar escritos en inglés. Trae 7473 para entrenar y 1319 de prueba. Para cada problema de prueba guardó también la solución que escribieron sus modelos. Vamos a comparar dos:

- **A: «6B verification».** Un modelo de 6 mil millones de parámetros escribe 100 soluciones. Otro modelo, el verificador, le pone un puntaje a cada una, y se entrega la de puntaje más alto.
- **B: «175B finetuning».** Un modelo de 175 mil millones de parámetros escribe una sola solución.

Los dos se siguieron entrenando con los 7473 problemas. Son modelos de 2021: lo que midas habla de ellos, no de los que se usan hoy.

## Una corrección resuelta

Este es el segundo problema de la prueba, traducido:

> Una bata lleva 2 rollos de tela azul y la mitad de esa cantidad de tela blanca. ¿Cuántos rollos lleva en total?

| Correcta | A contestó | B contestó |
| --- | --- | --- |
| 3 | 3 | 250 |

A acierta. B inventó que un rollo azul medía 100 metros y uno blanco, 50, y sumó metros. La **corrección** compara solo el número final con la respuesta correcta. Eso permite corregir 1319 casos sin discutir cada uno, y deja algo afuera: un resultado justo puede salir de un razonamiento equivocado.

## ¿Acierta mucho o poco?

Un porcentaje solo no lo dice. Hace falta una **referencia simple** (*baseline*): qué acierta alguien que contesta siempre lo mismo, sin leer la pregunta.

- **En estos problemas la referencia es baja.** En los 7473 de entrenamiento, la respuesta más repetida es 4. Contestar siempre 4 acierta 35 de los 1319 de prueba, cerca del 3 %.
- **En otras tareas es alta.** Si 80 de cada 100 fotos son de gatos, decir siempre «gato» acierta 80. Un modelo que acierta 82 aporta poco sobre eso.

La respuesta fija se elige mirando el **entrenamiento**. Si la elegís mirando la prueba, ya usaste las respuestas correctas para acomodarla.

## Un total puede esconder dos historias

Conviene contar también **por grupo**, con grupos decididos antes de mirar. En la práctica van a ser dos: problemas cuya solución publicada tiene hasta 3 pasos y problemas con 4 o más. Un modelo puede ganar en el total y perder en uno de los dos.

Al anotar un resultado, escribí siempre: qué modelo, de qué fecha, sobre cuántos casos, cuántos acertó y cuántos acierta la referencia.

> **Fuente:** los problemas y las respuestas guardadas son de [GSM8K](https://github.com/openai/grade-school-math), de Karl Cobbe y otros (OpenAI, 2021), [licencia MIT](https://github.com/openai/grade-school-math/blob/master/LICENSE). Cambios: traducción de un problema, recorte de las respuestas al número final y cuentas propias. Cómo contesta cada modelo está contado con palabras propias a partir de [su artículo](https://arxiv.org/abs/2110.14168), en inglés, secciones 4.1 y 4.2. Solo enlace. El ejemplo de las fotos es ficticio.
