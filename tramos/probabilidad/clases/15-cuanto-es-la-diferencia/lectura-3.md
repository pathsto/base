# Tres atajos que fallan (11 min)

## «Los dos intervalos se superponen, así que no hay diferencia»

Volvamos a la tienda **ficticia**. Con las mismas remuestras se puede armar un intervalo para cada grupo. Al lado, otro aviso que dio 72 de 100 contra los mismos 64:

| | Con aviso | Sin aviso | ¿Se superponen? | Diferencia |
|---|---|---|---|---|
| Primer aviso | 70 % a 86 % | 54 % a 73 % | sí, de 70 a 73 | **2 a 27** puntos |
| Segundo aviso | 63 % a 80 % | 55 % a 73 % | sí, de 63 a 73 | **−5 a 20** puntos |

En las dos filas hay superposición. En la primera, el intervalo de la diferencia deja afuera el 0; en la segunda, no. Que se superpongan **no decide**.

¿Por qué? Para que los dos grupos coincidan, el primero tendría que haber salido bastante más alto que su valor real y el segundo, bastante más bajo, **los dos a la vez**. Que pasen juntas esas dos rarezas es menos común que cada una sola. El intervalo de la diferencia lo tiene en cuenta; mirar a ojo los otros dos, no.

Entonces, si la pregunta es por la diferencia, armá el intervalo **de la diferencia**.

## «El 0 está adentro, así que dan lo mismo»

Un programa inventó dos grupos ficticios donde la respuesta se conoce: en uno pasa algo el 30 % de las veces y en el otro, el 20 %. La diferencia real es de **10 puntos**. Sorteó 100 casos de cada uno, armó el intervalo y lo repitió con muestras nuevas. Las primeras cuatro:

| Muestra | Intervalo | ¿Contiene el 10? | ¿Contiene el 0? |
|---|---|---|---|
| 1 | 2 a 23 | sí | no |
| 2 | −6 a 18 | sí | **sí** |
| 3 | −2 a 21 | sí | **sí** |
| 4 | 4 a 28 | sí | no |

En 10.000 muestras, 9549 intervalos contuvieron el 10: el método cumple. Pero 6444 también contuvieron el 0. Con 100 por grupo, casi dos de cada tres experimentos no logran distinguir de cero una diferencia de 10 puntos **que existe**.

La parte que sí lo logra se llama **poder estadístico** (*statistical power*). Acá es de unas 36 de cada 100. Crece con más datos, y es mayor cuando la diferencia real es más grande. Por eso conviene pensar antes cuántos casos hacen falta para ver la diferencia que importa.

## «La hoja dio un intervalo, así que vale 95 %»

Con pocos casos, las bolsas copian mal lo que pasa afuera y el método acierta menos:

| Prueba con diferencia conocida | Aciertos de 10.000 |
|---|---|
| 10 % contra 2 %, con 20 casos por grupo | 8598 |
| Promedios de dos listas de tiempos, con 5 datos por grupo | 8743 |
| Las mismas listas, con 15 por grupo | 9315 |

Las dos listas son las de los recorridos de la parte 4 de la práctica, que es optativa.

En la primera fila fallaron 1402. En 1385 de ellas, uno de los dos grupos había salido sin ningún caso. Su bolsa da siempre 0 %, como si ese porcentaje se conociera con exactitud.

Cuando un grupo tiene cinco datos, o casi todos sus casos son iguales, mostrá los datos y avisá que el intervalo puede fallar más de lo que dice.

## Para decidir

Caso **ficticio**. Un cine sorteó dos correos entre 180 personas, 90 y 90. Antes de mandarlos escribió que cambiaría el correo si el nuevo lograba 10 compras más de cada 100. Con el nuevo compró el 70 %, con un intervalo de 61 % a 80 %. Con el viejo, el 53 %, de 43 % a 63 %. El intervalo de la diferencia va de 2 a 30 puntos. Alguien dice: «Se superponen. No hay diferencia y nos quedamos con el viejo». Pensá qué le contestás y qué harías. Lo vas a escribir en el chequeo.

## Para llevarte

- Para estimar una diferencia, volvé a muestrear cada grupo por separado, restá siempre en el mismo orden y quedate con el 95 % del medio.
- Antes de mirar los datos, escribí qué diferencia te importaría y por qué. Después mirá dónde cae el intervalo respecto del 0 **y** de ese número.
- Si contiene los dos, faltan datos. Si deja afuera el 0 pero no llega a lo que importa, la diferencia es demasiado chica. En el medio hay más de una decisión razonable.
- Que los intervalos de cada grupo se superpongan no decide la diferencia. Y con pocos casos, el método puede acertar menos de lo que promete.

> **Fuente:** que dos intervalos superpuestos no muestran que falte una diferencia está adaptado de [Statistics Done Wrong, «When differences in significance aren't significant differences»](https://www.statisticsdonewrong.com/significant-differences.html), y la idea de poder, de [«Statistical power and underpowered statistics»](https://www.statisticsdonewrong.com/power.html), de Alex Reinhart, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Que cinco datos casi nunca alcanzan lo dice [Introduction to Modern Statistics, §20.2](https://openintro-ims.netlify.app/inference-two-means), de Mine Çetinkaya-Rundel y Johanna Hardin, en inglés, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen en castellano, casos y simulaciones propios.
