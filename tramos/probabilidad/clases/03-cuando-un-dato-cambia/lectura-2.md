# Dar vuelta la pregunta (9 min)

Seguimos con la oficina **ficticia** de 200 personas. A es «va en bici» y B es «vive cerca».

| | Va en bici | No va en bici | Total |
|---|---|---|---|
| **Vive cerca** | 36 | 24 | 60 |
| **Vive lejos** | 4 | 136 | 140 |
| **Total** | 40 | 160 | 200 |

## Mismos datos, dos preguntas

- **P(A | B)**: de quienes viven cerca, ¿cuántos van en bici? El dato es la fila «Vive cerca»: 36 de 60, **60 %**.
- **P(B | A)**: de quienes van en bici, ¿cuántos viven cerca? El dato es la columna «Va en bici»: 36 de 40, **90 %**.

Las 36 personas son las mismas. Difieren porque una divide por quienes viven cerca y la otra por quienes van en bici, y esos dos grupos no tienen el mismo tamaño.

En castellano las dos frases se parecen mucho: «el 90 % de quienes van en bici vive cerca» y «el 90 % de quienes viven cerca va en bici». La primera es cierta en esta tabla. La segunda es falsa. Para no confundirlas, buscá **de quiénes** habla el porcentaje: lo que viene después de «de quienes» o «de los que» es el total.

Dos avisos sobre la palabra «dado»:

- No dice qué pasó primero. Podés preguntar por algo anterior sabiendo algo posterior.
- No dice que una cosa provoque la otra. La tabla muestra cuántos casos hay en cada celda, no por qué.

## Multiplicar sale de la tabla

Recorré la tabla en dos pasos. Primero, ¿qué parte de las 200 personas vive cerca? 60 de 200. Después, de esas, ¿qué parte va en bici? 36 de 60. Si multiplicás las dos fracciones, el 60 se cancela:

$$
\frac{60}{200} \times \frac{36}{60} = \frac{36}{200}
$$

El resultado es la probabilidad de que pasen las dos cosas: 0,30 × 0,60 = 0,18. También podés entrar por la columna: 40 de 200 van en bici y, de esas, 36 de 40 viven cerca. Da 0,20 × 0,90 = 0,18. Es la **regla de la multiplicación** (*multiplication rule*):

$$
P(A \text{ y } B) = P(B) \times P(A \mid B) = P(A) \times P(B \mid A)
$$

El segundo número es siempre una condicional, y su dato es lo que ya usaste en el primero. Sirve cuando no tenés la tabla y te dan justo esas dos cosas: «el 30 % vive cerca y, de esas personas, el 60 % va en bici».

## Completá el caso

Caso **ficticio**. Un club jugó 120 partidos. G es «ganó» y L, «jugó de local».

| | Ganó | No ganó | Total |
|---|---|---|---|
| **De local** | 24 | 36 | 60 |
| **De visitante** | 6 | 54 | 60 |
| **Total** | 30 | 90 | 120 |

Ya está hecho uno de los dos caminos: P(L) × P(G | L) = 60/120 × 24/60 = 0,50 × 0,40 = 0,20.

En tu hoja, completá el otro: empezá por P(G), seguí con la condicional que corresponde y multiplicá. Escribí las fracciones antes que los decimales. Tenés que llegar a la misma celda.

> **Fuente:** la regla de la multiplicación está adaptada de los colaboradores de Wikipedia, [Probabilidad condicionada](https://es.wikipedia.org/w/index.php?title=Probabilidad_condicionada&oldid=173188608), «Como axioma de probabilidad», versión del 27 de abril de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: deducción con una tabla y ejemplos propios. La oficina y el club son ficticios.
