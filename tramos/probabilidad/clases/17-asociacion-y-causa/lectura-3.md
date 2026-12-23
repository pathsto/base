# Los peores mejoran solos (10 min)

Caso **ficticio**. En una liga de básquet, el entrenador llama a las jugadoras con peor puntaje de la primera fecha y les da una charla. En la segunda, casi todas mejoran. ¿Fue la charla?

## Un mundo sin ninguna causa

Armemos una liga de dados, donde nadie da charlas. El promedio de todas es 7. Miramos solo a las que sacaron **4 o menos** en la primera fecha: promedian 3,3. ¿Qué se espera de ellas en la segunda?

| Cómo se arma el puntaje | Primera fecha | Segunda, en promedio |
|---|---|---|
| Todo suerte: dos dados nuevos cada vez | 3,3 | **7** |
| Mitad y mitad: un dado que queda fijo, que es lo que sabe, y otro nuevo cada vez | 3,3 | **5,2** |
| Todo lo que sabe: dos dados que quedan fijos | 3,3 | **3,3** |

En las dos primeras filas mejoran, y nadie hizo nada. En la del medio, quien saca 4 o menos suele saber poco **y** haber tenido un mal día. Lo que sabe se queda. El mal día, por lo común, no se repite.

Eso es la **regresión a la media** (*regression to the mean*): quienes se eligen por un resultado extremo suelen quedar, la vez siguiente, más cerca del promedio. Pasa si en ese resultado hubo algo de suerte, y pasa más cuanto más pesó la suerte. A las mejores les toca el camino contrario.

Es una tendencia del grupo. Una jugadora en particular puede volver a sacar 3.

## Cómo se separa de la charla

Comparar «antes» y «después» no sirve, porque la mejora se esperaba igual. Hace falta un grupo que también haya salido muy abajo y **no** haya tenido la charla. Si se sortea entre las peores quién la recibe, los dos grupos suben por la misma razón. Lo que suba **de más** el grupo con charla es lo que se le puede atribuir, con la duda que deja el azar.

## Qué arregla un sorteo

| Problema | Qué hace el sorteo |
|---|---|
| Un factor de confusión, conocido o no | Lo reparte sin mirar a quién. Los grupos quedan parecidos **en promedio**; en un sorteo particular pueden diferir. |
| Causa invertida | La corta: el resultado no pudo decidir quién iba a cada grupo. |
| Regresión a la media | No la evita. Hace que les toque a los dos grupos. |

## Qué no arregla

- **El azar.** Con grupos chicos, uno puede salir mejor por casualidad. Por eso se informa la diferencia con su valor p (cada cuánto daría el azar solo una diferencia así o más grande) o con un intervalo, que dice entre qué valores puede estar la diferencia real.
- **Lo que pasa después.** Si muchas abandonan en un grupo y pocas en el otro, quienes quedan ya no son los grupos sorteados.
- **A quién representa.** Sortear entre voluntarias dice qué pasó con ellas. No dice que sea igual para el resto.

Y hay cosas que no se pueden o no se deben sortear, como exponer a alguien a un daño. Ahí se trabaja con lo observado: se buscan casos parecidos, se mira qué vino antes y se dice qué explicaciones siguen en pie.

## Para decidir

Caso **ficticio**. Un municipio pone reductores de velocidad en las 15 calles con más quejas por ruido del año. Al año siguiente, las quejas bajan en 11 de las 15. Pensá qué dos explicaciones admite ese dato y qué comparación las separa. Después seguí con el chequeo.

## Para llevarte

- Si cada lado recibió distinta proporción de casos difíciles, el total puede contradecir a los grupos. Compará con la misma mezcla.
- Conviene separar por algo que ya estaba, importa para el resultado y pudo quedar repartido distinto en cada lado. Si vino después y lo movió lo que comparás, separar por eso engaña.
- Quienes se eligen por un resultado extremo suelen acercarse al promedio, si hubo algo de suerte. Comparalos con otros igual de extremos.
- Un sorteo corta la causa invertida y reparte lo que ya estaba. No borra el azar, no retiene a quienes abandonan ni dice a quién representan los datos.

> **Fuente:** la idea de armar un puntaje con saber y suerte está adaptada de [«Regresión a la media»](https://es.wikipedia.org/w/index.php?title=Regresi%C3%B3n_a_la_media&oldid=154936315), de colaboradores de Wikipedia, versión del 29 de octubre de 2023, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: dados en lugar de exámenes, y tabla propia. Qué permite concluir un sorteo está adaptado de [Introduction to Modern Statistics, §§2.2 y 2.3](https://openintro-ims.netlify.app/data-design), de Mine Çetinkaya-Rundel y Johanna Hardin, en inglés, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen y otros ejemplos. Los casos son propios; los promedios salen de contar las 36 combinaciones de dos dados.
