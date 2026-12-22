**Ayuda permitida:** sin ayuda. Para el inglés podés usar un diccionario y el glosario de abajo. Trabajá en papel y guardá cada intento, también los que corrijas.

# Reconstruí la explicación de una caída

Vas a leer unas pocas líneas del [apéndice D de *Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), en inglés. Es un informe de incidente **ficticio**: el libro lo incluye como ejemplo de cómo se escribe uno, y el buscador del que habla se presenta en el [capítulo 2](https://sre.google/sre-book/production-environment/) como un servicio de muestra. Sirve para practicar. No lo cites como prueba de que algo ocurrió.

La historia: un buscador de palabras en las obras de Shakespeare deja de funcionar durante 66 minutos el día en que aparece un soneto desconocido.

| Término | Qué quiere decir acá |
|---|---|
| *cascading failure* | Cae una parte, las demás reciben su trabajo y van cayendo también. |
| *load* | Carga: cuánto trabajo recibe el sistema en un momento. |
| *resource leak* | El programa toma algo limitado de la máquina y no lo devuelve. Se le dice también *leak*. |
| *corpus* | El conjunto de textos en los que busca. |
| *task failures* | Caídas de cada copia del programa que atiende búsquedas. |

## 1. Predecí y leé (15 min)

Antes de abrir el enlace, anotá qué causa esperás encontrar y por qué.

Abrí el apéndice y leé el encabezado hasta «Root Causes» inclusive. Esa entrada tiene tres oraciones. Escribí con tus palabras qué dice cada una y numeralas 1, 2 y 3. Todavía no mires «Timeline».

Contestá:

- ¿Qué hecho da por sabido el informe?
- ¿Qué te pide aceptar sobre ese hecho?

**Para retomar:** guardá tu predicción y las tres oraciones en tus palabras. Al volver, tapá el inglés y seguí con tu versión.

## 2. Armá la ficha (25 min)

Escribí la conclusión y las premisas explícitas, una por renglón y como afirmaciones. Al lado de cada una poné de qué oración sale. Una oración puede traer más de una parte.

Después dibujá las flechas. Si para llegar a la conclusión hace falta un paso que el texto no escribe, agregalo y marcalo «[implícita]».

Comprobá la ficha de dos maneras:

- Leela de arriba hacia abajo con «por lo tanto» en cada flecha.
- Volvé al inglés y buscá alguna afirmación de las tres oraciones que no esté en tu ficha. Si la dejaste afuera a propósito, anotá por qué.

**Para retomar:** guardá la ficha con sus flechas. Al volver, contá el argumento en voz alta sin mirarla.

## 3. Buscá lo que no se dice (25 min)

Escribí al menos dos premisas implícitas. Una pista: el informe habla de una **combinación**. ¿Qué tendría que pasar con cada factor si actuara solo?

Hacé la prueba con cada candidata: imaginala falsa, dejá igual lo que el texto dice y mirá si la conclusión todavía se sostiene. Escribí el resultado en una línea.

Hacé la misma prueba con estas dos y decidí si las sumarías:

- Cualquier palabra nueva tira abajo cualquier buscador.
- El buscador se usa en varios países.

Terminá con una elección: ¿cuál de tus implícitas te parece la más débil y por qué?

**Para retomar:** guardá las candidatas con su prueba, también las descartadas.

## 4. Comparala con la cronología (25 min)

Elegí tres renglones de tu trabajo: dos premisas explícitas y una implícita. Antes de seguir, anotá qué esperás encontrar sobre cada uno en «Timeline».

Buscalos ahí y completá:

| Renglón de tu ficha | Hora y qué dice la línea, en tus palabras | Qué no demuestra esa línea |
|---|---|---|

Si no encontrás ninguna línea, escribí «no consta». Que no conste no lo vuelve falso.

## 5. Un caso nuevo (25 min)

Caso ficticio. La encargada de un vivero le escribe a la dueña:

> «Pasemos el riego a la madrugada. El martes se secaron doce plantines porque la manguera quedó cerrada; eso ya lo hablamos y no lo discuto. Lo que me preocupa es otra cosa. El medidor marca 900 litros cuando regamos al mediodía y 600 cuando regamos a las cinco de la mañana, los mismos canteros. Por lo tanto, al mediodía se nos pierden 300 litros por riego. ¿Quién quiere pagar agua que no le llega a la planta?»

Entregá la ficha completa, las flechas y la premisa implícita que revisarías primero, con la prueba que la delata. Si dejaste afuera alguna frase, justificalo.

Antes de abrir la solución, anotá en qué renglón de los dos casos tenés menos confianza. Después compará y marcá la primera diferencia. Tu redacción puede ser otra: lo que importa es qué sostiene a qué.

> **Fuente:** el caso de los puntos 1 a 4 es el apéndice D de [*Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), de Betsy Beyer, Chris Jones, Jennifer Petoff y Niall Richard Murphy (eds.), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). Se enlaza y se cuenta con palabras propias; no se copia ni se traduce. La idea de *cascading failure* sigue al [capítulo 22](https://sre.google/sre-book/addressing-cascading-failures/) del mismo libro. El caso del vivero es propio.
