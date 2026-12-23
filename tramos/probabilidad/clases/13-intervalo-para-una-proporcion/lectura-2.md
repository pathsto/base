# Qué afirma el 95 % (9 min)

El intervalo de la tienda va del 8 % al 30 %. ¿Dónde entra el 95 %? Para verlo hace falta un caso en el que se conozca la respuesta.

## Una prueba con la respuesta a la vista

Un programa inventó una ciudad con miles de hogares **ficticios** donde el 24 % tiene bicicleta. Después hizo de cuenta que no lo sabía: sorteó 50 hogares, armó el intervalo con 1000 remuestras y empezó de nuevo con otros 50. Estas son las diez primeras muestras:

| Muestra | Con bicicleta | Intervalo del 95 % | ¿Contiene el 24 %? |
|---|---|---|---|
| 1 | 18 % | 8 % a 28 % | sí |
| 2 | 12 % | 4 % a 22 % | **no** |
| 3 | 22 % | 12 % a 32 % | sí |
| 4 | 18 % | 8 % a 28 % | sí |
| 5 | 24 % | 12 % a 36 % | sí |
| 6 | 28 % | 16 % a 40 % | sí |
| 7 | 30 % | 18 % a 42 % | sí |
| 8 | 16 % | 6 % a 28 % | sí |
| 9 | 30 % | 18 % a 44 % | sí |
| 10 | 30 % | 16 % a 42 % | sí |

El 24 % está quieto. **Lo que cambia de una muestra a otra es el intervalo.** En 10.000 muestras, 9557 intervalos contuvieron el 24 %. El 95 % habla de eso: de cada cuántas muestras el método acierta.

Quien sacó la muestra 2 hizo todo bien y su intervalo no contiene el valor. En la vida real tendría un solo renglón de la tabla, sin la última columna.

## Cómo decirlo

*Introduction to Modern Statistics* lo dice así: «Cerca de 1 de cada 20 intervalos de confianza del 95 % bien hechos no va a capturar el valor buscado, solo por la variabilidad natural de los datos».

Para la tienda, una forma correcta de escribirlo es:

> Con un 95 % de confianza, entre el 8 % y el 30 % de los pedidos del mes llegó tarde. El método que usamos da un intervalo que contiene el valor real en cerca de 95 de cada 100 muestras.

Hay dos frases parecidas que dicen otra cosa:

- **«Hay un 95 % de probabilidad de que el valor real esté entre 8 % y 30 %».** El porcentaje de pedidos tarde del mes ya es un número fijo: está entre 8 % y 30 % o no está. El azar estuvo en el sorteo, y por eso el 95 % describe al método.
- **«95 de cada 100 pedidos…».** El intervalo habla del porcentaje de todos los pedidos juntos. No dice nada de cada pedido.

## Cuándo no llega a 95

El método acierta cerca de 95 de cada 100 veces si se cumplen dos cosas.

**La muestra salió por sorteo de aquello sobre lo que querés hablar.** Si solo contesta quien está enojado, el intervalo queda centrado en el lugar equivocado. Con más respuestas del mismo tipo se angosta, pero no se corrige.

**Hay suficientes casos de los dos tipos.** El programa repitió la prueba en otra ciudad ficticia, donde solo el 7 % tiene bicicleta. Con muestras de 50, acertó en 8704 de 10.000. De las 1296 que fallaron, 930 tenían un solo hogar con bicicleta: su intervalo terminaba en 6 % y no llegaba al 7 %. Otras 267 no tenían ninguno, y su intervalo iba de 0 % a 0 %.

Por eso, cuando en la muestra hay apenas uno o dos casos, conviene avisar que el intervalo puede fallar más de lo que promete. Cuando no hay ninguno, hace falta otra cuenta, que es el tema de la próxima lectura.

## Te toca completar

La tienda se había propuesto que no llegara tarde más del 25 % de los pedidos. En la muestra dio 18 %. ¿Puede anunciar que cumplió? Mirá el intervalo y completá la razón: «Todavía no, porque…». Escribilo antes de pasar al chequeo.

> **Fuente:** la frase citada es una traducción propia de [Introduction to Modern Statistics, §13.6.2](https://openintro-ims.netlify.app/foundations-mathematical), de Mine Çetinkaya-Rundel y Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es); la §13.6.3 dice qué forma de hablar es incorrecta. Que lo que cambia es el intervalo y no el valor está contado con palabras propias a partir de [Irizarry, §15.6.2](https://rafalab.dfci.harvard.edu/dslibro/inference.html), CC BY-NC-SA 4.0, solo enlace. Las ciudades y las tablas son propias.
