# Veinte cuadros y ningún efecto (10 min)

Caso **ficticio**. Un museo quiere que la gente mire los cuadros con más calma. Prueba un cartel con una pregunta al lado de cada uno de sus 20 cuadros.

Con cada cuadro hace una prueba aparte. Elige a 6 visitantes que no participan en ninguna otra y sortea 3 que lo ven con el cartel y 3 que lo ven sin él. Mide cuántos segundos se queda cada uno. Esto pasó con el cuadro 8:

| | Segundos |
|---|---|
| Con cartel | 48, 61, 75 |
| Sin cartel | 20, 33, 41 |

Los tres que más se quedaron son justo los tres que vieron el cartel.

## Una comparación

Antes de medir, el museo había fijado una **regla**: tomar en serio un cartel solo si los tres que lo ven se quedan más que los otros tres. No le interesaba el caso contrario.

¿Con qué frecuencia pasa eso si el cartel no cambia nada? Ordená a los 6 visitantes del que menos se quedó, el 1, al que más, el 6, sin empates. El sorteo elige a tres para el cartel, y hay 20 tríos posibles:

```
123  124  125  126  134  135  136  145  146  156
234  235  236  245  246  256  345  346  356  456
```

Si el cartel no cambia nada, los 20 son igual de probables. Solo uno cumple la regla: 456. Es 1 de 20, o sea **5 de cada 100**.

Ese es el **valor p** (*p-value*) del cuadro 8: la frecuencia con la que sale un resultado así, o más llamativo, *si el cartel no cambia nada*. A un resultado que cumple la regla lo vamos a llamar **hallazgo**. Si sale solo por el sorteo, es un **hallazgo falso**, un caso de **falso positivo** (*false positive*).

En otras pruebas se cuentan las diferencias a favor de cualquiera de los dos grupos, porque nadie dijo antes cuál importaba. Acá se cuenta un solo lado porque el museo lo eligió **antes** de medir. Si lo hubiera elegido al ver los datos, habría que contar también el trío 123, y el valor p sería de 10 de cada 100.

## Veinte comparaciones

Hacer muchas pruebas y mirar cuáles se destacan trae un problema que se llama **comparaciones múltiples** (*multiple comparisons*). Para verlo, supongamos que los 20 carteles no sirven para nada. Cada cuadro tiene igual 5 de cada 100 de dar un hallazgo.

**¿Cuántos se esperan?** Imaginá 1000 museos que hacen lo mismo. Son 20.000 comparaciones. El 5 % da 1000 hallazgos falsos, uno por museo en promedio:

20 × 0,05 = **1**

**¿En cuántos museos no aparece ninguno?** Un cuadro no da hallazgo en 95 de cada 100 casos. Para que no lo dé ninguno, tiene que pasar 20 veces seguidas. Si las pruebas son **independientes**, es decir, si saber qué dio una no dice nada de las otras, se multiplica:

0,95 × 0,95 × … (20 veces) = 0,358

| Hallazgos falsos | Museos de cada 1000 |
|---|---|
| Ninguno | 358 |
| Uno | 377 |
| Dos | 189 |
| Tres | 60 |
| Cuatro o más | 16 |

Esperar 1 en promedio no quiere decir que salga 1 siempre. En unos 36 de cada 100 museos no aparece ninguno, y en los otros **64 aparece al menos uno**, aunque ningún cartel sirva.

## El 5 % lo eligió el museo

No es una propiedad de los cuadros ni del azar. Sale de la regla. Si el museo también tomara en serio el caso contrario, los tres con cartel que se quedan *menos*, contarían dos tríos: 123 y 456. Serían 10 de cada 100. Se esperarían 2 hallazgos falsos por museo, y solo en unos 12 de cada 100 no aparecería ninguno.

## Qué supone cada número

Los dos números suponen que ningún cartel cambia nada. Pero no se apoyan en lo mismo.

Imaginá que el museo usa a **los mismos 6 visitantes** en los 20 cuadros, con un solo sorteo. Quien mira despacio mira todo despacio. En el caso extremo, el orden de las seis personas es idéntico en todos los cuadros. Entonces, de cada 1000 museos:

- en 50 le toca el cartel a las tres más lentas, y los **20** cuadros dan un hallazgo;
- en 950 no da ninguno.

El promedio sigue siendo 1: 50 × 20 = 1000 hallazgos en 1000 museos. Pero ahora 950 quedan en cero, y no 358.

- **El 1 esperado** vale aunque las comparaciones estén relacionadas.
- **El 36 %** pide que sean independientes.

> **Fuente:** la cuenta de 20 comparaciones con un umbral de 5 % y su 64 % de encontrar algo por azar están en [Statistics Done Wrong, «The p value and the base rate fallacy»](https://www.statisticsdonewrong.com/p-value.html), de Alex Reinhart, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: otro caso, tríos contados, la distribución completa y el caso de los mismos visitantes. El museo y sus números son propios.
