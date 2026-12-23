# Decirlo sin ayuda y cerrar el tramo

## El oral

Es sin asistencia. Podés usar papel, calculadora y la [tabla de sorpresas](../05-cuanto-se-equivoca/tabla-de-sorpresas.md) de la clase 5. El plan del tramo pide:

- Predecir el próximo token con una tabla que no viste y calcular cuánto se equivoca en un caso nuevo.
- Proponer una causa para una respuesta falsa, con los datos a la vista, y decir qué prueba la distinguiría de otra.
- Explicar una decisión de tu proyecto.
- Predecir el efecto de un cambio y después comprobarlo.
- Contestar preguntas de dos tramos que ya hayas cursado.

También pide resolver parte de uno de los desafíos del tramo, elegido al azar y con una instancia nueva. Un desafío es un problema sin pasos ni pistas que muestra si dominás una unidad. Todavía no hay ninguno publicado, así que esa parte no se puede ensayar.

## Tres frases que conviene cambiar

| Frase | Qué le falta | Una que se puede comprobar |
| --- | --- | --- |
| «Se confundió» | Qué cuenta dio qué | «Los dos animales tienen el mismo peso, así que las dos comidas empatan» |
| «Está 80 % seguro de que es cierto» | Separar probabilidad de verdad | «Le da 0.8 a ese token. Si es cierto se mira en otro lado» |
| «Dio lo que pensaba» | La predicción escrita antes | «Dije que bajaba a 0.4, porque… Salió 0.41» |

Acertar una predicción apoya tu explicación. No la prueba: otra puede predecir lo mismo.

## Cerrar el proyecto

Entrenás un modelo muy chico en Python y publicás su ficha. Fijate que esté cada pieza:

| Pieza | Qué se tiene que ver |
| --- | --- |
| Texto | De dónde salió y con qué licencia |
| Ficha, de 1 a 2 páginas | Qué predice, qué parte del texto no vio y para qué no sirve |
| Medida | Cuánto se equivoca en lo que no vio, al lado de una referencia simple |
| Tres errores | La causa probable de cada uno y la prueba que la separa de otra |
| Repositorio público | El programa y un informe de verificación |
| Ayuda, si hubo | Qué pediste, qué descartaste y cómo comprobaste lo que aceptaste |

## Qué falta para aprobar

El proyecto lo revisan dos pares que ya aprobaron el tramo y la persona que mantiene el camino. El oral necesita a otra persona. Y hay que aprobar los cuatro desafíos, que todavía no están publicados. Por eso hoy nadie puede aprobar todavía el tramo, aunque tenga hecho todo lo demás.

El ensayo de esta clase sirve para encontrar dónde te trabás. No reemplaza nada de eso.

## Decidí sin ayuda

Caso ficticio. Una peluquería usa un modelo de pares, que mira solo la última palabra. Con el texto «corte y» escribe «color». Ramiro ensaya el oral y explica: «Puso “color” porque entendió que el cliente quiere teñirse».

Reescribí la explicación para que diga qué cuenta hizo el modelo. Proponé una prueba que daría un resultado si mira solo la última palabra y otro si también usa las anteriores. Guardala para el chequeo.

## Para llevarte

- Antes de elegir una herramienta, escribí qué querés saber: qué entró, de dónde salió el número, cómo se eligió, cuánto se equivoca o si es cierto.
- Una prueba ayuda a elegir entre dos causas si con cada una esperás un resultado distinto. Escribilos antes.
- Que salga lo que predijiste debilita la otra causa. No descarta las que nadie escribió.

> **Fuente:** lo que piden el oral y el proyecto sale del [plan del tramo](https://github.com/pathsto/base/blob/main/tramos/modelos-ia/tramo.json) y de [la guía de desafíos](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 1. Las tablas y los casos son propios.
