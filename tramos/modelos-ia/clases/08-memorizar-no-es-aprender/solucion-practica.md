# Qué copió y qué predijo

Las salidas son de Python 3.14.3; con 3.9.6 salió lo mismo.

## 1. Una fila por contexto, a mano

**Vocabulario:** `ana`, `lava`, `la`, `taza`, `el`, `plato`, `leo`, `seca`, `<fin>` y `<desconocido>`. Son 10. `olla` no entra: está solo en lo no visto.

| Una palabra | Siguió | Dos palabras | Siguió |
| --- | --- | --- | --- |
| `<fin>` | `ana` 2, `leo` 2 | `<fin> <fin>` | `ana` 2, `leo` 2 |
| `ana` | `lava` 2 | `<fin> ana` | `lava` 2 |
| `leo` | `lava` 1, `seca` 1 | `<fin> leo` | `lava` 1, `seca` 1 |
| `lava` | `la` 2, `el` 1 | `ana lava` | `la` 1, `el` 1 |
| | | `leo lava` | `la` 1 |
| `seca` | `la` 1 | `leo seca` | `la` 1 |
| `la` | `taza` 3 | `lava la` | `taza` 2 |
| | | `seca la` | `taza` 1 |
| `el` | `plato` 1 | `lava el` | `plato` 1 |
| `taza` | `<fin>` 3 | `la taza` | `<fin>` 3 |
| `plato` | `<fin>` 1 | `el plato` | `<fin>` 1 |

**La fila `la`:** `taza` recibe 3,1 / 4 = 0,775 y cada una de las otras nueve, 0,1 / 4 = 0,025. Suma 0,775 + 9 × 0,025 = 1. **Un contexto nunca visto:** 0,1 / 1 = 0,1 para las diez. Suma 1.

`leo seca el plato`:

| Sigue | Una palabra | Sorpresa | Dos palabras | Sorpresa |
| --- | --- | --- | --- | --- |
| `leo` | 2,1 / 5 = 0,42 | 1,25 | 2,1 / 5 = 0,42 | 1,25 |
| `seca` | 1,1 / 3 = 0,37 | 1,45 | 1,1 / 3 = 0,37 | 1,45 |
| `el` | 0,1 / 2 = 0,05 | 4,32 | 0,1 / 2 = 0,05 | 4,32 |
| `plato` | 1,1 / 2 = 0,55 | 0,86 | 0,1 / 1 = 0,10 | 3,32 |
| `<fin>` | 1,1 / 2 = 0,55 | 0,86 | 1,1 / 2 = 0,55 | 0,86 |
| Promedio | | **1,75** | | **2,24** |

`ana lava la olla`:

| Sigue | Una palabra | Sorpresa | Dos palabras | Sorpresa |
| --- | --- | --- | --- | --- |
| `ana` | 2,1 / 5 = 0,42 | 1,25 | 2,1 / 5 = 0,42 | 1,25 |
| `lava` | 2,1 / 3 = 0,70 | 0,51 | 2,1 / 3 = 0,70 | 0,51 |
| `la` | 2,1 / 4 = 0,53 | 0,93 | 1,1 / 3 = 0,37 | 1,45 |
| `<desconocido>` | 0,1 / 4 = 0,025 | 5,32 | 0,1 / 3 = 0,03 | 4,91 |
| `<fin>` | 0,1 / 1 = 0,10 | 3,32 | 0,1 / 1 = 0,10 | 3,32 |
| Promedio | | **2,27** | | **2,29** |

En la primera nota, casi toda la diferencia está en `plato`: con una palabra sirve lo que se contó después de `el`; con dos, `seca el` es nuevo.

## 2. Completá el programa

Los cuatro espacios:

```python
            tokens.append("<desconocido>")
    return (fila.get(siguiente, 0) + extra) / (total + extra * len(vocabulario))
vocabulario = armar_vocabulario(CHICO, 1)
    cuentas = contar(CHICO, vocabulario, largo)
```

- Tres `<fin>` alcanzan para el contexto más largo. Los `for` empiezan en 3 para no predecir esos tres, que no son parte de la nota. Con cualquier largo se predicen los mismos tokens.
- `tokens[5 - 2:5]` toma las posiciones 3 y 4.
- Las cuatro sumas tienen que dar 1.

```text
palabras posibles: 10
contexto 1
leo seca el plato 1.75
ana lava la olla 2.27
sumas: 1.0 1.0
contexto 2
leo seca el plato 2.24
ana lava la olla 2.29
sumas: 1.0 1.0
```

Si armaste el vocabulario con `CHICO_NUEVO`, también da 10 palabras y, por casualidad, los mismos promedios. El programa no avisa: el error se ve leyendo de dónde sale la lista. Con las dos listas juntas da 11, y los promedios cambian apenas: 1,81 y 2,32 con una palabra.

## 3. La plaza

```text
extra: 0.01 palabras posibles: 48
1 1.42 2.94
2 1.1 3.73
3 0.97 3.82
1 filas: 47 suman 1: 47 un solo siguiente: 18
  contextos nuevos: 1 de 91
2 filas: 99 suman 1: 99 un solo siguiente: 67
  contextos nuevos: 16 de 91
3 filas: 149 suman 1: 149 un solo siguiente: 127
  contextos nuevos: 36 de 91
nunca visto: 1.0
```

**La marca está en dos palabras.** De una a dos, la sorpresa baja en entrenamiento de 1,42 a 1,10 y sube en lo no visto de 2,94 a 3,73. De dos a tres sigue igual: 0,97 y 3,82. Ninguna de las 10 frases está repetida entre las 30.

**Las filas suman 1:** 47 de 47, 99 de 99 y 149 de 149. Son los contextos que aparecieron en el entrenamiento. La última línea comprueba uno que nunca apareció: también da 1.

**Un solo siguiente:** 127 de las 149 filas de tres palabras, contra 18 de las 47 de una. Esas filas recuerdan una sola continuación. En lo no visto, 36 de los 91 contextos de tres palabras no tienen fila, y ahí el modelo reparte parejo.

**Elegiría una palabra.** Con una ya hay distancia entre las dos columnas, así que tampoco está libre de copiar. Límite: se eligió mirando las 10 frases apartadas, y 2,94 puede ser optimista. Para informar un número final hacen falta frases nuevas.

¿Fue suerte del reparto? Se probó con 2000 repartos al azar de las mismas 40 frases. En 1988, la sorpresa bajó en entrenamiento y subió en lo no visto en los dos pasos. En los 2000, una palabra fue la mejor en lo no visto. No demuestra que pase con otro texto ni con uno más largo.

## 4. Sumar 1

```text
extra: 1 palabras posibles: 48
1 3.68 4.05
2 3.92 4.48
3 4.1 4.66
```

Las cuentas son las mismas. Cambió el reparto: sumar 1 agrega 48 al total de cada fila, y muchas filas tienen una sola cuenta. Ahora la columna de entrenamiento sube, de 3,68 a 4,10. Con esta salida sola dirías que alargar el contexto empeora todo, y no verías que la tabla de tres palabras copia. Además, las dos columnas son peores que con 0,01.

No hace falta llegar a 1. En la plaza, con 0,1 la columna de entrenamiento da 2,04, 2,05 y 2,16: ya no baja. Las filas tienen pocas cuentas, y 0,1 × 48 suma 4,8 al total de cada una. Por eso acá se usa 0,01. La columna de lo no visto sigue eligiendo una palabra: 2,94, 3,63 y 3,93.

## 5. Palabras desconocidas y otro tema

```text
extra: 0.01 palabras posibles: 48
1 1.42 2.94
2 1.1 3.73
3 0.97 3.82
desconocidas: 1 de 91
sorpresa: 11.67 las otras: 2.84
extra: 0.01 palabras posibles: 41
1 1.48 2.85
2 1.08 3.52
3 0.93 3.55
desconocidas: 6 de 91
sorpresa: 2.97 las otras: 2.84
extra: 0.01 palabras posibles: 5
1 1.19 1.16
2 1.06 1.15
3 0.91 1.11
desconocidas: 60 de 91
sorpresa: 0.47 las otras: 2.49
```

Las desconocidas pasan de 1 a 6 y a 60 de 91.

**Por qué cada una cuesta menos.** Con el mínimo en 1, `<desconocido>` no tiene ninguna cuenta: solo recibe el extra, y la única que hay cuesta 11,67. Con 3 ya se contó en el entrenamiento, y el promedio baja a 2,97. Eso sale de la regla, no de conocer las palabras nuevas.

**Por qué 8 no conviene.** Con el mínimo en 8 quedan 5 tokens posibles, y dos de cada tres predicciones son `<desconocido>`. La sorpresa baja a 1,16 porque la pregunta se volvió más fácil. **Contestaría:** «No predice mejor: borró las palabras. Y como el vocabulario es otro, 1,16 y 2,94 no se comparan». Para mostrarlo se midieron aparte, con una palabra de contexto, las 31 predicciones que siguen siendo palabras conocidas. Ahí la sorpresa sube de 2,23 a 2,49. La baja del promedio viene de las que pasaron a `<desconocido>`.

```text
extra: 0.01 palabras posibles: 48
1 1.42 6.59
2 1.1 5.65
3 0.97 5.71
desconocidas: 20 de 46
sorpresa: 9.59 las otras: 4.27
reparto parejo: 5.58
```

**Dos datos que apuntan a otra causa:**

- 20 de los 46 tokens son desconocidos y promedian 9,59. Las otras, 4,27. Faltan palabras como `horno` o `masa`, y eso pasa con cualquier contexto.
- La tabla es la misma en las dos medidas. Con una palabra da 2,94 en las frases nuevas de la plaza y 6,59 en la cocina. Lo que el modelo guardó no cambió; cambió el texto.

Lo que no está probado: cuánto pesa cada causa. Las que no son desconocidas también cuestan más que en la plaza, 4,27 contra 2,84. Ahí puede haber combinaciones nuevas y también apuestas copiadas de la plaza.

**No mejoró.** Con dos y tres palabras la mayoría de los contextos no tiene fila, y ahí el modelo reparte parejo: 5,58. Con una palabra encuentra más filas, como `la` o `sobre`, y apuesta por palabras de la plaza. Por eso le va peor que a un reparto parejo. Acercarse a 5,58 es dejar de apostar.

## 6. Una tanda nueva

**Rechazaría la recomendación.** 6 de las 9 frases ya estaban entre las 30: «el perro blanco corre detrás de la pelota roja», «el perro blanco toma agua en la fuente», «el viento mueve la rama del árbol viejo», «el jardinero riega las flores junto a la fuente», «la nena barre las hojas con la pala» y «el viento mueve las flores junto al muro». La tanda mide sobre todo entrenamiento.

Con las 3 nuevas solas:

```text
extra: 0.01 palabras posibles: 48
1 1.42 2.03
2 1.1 2.5
3 0.97 3.05
```

Ahora gana una palabra, y alargar empeora. Es lo contrario de lo que dice el informe.

Firmaría: «Antes de medir, saquen las frases que ya están en el entrenamiento. Con las que quedan, una palabra da menos sorpresa que dos. Son 3 frases: alcanza para no recomendar dos, no para dar un número final». También vale poner como condición juntar más frases nuevas, si señalaste las repetidas. No alcanza con decir que los números están cerca o que 9 frases son pocas: puede ser cierto, pero deja en pie una medida mal hecha.

Las notas, el programa y las cuentas son propios.
