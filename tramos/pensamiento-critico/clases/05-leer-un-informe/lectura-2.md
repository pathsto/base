# Dónde está cada dato (9 min)

El informe del club cabía en un párrafo. Los informes reales reparten la información en varias partes, y un mismo dato puede estar completo en una y resumido en otra. Conviene anotar **en qué parte encontraste cada cosa**, para poder volver.

## Un caso real

Entre el 7 y el 9 de septiembre de 2022 falló algo pequeño en Wikipedia: las sugerencias que aparecen cuando empezás a escribir en el buscador. El [informe](https://wikitech.wikimedia.org/wiki/Incidents/2022-09-09_Elastic_Autocomplete_Missing) está en inglés y la página todavía figura como borrador. Esto dice:

| Pregunta | Qué dice el informe | Dónde |
|---|---|---|
| Impacto | Durante 4 a 8 horas, quienes escribían en el buscador recibieron muchas veces sugerencias raras y poco útiles. | «Summary», en el renglón «Impact». |
| Causa | Estaban actualizando el buscador. El día 7 falló la preparación de los datos de donde salen las sugerencias, y nadie se enteró. El 8 pasaron el tráfico a las máquinas que tenían esos datos mal. | «Timeline», días 7 y 8. «Summary» solo dice que fue un efecto inesperado de la actualización. |
| Detección | La notaron personas que usan Wikipedia. El primer aviso que registra es de la 01:00 UTC del día 9. No sonó ninguna alarma. | «Detection» y «Timeline». |

A la 01:00, esas personas contaron que lo veían desde hacía más o menos una hora. El informe no da la hora exacta en que lo notó la primera. Sí dice quiénes lo notaron y cuándo lo contaron. Por eso, como hora de detección anotamos la de ese primer aviso, aunque el equipo se entere después.

Es distinto si un informe solo cuenta algo que hicieron cuando ya lo sabían, como pedir un arreglo. Esa hora no es la detección: dice hasta cuándo, como muy tarde, pudieron notarlo.

Mirá tres cosas de esa tabla:

- **La causa no tiene título propio.** Si buscás la palabra *cause*, la encontrás en una frase que felicita a quien la descubrió, y ahí no dice cuál fue. Hay que ir a la cronología.
- **«4 a 8 horas» se entiende recién en «Timeline».** El problema empezó a las 00:18. A las 05:10 cambiaron la forma de buscar, pero algunas sugerencias viejas podían seguir guardadas tres horas más. Por eso da un mínimo y un máximo.
- **Hay algo que no está.** El informe no dice cuántas personas vieron esas sugerencias.

El orden que usamos:

1. Leer el resumen y anotar lo que responde a cada pregunta.
2. Ir a la cronología y a las demás partes para completar o corregir.
3. Escribir al lado de cada dato dónde está.

Si dos partes dicen cosas distintas, anotá las dos con su lugar. Elegir una sola esconde una pregunta que vale la pena hacer.

## Completá la razón

En la cronología hay otra línea: a las 02:13, alguien lleva el problema al canal donde conversa el equipo que se ocupa del buscador.

Escribí en papel: «La detección es a la 01:00 y no a las 02:13 porque ______. La línea de las 02:13 sirve para saber ______».

Guardá tu respuesta para el chequeo.

> **Fuente:** el caso está adaptado de [Incidents/2022-09-09 Elastic Autocomplete Missing](https://wikitech.wikimedia.org/wiki/Incidents/2022-09-09_Elastic_Autocomplete_Missing), de la comunidad de Wikitech, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, explicación sin términos técnicos y orden en tabla.
