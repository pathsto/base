# Ponerle costo a cada error (9 min)

Con las bicicletas del bloque anterior, el umbral 4 manda tres al taller de más y el 9 deja tres con falla en la calle. ¿Cuál es mejor? La tabla de errores sola no lo dice. Falta saber cuánto molesta cada error.

## Lo que se puede decidir sin costos

Una sola cosa: descartar. Con umbral 5 hay 3 falsos positivos y 1 falso negativo. Con umbral 4 hay los mismos 3 falsos positivos y ningún falso negativo. El 5 pierde, cueste lo que cueste cada error, mientras ninguno sea gratis.

Entre el 4, el 6 y el 9 no pasa eso: cada uno gana en un error y pierde en el otro. Quien elige el que tiene menos errores en total también está usando costos: supone que los dos errores cuestan lo mismo.

## La cuenta

El **costo de un error** es lo que cuesta de más que haber acertado. Puede medirse en dinero, en horas o en otra unidad, siempre la misma para los dos errores. Es un promedio: algunas fallas darán más trabajo y otras, menos.

Costos **ficticios**: un viaje al taller de más lleva 1 hora de trabajo. Una falla en la calle lleva 3 horas, porque hay que ir a buscar la bicicleta.

**Costo total = falsos positivos × 1 + falsos negativos × 3**

| Umbral | Falsos positivos | Falsos negativos | Costo en horas |
|---|---|---|---|
| 4 | 3 | 0 | 3 × 1 + 0 × 3 = **3** |
| 6 | 1 | 1 | 1 × 1 + 1 × 3 = **4** |
| 9 | 0 | 3 | 0 × 1 + 3 × 3 = **9** |

Con estos costos conviene el 4.

## ¿Y los umbrales que no probaste?

Tres umbrales son solo tres candidatos. Podría haber otro mejor. No hace falta probar infinitos: entre un puntaje y el siguiente, los avisos no cambian. Alcanza con probar cada puntaje que aparece y uno más alto que todos, que equivale a no avisar nunca. En las bicicletas son diez umbrales, del 1 al 10, y ninguno cuesta menos de 3 horas. El 4 gana también entre todos.

## Completá la cuenta

Ahora hay gente que recorre las calles con herramientas. Atender una falla en la calle pasa a costar 1 hora, igual que un viaje al taller de más. Los errores son los mismos. Falta el costo:

| Umbral | Falsos positivos | Falsos negativos | Costo en horas |
|---|---|---|---|
| 4 | 3 | 0 | |
| 6 | 1 | 1 | |
| 9 | 0 | 3 | |

Hacé las tres cuentas en papel y anotá qué umbral elegís. Vuelve en el chequeo.

> **Fuente:** el caso, los costos y la cuenta son propios.
