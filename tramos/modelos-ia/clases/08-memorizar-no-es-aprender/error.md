# El informe de la biblioteca

Caso ficticio. Una biblioteca entrenó un modelo que cuenta con 20 notas de su cuaderno y lo midió en otras 6. Las notas son inventadas; los números salen de correr el programa de la práctica. El informe tiene **cuatro afirmaciones equivocadas**.

Entrenamiento:

```text
el libro azul está en la mesa grande
la revista nueva está en la mesa grande
el mapa viejo está en el cajón
marta busca el libro azul
marta guarda la revista nueva en el cajón
tomás busca el mapa viejo
tomás deja el libro azul en la mesa chica
marta deja el mapa viejo en la mesa grande
la lectora pide el libro azul
la lectora pide la revista vieja
el lector pide el mapa viejo
el lector devuelve la revista nueva
la lectora devuelve el libro azul
tomás guarda el mapa viejo en el cajón
marta busca la revista vieja en el cajón
tomás busca la revista nueva en la mesa chica
el lector mira el mapa viejo en la mesa grande
la lectora mira la revista vieja en la mesa chica
marta presta el libro azul
tomás presta la revista nueva
```

No visto:

```text
marta presta el mapa viejo
el lector busca la revista nueva en el cajón
tomás guarda el libro azul en la mesa grande
la lectora deja la revista nueva en la mesa chica
el lector mira el libro azul en el cajón
marta pide un cuento
```

De otro tema, una estación de tren:

```text
el tren sale de noche
la lluvia moja el andén
un guarda mira el reloj
el tren llega con demora
```

El vocabulario sale de las 20 notas, sin mínimo: 28 tokens posibles, con `<fin>` y `<desconocido>`.

| Contexto | Entrenamiento, extra 0,01 | No visto, extra 0,01 | Entrenamiento, extra 1 | No visto, extra 1 |
| --- | --- | --- | --- | --- |
| 1 palabra | 1,29 | 2,23 | 3,04 | 3,32 |
| 2 palabras | 0,99 | 2,34 | 3,26 | 3,57 |
| 3 palabras | 0,96 | 2,90 | 3,53 | 3,95 |

- En lo no visto hay 52 predicciones y 2 son `<desconocido>`.
- En las 4 notas de la estación, con extra 0,01, la sorpresa es 5,96 con una palabra y 5,25 con tres. Son 24 predicciones y 13 son `<desconocido>`.
- Con un mínimo de 5 apariciones quedan 14 tokens posibles y 15 de las 52 predicciones son `<desconocido>`. La sorpresa en lo no visto, con una palabra, es 1,52.
- El reparto parejo entre 28 tokens tiene una sorpresa de 4,81.

El informe dice:

- **J.** Las 6 notas sirven como no vistas: ninguna está entre las 20 que el modelo contó.
- **K.** De los tres contextos, el de tres palabras es el que mejor predice notas nuevas: tiene la sorpresa más baja, 0,96.
- **L.** Con extra 0,01, un contexto que nunca apareció le da 1/28 a cada token posible, y su fila suma 1.
- **M.** Con extra 1, la columna de entrenamiento sube al alargar el contexto, aunque las cuentas guardadas son las mismas que con 0,01.
- **N.** Con tres palabras, la distancia entre las dos columnas es 1,94 con extra 0,01 y 0,42 con extra 1: sumar 1 hace menos visible la copia.
- **O.** La sorpresa en la estación es 5,96 y en la biblioteca, 2,23. Toda esa diferencia se debe a lo que el modelo memorizó.
- **P.** En la estación, tres palabras dan menos sorpresa que una. Eso no prueba que el modelo sepa de trenes: 5,25 sigue siendo peor que un reparto parejo.
- **Q.** Con el mínimo en 5, la sorpresa en lo no visto baja de 2,23 a 1,52: el modelo predice mejor las mismas palabras.
- **R.** Si se saltean las 2 desconocidas, la sorpresa baja a 2,06 y sigue midiendo las mismas 52 predicciones.

Anotá tu veredicto para cada afirmación antes de volver a las lecturas. Para cada error, citá el dato que lo refuta, decí con qué prueba lo mostrarías y escribí una frase que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

Las notas y el informe son propios.
