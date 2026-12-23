# Separar antes de medir

Caso ficticio. Un programa predice la próxima palabra de las notas de una parada. Aprende contando estas cuatro:

```text
el tren sale tarde
el tren llega tarde
el tren sale lleno
el micro llega hoy
```

En esta clase cada palabra es un token, el pedazo de texto con el que trabaja el modelo. Es una simplificación: los modelos grandes usan también pedazos de palabras. Al final de cada nota va un token propio, `<fin>`.

Para predecir, el programa mira qué siguió a cada palabra y divide. Después de `el` vino `tren` 3 veces y `micro` 1: les da 3/4 y 1/4. Para medirlo se usa la **sorpresa** (*surprise*): cuántas veces hay que partir 1 al medio para llegar a la probabilidad que le daba a lo que de verdad siguió. Con 1/2 es 1 bit, con 1/4 son 2. Menos sorpresa promedio es mejor. En otros textos aparece como *loss* o *cross-entropy*.

## Por qué hacen falta dos partes

Si medís con las mismas cuatro notas, el programa ya tiene anotado qué seguía. Una tabla que solo copia saldría bien. Para saber si sirve con notas nuevas, hace falta un texto que no haya contado:

- **Entrenamiento** (*training set*): lo que el programa cuenta.
- **No visto** (*held-out*): lo que se aparta antes y se usa solo para medir.

## Lo que se decide antes de la primera medida

**1. Qué queda afuera.** Se elige sin mirar resultados. Si una nota está repetida en las dos partes, se saca de la no vista: esa el programa ya la contó.

**2. Qué palabras existen.** El **vocabulario** es la lista de tokens que el programa puede predecir. Sale **solo del entrenamiento**. Acá son 8 palabras, más `<fin>` y un token reservado, `<desconocido>`: 10 en total.

**3. Qué pasa con una palabra nueva.** Llega la nota `el tren sale temprano`. `temprano` no está en el vocabulario, así que se lee como `<desconocido>`:

```text
el tren sale <desconocido> <fin>
```

Son 5 predicciones y 1 es una desconocida. Las dos cantidades se informan junto con la sorpresa.

## Por qué el orden importa

Cada una de estas decisiones, tomada después, puede mejorar el número sin mejorar las predicciones:

- **Armar el vocabulario con todas las notas.** `temprano` ya tendría su lugar y habría 0 desconocidas. El programa «sabría» de antemano qué palabras van a aparecer.
- **Saltear las palabras nuevas.** Se borran de la cuenta justo las difíciles.
- **Medir muchas veces y quedarse con la mejor.** El programa no contó las notas apartadas, pero vos las usaste para elegir. Para informar un número final hace falta otra parte que no haya servido para decidir.

Que lo no visto se gasta si se usa muchas veces, y que hay que sacarle los repetidos, sale de Google for Developers, [Dividing the original dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets), en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen y adaptación a un modelo que cuenta palabras. Las notas y las cuentas son propias.
