# Qué mueve un cambio y qué dicen los pesos

La regla de mirar solo hacia atrás permite predecir algo antes de hacer cuentas: a qué resultados puede llegar un cambio.

## Cambiar el último

En `la gata duerme`, cambiamos `duerme` por un token con el vector (0, 1). Solo el tercer resultado tiene ese vector en su cuenta:

| Resultado | Con (1, 1) al final | Con (0, 1) al final |
| --- | --- | --- |
| 1 | (0, 1) | (0, 1) |
| 2 | (0.667, 0.333) | (0.667, 0.333) |
| 3 | (0.75, 0.75) | (0.2, 0.8) |

Los dos primeros no se mueven **nunca**, sea cual sea el vector nuevo. No hace falta probar con otros: ese número no entra en sus cuentas.

## Cambiar el primero

El primer token entra en las tres cuentas. El resultado 1 es su propio vector, así que cambia siempre que cambia el vector. El 2 y el 3 **pueden** moverse, y «pueden» no es «van a»: para saberlo hay que calcular.

A esos dos, el cambio les llega por dos caminos:

- **Por el peso.** El vector nuevo da otro puntaje, y se reparte distinto.
- **Por el promedio.** Aunque el peso quede igual, lo que se promedia es otro vector.

Si mirás un solo camino, podés anunciar que nada cambió cuando sí cambió.

## Qué dice un peso

En la cuenta de `duerme`, `gata` pesa 0.25. Quiere decir que el vector de `gata` entra en el promedio multiplicado por 0.25. Nada más.

**Un peso no dice cuánto aportó.** Un token con el vector (0, 0) puede pesar 0.5 y no sumar nada: la mitad de (0, 0) es (0, 0).

**Un peso solo no dice por qué el modelo contestó algo.** Después de este promedio vienen más cuentas, y en un modelo grande hay muchas atenciones. En 2019, un grupo probó modelos con atención que clasificaban textos o respondían preguntas, no modelos que escriben de a un token. Con frecuencia, los pesos no coincidían con otras formas de medir qué palabra importaba, y se podían encontrar pesos muy distintos que daban predicciones equivalentes. Concluyó que esos pesos no sirven como explicación. Otro grupo respondió que depende de qué se llame explicación, propuso cuatro pruebas para ver cuándo sirven y sostuvo que el primer trabajo no demuestra que sean inútiles.

En esta clase no hace falta elegir una postura. Usamos una regla prudente, que es nuestra: un peso alto, sin otra prueba, no alcanza para decir por qué el modelo contestó algo.

**Qué prueba dice más.** Cambiá la palabra, dejá igual el resto y volvé a correr. Si la salida cambia, esa palabra influyó en ese caso. Si no cambia, no queda probado que no influya: con otro reemplazo, u otra frase, puede cambiar. Compará las probabilidades, o elegí siempre la más probable: si se sortea, la salida puede cambiar sola.

## Decidí antes de probar

Alguien cambia el primer token de una frase de tres y ve que el segundo resultado quedó igual, con todos los decimales. Dice: «entonces el segundo token no mira al primero». ¿Le creerías? Escribí qué otra cosa pudo pasar y qué números le pedirías. Guardá tu decisión para la práctica.

## Para llevarte

- La atención compara, reparte pesos que suman 1 y promedia vectores.
- Un puntaje 0 o negativo también recibe algo de peso.
- En los modelos que escriben de a un token, cada resultado usa su token y los anteriores. Cambiar uno nunca mueve los resultados de antes; los otros puede moverlos.
- Un peso dice por cuánto se multiplica cada vector antes de sumar, no cuánto aporta ni por qué salió una respuesta. Para poner a prueba si una palabra influyó, cambiala y compará la salida.

> **Fuente:** que un peso grande puede aportar cero, y que hace falta probar con cambios para saber qué influye, adaptan [Dive into Deep Learning, §10.1.3](https://d2l.ai/chapter_attention/queries-keys-values.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las dos posturas de 2019 resumen [Attention is not Explanation](https://aclanthology.org/N19-1357/), de Sarthak Jain y Byron C. Wallace, y [Attention is not not Explanation](https://aclanthology.org/D19-1002/), de Sarah Wiegreffe y Yuval Pinter, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias y ejemplos propios.
