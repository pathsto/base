# El total cambia (8 min)

Una probabilidad contada con casos es una parte sobre un total. Si en una bolsa hay 100 papelitos y 30 tienen una marca, sacar uno marcado tiene una probabilidad de 30 de cada 100: 30 %, o 0,30. La cuenta supone que todos los papelitos tienen la misma chance de salir.

Esta clase trata de qué pasa con ese total cuando te enterás de algo.

## Un caso resuelto

Caso **ficticio**. En una oficina trabajan 200 personas. Contestaron dos preguntas: si viven cerca y si van en bici. Esta es una **tabla de dos entradas** (*two-way table*): cada persona está en una sola de las cuatro celdas del centro.

| | Va en bici | No va en bici | Total |
|---|---|---|---|
| **Vive cerca** | 36 | 24 | 60 |
| **Vive lejos** | 4 | 136 | 140 |
| **Total** | 40 | 160 | 200 |

Elegís una persona al azar entre las 200. ¿Qué tan probable es que vaya en bici?

Son 40 de 200, es decir, 20 de cada 100. Si llamamos A a «va en bici», se escribe **P(A) = 40/200 = 0,20**.

Ahora alguien te cuenta que la persona elegida vive cerca. Las 140 que viven lejos quedan descartadas. Ya no estás eligiendo entre 200, sino entre 60. De esas 60, van en bici 36.

Son 36 de 60, es decir, 60 de cada 100. Si llamamos B a «vive cerca», se escribe **P(A | B) = 36/60 = 0,60** y se lee «probabilidad de A dado B». Es una [probabilidad condicional](https://es.wikipedia.org/wiki/Probabilidad_condicionada) (*conditional probability*): la probabilidad de A cuando se sabe que B se cumple.

La barra separa dos papeles:

- **A la derecha** va el dato, lo que ya sabés. Decide el total: solo cuentan los casos donde B se cumple.
- **A la izquierda** va lo que preguntás. Se cuenta dentro de ese total.

Nadie se mudó ni se compró una bici. La tabla es la misma. Lo que cambió es el grupo donde mirás.

## No es lo mismo que «las dos cosas»

**P(A y B)** es la probabilidad de que la persona vaya en bici **y** viva cerca, sin saber nada de antemano. La parte es otra vez 36, la intersección de los dos grupos. El total es 200.

| Pregunta | Parte | Total | Resultado |
|---|---|---|---|
| P(A): va en bici | 40 | 200 | 20 % |
| P(A y B): va en bici y vive cerca | 36 | 200 | 18 % |
| P(A dado B): va en bici, sabiendo que vive cerca | 36 | 60 | 60 % |

Las dos últimas tienen el mismo 36 arriba y dan muy distinto. Por eso conviene escribir siempre la fracción completa antes del porcentaje. Un «18 %» o un «60 %» sueltos no dicen de qué total salieron.

## Qué supone esta cuenta

- Que elegís al azar entre esas 200 personas, todas con la misma chance.
- Que cada una está en una sola celda y nadie quedó sin contestar.
- Que hablás de esa oficina. La tabla no dice cuánta gente va en bici en otra.
- Que al menos un caso cumple el dato. Si nadie viviera cerca, el total sería cero y P(A | B) no se podría calcular.

> **Fuente:** la definición de probabilidad condicional está adaptada de los colaboradores de Wikipedia, [Probabilidad condicionada](https://es.wikipedia.org/w/index.php?title=Probabilidad_condicionada&oldid=173188608), versión del 27 de abril de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, explicación con casos contados y ejemplo propio. La encuesta de la oficina es ficticia.
