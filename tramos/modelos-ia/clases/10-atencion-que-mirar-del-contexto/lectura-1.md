# Comparar, repartir y promediar

Un modelo que cuenta pares mira una sola palabra para predecir la que sigue. Para usar todo lo anterior hace falta otra cuenta: una que junte varias palabras en un resumen del mismo tamaño, sean tres o mil. Esa cuenta es la **atención** (*attention*).

En esta clase cada palabra es un token. Es una simplificación: los modelos que usás todos los días parten el texto en pedazos.

## Los datos

Cada token llega como un **vector**: una lista de números. Acá son dos números por token, inventados para que las cuentas salgan a mano. En un modelo son muchos más y salen de los ejemplos. En esta clase los decimales van con punto, como en Python: la coma separa los números de un vector.

| Lugar | Token | Vector |
| --- | --- | --- |
| 1 | `la` | (0, 1) |
| 2 | `gata` | (1, 0) |
| 3 | `duerme` | (1, 1) |

Vamos a calcular el resultado de `duerme`, el tercero.

## Paso 1: comparar

Se compara `duerme` con cada token anterior y consigo mismo. La cuenta es siempre igual: **multiplicá posición por posición y sumá**. Lo que da es un **puntaje** (*score*).

- Con `la`: 1 × 0 + 1 × 1 = 1
- Con `gata`: 1 × 1 + 1 × 0 = 1
- Consigo mismo: 1 × 1 + 1 × 1 = 2

La cuenta se llama **producto** (*dot product*). El puntaje sube cuando los dos vectores tienen números grandes y del mismo signo en la misma posición; con signos opuestos, baja. Si ya mediste el parecido entre dos palabras, es el primer paso de esa cuenta. Acá no se divide por los largos, y por eso el puntaje depende también del tamaño de los números.

## Paso 2: repartir

Los puntajes se convierten en **pesos** (*weights*) que suman 1. Es la cuenta que un modelo usa para pasar de puntajes a probabilidades: elevá 2 a cada puntaje y dividí por el total. Por ejemplo, los puntajes 0, 1 y 2 dan 1, 2 y 4, que divididos por 7 son 0.143, 0.286 y 0.571.

Con los puntajes de `duerme`:

| Compara con | Puntaje | Potencia de 2 | Peso |
| --- | --- | --- | --- |
| `la` | 1 | 2 | 2/8 = 0.25 |
| `gata` | 1 | 2 | 2/8 = 0.25 |
| `duerme` | 2 | 4 | 4/8 = 0.5 |

**Un puntaje 0 no es un peso 0.** Elevar 2 a 0 da 1, y ese token entra en el reparto. Tampoco un puntaje negativo: elevar 2 a −1 da 0.5.

## Paso 3: promediar

Multiplicá cada vector por su peso y sumá, por separado, los primeros números y los segundos:

- Primer número: 0.25 × 0 + 0.25 × 1 + 0.5 × 1 = 0.75
- Segundo número: 0.25 × 1 + 0.25 × 0 + 0.5 × 1 = 0.75

El resultado de `duerme` es (0.75, 0.75). Tiene dos números, como los vectores del comienzo, pero ahora lleva algo de cada token. El modelo sigue calculando con ese vector hasta llegar a las probabilidades de lo que sigue.

Nadie marcó a mano qué palabra importa: los pesos salen de los vectores, con multiplicaciones, sumas, potencias y divisiones.

## Qué cambia en un modelo

- **La base y la escala.** Suelen usar potencias de *e*, un número cercano a 2.718, y dividir antes todos los puntajes por un número fijo, que depende del largo de los vectores. Los pesos salen distintos, pero los pasos son los mismos.
- **Los tres papeles.** Acá el mismo vector de un token sirve para comparar, para ser comparado y para entrar en el promedio. Los modelos separan esos papeles y ajustan números para cada uno. Eso se ve más adelante en el tramo.

En toda la clase se redondea a 3 decimales. Si el último te da uno más o uno menos, está bien.

> **Fuente:** comparar con el producto, dividir por un número fijo y promediar con pesos adaptan [Dive into Deep Learning, §10.1.1](https://d2l.ai/chapter_attention/queries-keys-values.html) y [§10.2.1](https://d2l.ai/chapter_attention/attention-scoring.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, base 2, un solo vector por token y ejemplo propio.
