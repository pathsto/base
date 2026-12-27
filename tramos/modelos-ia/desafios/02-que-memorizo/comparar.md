Trae la solución, en el orden de las partes. Si usás un asistente, también sirve para revisar lo que te conteste.

Con la tabla de sorpresas podés llegar a una diferencia de hasta 0,08. Vale igual.

## 1. El número que se entrena

| p | Entrenamiento (7 y 1) | No visto (3 y 2) |
| --- | --- | --- |
| 0,5 | 1,00 | 1,00 |
| 0,6 | 0,81 | **0,97** |
| 0,7 | 0,67 | 1,00 |
| 0,8 | 0,57 | 1,12 |
| 0,9 | **0,55** | 1,42 |

- **Una cuenta entera.** Con p = 0,6: en el entrenamiento, (7 × 0,74 + 1 × 1,32) ÷ 8 = 0,81. En lo no visto, (3 × 0,74 + 2 × 1,32) ÷ 5 = 0,97.
- **El primer movimiento** compara también con 0,4, que da 1,25 en el entrenamiento. Por eso va para arriba.
- **Frena en 0,9**, después de cuatro movimientos. El vecino de arriba es 1 y no se prueba. El de abajo da más.
- **Desde el segundo movimiento**, el que va de 0,6 a 0,7, lo no visto empeora, aunque el entrenamiento siga mejorando.
- **Con mesas nuevas, 0,6.** Es el lugar con menos sorpresa en lo no visto. Son solo 5 mesas, y se usaron para elegir: para informar cuánto se equivoca hace falta medir en otras.

**Objetivo 1 en «logrado»** si coinciden los lugares, las dos columnas, dónde frena y desde qué movimiento empeora lo no visto, y elegiste 0,6 por la columna de lo no visto.

## 2. Los dos modelos

**Las notas.** `barra pide sopa` y `salón pide arroz` ya estaban en el entrenamiento: se sacan. Quedan tres: `salón repite arroz`, `patio pide guiso` y `barra repite sopa`.

**Las cantidades.** El vocabulario tiene 10 tokens: ocho palabras, `<fin>` y `<desconocido>`. En lo no visto hay 3 × 4 = 12 predicciones y 1 es `<desconocido>`, por `guiso`.

**Las filas del modelo uno**

| Contexto | Siguientes | Total |
| --- | --- | --- |
| `<fin>` | `patio` 5, `barra` 4, `salón` 2 | 11 |
| `barra` | `pide` 4 | 4 |
| `patio` | `pide` 4, `repite` 1 | 5 |
| `salón` | `pide` 2 | 2 |
| `pide` | `sopa` 4, `flan` 4, `arroz` 2 | 10 |
| `repite` | `flan` 1 | 1 |
| `sopa` | `<fin>` 4 | 4 |
| `flan` | `<fin>` 5 | 5 |
| `arroz` | `<fin>` 2 | 2 |

En el modelo dos, `barra pide` tiene solo `sopa` 4; `patio pide`, solo `flan` 4; `salón pide`, solo `arroz` 2; `patio repite`, solo `flan` 1. Las dos primeras predicciones de cada nota dan lo mismo en los dos modelos.

**Cada nota no vista**

| Nota | Modelo | Probabilidades | Sorpresas | Promedio |
| --- | --- | --- | --- | --- |
| `salón repite arroz` | uno | 2,1/12 · 0,1/3 · 0,1/2 · 2,1/3 | 2,51 · 4,91 · 4,32 · 0,51 | 3,06 |
| | dos | 2,1/12 · 0,1/3 · 0,1/1 · 0,1/1 | 2,51 · 4,91 · 3,32 · 3,32 | 3,52 |
| `barra repite sopa` | uno | 4,1/12 · 0,1/5 · 0,1/2 · 4,1/5 | 1,55 · 5,64 · 4,32 · 0,29 | 2,95 |
| | dos | 4,1/12 · 0,1/5 · 0,1/1 · 0,1/1 | 1,55 · 5,64 · 3,32 · 3,32 | 3,46 |
| `patio pide guiso` | uno | 5,1/12 · 4,1/6 · 0,1/11 · 0,1/1 | 1,23 · 0,55 · 6,78 · 3,32 | 2,97 |
| | dos | 5,1/12 · 4,1/6 · 0,1/5 · 0,1/1 | 1,23 · 0,55 · 5,64 · 3,32 | 2,69 |

**Los cuatro promedios**

| Modelo | Entrenamiento | No visto |
| --- | --- | --- |
| uno | 1,01 | 3,00 |
| dos | 0,74 | 3,22 |

- **Con pedidos nuevos, el uno:** tiene menos sorpresa en lo no visto. **Memorizó más el dos:** baja en el entrenamiento y sube en lo no visto.
- **Con las cinco notas** daban 2,27 y 2,26. Las dos copias tapaban la diferencia.
- **Si salteaste la desconocida** te dio 2,65 y 3,00. Son 11 predicciones: falta una de las difíciles.
- **Un límite.** Son tres notas. En `patio pide guiso` le fue mejor al dos, y con otras tres el resultado puede cambiar.

Si a mano te cuesta el entrenamiento, estos son los promedios de cada nota: `barra pide sopa` 0,89 y 0,60; `patio pide flan` 0,86 y 0,59; `salón pide arroz` 1,48 y 1,01; `patio repite flan` 1,19 y 1,35. Se multiplican por 4, 4, 2 y 1, se suman y se dividen por 11.

**Objetivo 2 en «logrado»** si coinciden las notas y la razón para sacar las otras dos, las cantidades, los cuatro promedios y la nota que mostraste, y tu conclusión usa las dos columnas.

## 3. El pedido trampa

De todas las notas de tres palabras que se pueden armar con el vocabulario, seis cumplen:

| Nota | Uno | Dos | Diferencia |
| --- | --- | --- | --- |
| `barra pide flan` | 0,87 | 1,94 | 1,07 |
| `patio pide sopa` | 0,87 | 1,93 | 1,06 |
| `salón pide flan` | 1,17 | 2,06 | 0,88 |
| `salón pide sopa` | 1,18 | 2,06 | 0,87 |
| `patio pide arroz` | 1,17 | 1,99 | 0,81 |
| `barra pide arroz` | 1,18 | 2,00 | 0,81 |

Si la tuya no está, alguna condición no se cumple. Para ver cuál, agregá al programa de la consigna `print(medir(["tu nota acá"], 1, True))` y lo mismo con 2.

**Las que no sirven.** `barra repite flan` se separa 0,77, pero al modelo uno ya le resulta rara: 2,07. No muestra memoria, muestra que `repite` casi no apareció después de `barra`.

**Una explicación que alcanza,** para `barra pide flan`: «Se separan sobre todo en `flan`. El uno mira `pide`, que tiene `flan` 4 de 10: le da 4,1/11 y la sorpresa es 1,42. El dos mira `barra pide`, que solo tiene `sopa` 4: le da 0,1/5 y la sorpresa es 5,64. El uno aprendió qué se pide en el restaurante. El dos guardó qué pidió la barra, y cualquier otro plato le parece casi imposible».

En el `<fin>` del final también se separan, pero apenas, 0,23 y 0,29, porque `pide flan` sí apareció, con `<fin>` 4. Con `salón pide flan` pasa lo mismo.

**Objetivo 3 en «logrado»** si tu nota cumple las dos condiciones y tu explicación nombra, en la predicción donde más se separan, los dos contextos con sus cuentas. «El dos memorizó más» no alcanza.

## 4. Cómo seguir

- **Todos los objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y hacelo de nuevo otro día, sin mirar.
- **Si usás un asistente y te dice otra cosa,** buscá acá el mismo dato y rehacé esa cuenta. Si te da lo mismo que acá, se equivocó el asistente.

> **Fuente:** los casos, las tablas y las cuentas son propios.
