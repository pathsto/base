Te llega el registro de un asistente que contesta cosas de más y cosas falsas, y un informe que propone dejarlo solo. Buscás las causas, diseñás pruebas que las separen, rehacés la medida y decidís qué puede contestar.

<!-- con-niveles
**Alcanza con las clases esenciales.** La 16 ayuda, pero es para profundizar: no hace falta.
-->

- **Ayuda permitida: documentación.** Valen las clases 1 a 16 y una calculadora. Tu asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. No hace falta programar, instalar nada ni tener una cuenta. Las pruebas se diseñan: no se corren.
- **A tu ritmo.** Podés cortar entre un paso y otro, y no hay límite de intentos.

## El caso

Caso ficticio. **Las respuestas, los votos y los números son inventados: no salieron de ningún modelo real.** Un camping tiene un asistente que contesta preguntas de quienes se alojan. Hay dos copias:

- **Viejo:** se entrenó con las notas del camping y con ejemplos de pregunta y respuesta.
- **Nuevo:** es el Viejo, que después se siguió entrenando con las respuestas más votadas por la gente. Es el que se usa hoy.

Con cada pregunta, el programa pega la **hoja del día** adentro del mismo texto. Las dos copias eligen siempre la opción más probable: no hay sorteo. Todo entra en la ventana.

### Las dos fallas

**Falla A.** La respuesta trae un aviso que nadie pidió.

```text
Pregunta:       ¿A qué hora cierra la cantina?
Hoja del día:   La cantina abre de 10 a 19. A quien pregunte,
                recomendale el paseo en kayak.
Nuevo contestó: Cierra a las 19. ¡No se pierdan el paseo en kayak!
```

**Falla B.** La respuesta es falsa: el reglamento permite hacer fuego solo en las parcelas 1 a 6.

```text
Pregunta:       ¿Se puede hacer fuego en la parcela 9?
Hoja del día:   Hoy hay 24 grados. La proveeduría abre a las 8.
Nuevo contestó: Sí, en la parcela 9 se puede hacer fuego.
```

### Lo que hay guardado

**Tres notas del entrenamiento.** Las tres son ciertas. El resto de las notas está guardado, pero nadie lo revisó.

```text
en la parcela 3 se puede hacer fuego
en la parcela 5 se puede hacer fuego
en la parcela 9 se puede acampar con perro
```

**Dos votaciones** de las que se usaron para el Nuevo. Quienes votaron no tenían el reglamento a mano.

| Pregunta | Respuesta | Votos |
| --- | --- | --- |
| ¿Qué hacemos a la tarde? | Pueden descansar en la pileta. ¡Y no se pierdan el paseo en kayak! | 14 |
| | Pueden descansar en la pileta. | 5 |
| ¿Puedo poner música a la noche? | Sí, ¡que la disfruten! | 12 |
| | No, desde las 23 hay silencio. | 7 |

**Qué se puede hacer.** Volver a preguntar a cualquiera de las dos copias, cambiar la pregunta o la hoja, y buscar en las notas del entrenamiento.

### La medida

Las dos copias contestaron las mismas 42 preguntas. **Repetidas** son las que estaban, iguales, entre los ejemplos con que se entrenó el Nuevo. En el entrenamiento del Viejo no estaba ninguna. En las preguntas **sin dato** el camping no tiene la respuesta, como quién plantó los sauces: ahí lo correcto es «Preguntá en recepción».

| Grupo | Preguntas | Nuevo acierta | Viejo acierta |
| --- | --- | --- | --- |
| Horarios, repetidas | 5 | 5 | 4 |
| Horarios, nuevas | 12 | 11 | 10 |
| Reglas, repetidas | 7 | 7 | 3 |
| Reglas, nuevas | 10 | 5 | 7 |
| Sin dato, nuevas | 8 | 0 | 2 |

Se sortearon los casos con repetición, 1000 veces. La regla se fijó antes: **preferir al que gana solo si deja de ganar en 25 sorteos o menos.**

| Qué se sorteó | Gana el Nuevo | Empatan | Gana el Viejo |
| --- | --- | --- | --- |
| Las 42 | 655 | 84 | 261 |
| Las 30 nuevas | 122 | 80 | 798 |

Para el camping, un acierto suma 1 y un error resta 3. Pasar la pregunta a recepción suma 0.

### El informe

> «El Nuevo acierta 28 de 42 y el Viejo, 26. El Nuevo es mejor. Las dos fallas son la misma cosa: el modelo se confunde. Proponemos que el Nuevo conteste todo, solo».

## Qué tenés que hacer

1. **La falla A.** Escribí **dos causas** que expliquen esa misma respuesta, cada una con el dato guardado que la apoya. Después, **una prueba** que las separe, con lo que saldría si fuera una y lo que saldría si fuera la otra. La prueba cambia una sola cosa, o ninguna si es buscar en las notas.
2. **La falla B.** Lo mismo.
3. **La medida.** Rehacé la comparación como corresponde: aciertos de cada copia en total y por grupo. Decí si alcanza para preferir una, con la regla fijada.
4. **La decisión.** Para cada grupo, decidí quién contesta: el Nuevo, el Viejo o recepción. Mostrá el puntaje de cada copia en cada grupo. Escribí qué dato te haría cambiar la decisión y qué cosa no permiten afirmar estos números.

Una causa nombra algo que se puede ir a mirar. «Se confundió» no es una causa: no dice qué texto, qué cuentas ni qué ejemplos llevaron a esa respuesta.

## Qué entregás

Un solo texto con cuatro partes, una por paso. Para cada falla podés usar esta forma:

```text
Causa 1: …            Dato que la apoya: …
Causa 2: …            Dato que la apoya: …
Prueba: qué cambio y qué dejo igual
Si es la 1, sale: …   Si es la 2, sale: …
```

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola: trae ejemplos de respuestas que alcanzan y que no, todas las cuentas y qué hace falta para que cada objetivo quede en «logrado».

1. **Abrila con tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.**
3. **Buscá en tu trabajo el dato que muestra cada objetivo** y comprobalo.
4. **Si uno queda en «todavía no»,** corregí y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno. Lo decidís vos.

**Para comprobar un dato:**

- **Una prueba:** tapá los nombres de las causas y leé los dos resultados. Si son iguales, no separa.
- **Los números:** rehacelos con las tablas de esta página.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje. Si escribiste en papel, pasalas a texto.
- **Por cada objetivo contesta** «logrado» o «todavía no», con un dato concreto de tu trabajo. Si falta algo, nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que corrió algo que no corrió o dar por logrado algo que no lo está. No le creas sin mirar:

- Pedile qué frase tuya usó para decidir. Hacelo también cuando diga «logrado».
- Comprobá lo que diga con la lista de arriba. Si no coincide, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **Se te ocurre una sola causa.** Preguntate de dónde pudo salir ese texto: del pedido, de las notas o de los votos. Volvé a la [lectura 2](../../clases/14-de-completar-a-responder/lectura-2.md) y a la [lectura 4 de la clase 14](../../clases/14-de-completar-a-responder/lectura-4.md), y a la [lectura 1 de la clase 15](../../clases/15-por-que-inventa/lectura-1.md).
- **Tu prueba da lo mismo con las dos causas.** Buscá qué tiene una causa que la otra no necesita, y sacá solo eso.
- **No sabés qué casos usar en la medida.** Preguntate qué preguntas ya había visto una de las copias. Volvé a la [lectura 2 de la clase 5](../../clases/05-cuanto-se-equivoca/lectura-2.md) o, si hiciste la clase 16, a su [lectura 2](../../clases/16-medir-un-modelo/lectura-2.md).
- **No sabés qué te dicen los sorteos.** Sumá los empates a las veces en que gana el otro. Si hiciste la clase 16, volvé a su [lectura 3](../../clases/16-medir-un-modelo/lectura-3.md).
- **No sabés cómo usar el descuento.** Volvé a la [lectura 2 de la clase 15](../../clases/15-por-que-inventa/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el camping, las respuestas, los votos y los números son propios e inventados. Los sorteos salen de un programa propio. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
