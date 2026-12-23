# Qué hace cada unidad y qué no puede

Las salidas son de Python 3.14.3.

## 1. Unidades a mano

Las filas van en este orden: 0, 0; 0, 1; 1, 0; 1, 1.

| Unidad | Sumas | Salidas | Se enciende |
| --- | --- | --- | --- |
| U | 0, 3, 2, 5 | 0, 0, 0, 1 | con las dos |
| V | 0, 3, 2, 5 | 0, 1, 0, 1 | cuando B vale 1 |
| W | 0, −1, −1, −2 | 1, 1, 1, 0 | siempre, salvo con las dos |

- **Los empates deciden.** En U, B sola suma 3, igual al límite: no enciende. En V pasa lo mismo con A sola, y en W, con las dos.
- **En V, A no cambia ninguna fila.** Sola suma 2 y no pasa. Con B, la suma ya era 3 y pasa igual. Tener un peso distinto de 0 no alcanza para influir en la salida.
- **«A o B»:** por ejemplo, pesos 2 y 5, y límite 1. Sirve cualquier terna con el límite en 0 o más y cada peso mayor que el límite.
- **«B y no A»:** por ejemplo, pesos −1 y 1, y límite 0. Da 0, 1, 0, 0. Vale cualquier otra que dé esas salidas.

No demuestra: que tus pesos sean los mejores. Solo que hacen esa tabla.

## 2. ¿Se puede con una sola?

| Fila | «si A, entonces B» | «las dos o ninguna» |
| --- | --- | --- |
| 0, 0 | 0 > L | 0 > L |
| 0, 1 | b > L | b ≤ L |
| 1, 0 | a ≤ L | a ≤ L |
| 1, 1 | a + b > L | a + b > L |

**«Si A, entonces B» se puede.** Por ejemplo, a = −1, b = 1 y L = −1. Las sumas son 0, 1, −1 y 0, y solo −1 no es mayor que −1. El límite tiene que ser negativo para que la unidad se encienda con todo en 0.

**«Las dos o ninguna» no se puede.** Por la primera condición, L es negativo. Por la tercera, a es menor o igual que L, así que a también es negativo. Sumarle a b un número negativo da menos que b, y b ya era menor o igual que L por la segunda. Entonces a + b es menor que L. La cuarta pide que sea mayor. Chocan con cualquier número.

También vale empezar por b en lugar de a, o sumar condiciones: la primera y la cuarta dan a + b > 2L, y las otras dos, a + b ≤ 2L.

No demuestra: que no haya otra manera de calcular esa tabla. Solo que una unidad con esas dos entradas no puede.

## 3. Buscar con un programa

**Las dos partes:** `unidad(caso, pesos, limite)` y `tabla([a, b], limite) == pedida`.

Con `-3, 3`:

```text
A y B 10
A o B 14
si A, entonces B 14
una o la otra 0
las dos o ninguna 0
```

Con `0, 3`:

```text
A y B 10
A o B 14
si A, entonces B 0
una o la otra 0
las dos o ninguna 0
```

1. Son 7 valores para cada número: 7 × 7 × 7 = 343 combinaciones. Con `0, 3` son 4 × 4 × 4 = 64.
2. Hay diez unidades distintas que hacen «A y B» solo en ese rango. Que tus pesos no coincidan con los de otra persona no dice que alguna esté mal.
3. «Si A, entonces B» pasa de 14 a 0. No quiere decir que sea imposible: en la parte 2 encontraste una unidad. Necesita un límite negativo, y esa búsqueda no los probó.
4. El programa dice que ninguna de las combinaciones que probó sirve. Lo mismo decía de «si A, entonces B» en la segunda corrida, y ahí había solución. Las condiciones dicen más: chocan con cualquier número, también con los que nadie probó.

No demuestra: nada sobre números fuera del rango o con decimales.

## 4. Dos capas y un cambio

La red original da:

```text
[0, 0] [0, 0, 0]
[0, 1] [1, 0, 1]
[1, 0] [1, 0, 1]
[1, 1] [1, 1, 0]
```

| Cambio | Filas que cambian en el medio | Filas que cambian en la salida |
| --- | --- | --- |
| 1. Q en la salida, −2 | ninguna | ninguna |
| 2. P en la salida, 2 | ninguna | 1, 1: se enciende |
| 3. B en P, −1 | 0, 1 y 1, 1: P se apaga | 0, 1: se apaga |
| 4. B en Q, 2 | 0, 1: Q se enciende | 0, 1: se apaga |

1. Solo importa la fila donde Q vale 1. Ahí la suma pasa de 0 a −1, y ninguna de las dos es mayor que 0.
2. En la fila 1, 1 la suma es 2 − 1 = 1. Queda «A o B». En las filas 0, 1 y 1, 0 la suma pasa de 1 a 2 y sigue encendida.
3. Las sumas de P son 0, −1, 1 y 0. En la fila 1, 1 a la salida le llega 0 y 1, y suma −1. Antes sumaba 0. **Cambió el medio en dos filas y la salida en una**: en la 1, 1 ya estaba apagada y siguió apagada.
4. Las sumas de Q son 0, 2, 1 y 3. Q pasa a encenderse con B. En la fila 0, 1 la salida suma 1 − 1 = 0.

**Otra solución.** Por ejemplo, P hace «A y no B» (1, −1, límite 0), Q hace «B y no A» (−1, 1, límite 0) y la salida hace «P o Q» (1, 1, límite 0):

```text
[0, 0] [0, 0, 0]
[0, 1] [0, 1, 1]
[1, 0] [1, 0, 1]
[1, 1] [0, 0, 0]
```

Otra: P hace «al menos una», Q hace «no las dos» (−1, −1, límite −2) y la salida hace «P y Q» (1, 1, límite 1). Vale cualquier red de dos capas que cumpla lo pedido en el medio y dé 0, 1, 1, 0 en la salida.

No demuestra: que haga falta usar justo dos unidades en el medio ni que tu red sea la mejor.

## 5. El informe de las palabras que invierten

No firmaría la recomendación.

| Palabra anterior | A | B | Suma | Salida |
| --- | --- | --- | --- | --- |
| otra | 0 | 0 | 0 | 0 |
| «nunca» | 0 | 1 | 3 | 1 |
| «no» | 1 | 0 | 1 | 1 |

**El triple no se ve en la decisión.** 1 y 3 pasan los dos el límite 0, y la salida es 1 en los dos casos. Con pesos 1 y 1 saldría lo mismo. Un peso solo no dice cuánto influye: hay que mirarlo con el límite y con las filas.

**La segunda razón confunde dos situaciones.** La tabla imposible pide que la salida sea 0 en la fila 1, 1. Acá esa fila no se da: la palabra anterior es una sola y no puede ser «no» y «nunca» a la vez. Quedan tres condiciones, 0 ≤ L, b > L y a > L, y la unidad de hoy las cumple.

**Lo que se puede firmar:** «Con estas señales, la unidad actual decide bien los tres casos posibles. No hace falta una segunda capa para esto».

**Qué queda sin saber:** si «no» y «nunca» son las únicas palabras que invierten, y si mirar solo la anterior alcanza en frases reales. La tabla no lo dice.

**Qué me haría revisar:** que A y B pasen a significar «aparece en algún lugar de la frase». Ahí la fila 1, 1 sí existe. Primero habría que decidir qué se pide en ella. Si se pide 0, hacen falta dos capas; si se pide 1, alcanza con una unidad.

También vale recomendar dos capas si aclarás que es para ese cambio, y no porque la tabla de hoy lo exija.

Los casos y los programas son propios.
