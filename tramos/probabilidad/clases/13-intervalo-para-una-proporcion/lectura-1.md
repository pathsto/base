# Volver a muestrear tus propios datos (10 min)

Caso **ficticio**. Una tienda en línea entregó miles de pedidos el mes pasado. Para saber cuántos llegaron tarde, sorteó 50 y preguntó por cada uno. Habían llegado tarde 9: el **18 %**. Esa parte del total, 9 de 50, se llama **proporción** (*proportion*).

El 18 % es de esos 50 pedidos. A la tienda le interesa el porcentaje de **todos** los pedidos del mes, y ese no lo conoce. Si hubiera sorteado otros 50, podría haber encontrado 6 o 12. Necesita una idea de cuánto puede moverse el número.

Lo ideal sería sortear 50 pedidos muchas veces y mirar cuánto cambia el resultado. Eso cuesta caro, y con esa plata convendría sortear más pedidos de una sola vez. El **bootstrap** hace otra cosa: vuelve a muestrear los datos que ya tenés.

## Una bolsa con los 50 datos

1. Poné en una bolsa 50 papelitos, uno por pedido. Marcá los 9 que llegaron tarde.
2. Sacá uno, anotá si está marcado, **devolvelo** y mezclá.
3. Repetí hasta tener 50 anotaciones. Eso es una **remuestra**: tiene el mismo tamaño que la muestra.
4. Contá cuántos marcados salieron.
5. Hacé muchas remuestras.

¿Por qué hay que devolver cada papelito? Si sacás los 50 sin devolver ninguno, terminás con la bolsa vacía y siempre contás 9 marcados. Al devolverlos, algunos salen dos o tres veces y otros no salen, así que el conteo cambia.

Un programa escrito para esta clase hizo 1000 remuestras. Las primeras diez tuvieron estos pedidos tarde:

9, 7, 5, 10, 10, 8, 6, 15, 11, 10

## De mil remuestras a un intervalo

Estas son las 1000, ordenadas por cantidad de pedidos tarde:

| Pedidos tarde en la remuestra | Cuántas remuestras |
|---|---|
| 3 o menos | 12 |
| 4 | 23 |
| de 5 a 14 | 933 |
| 15 | 18 |
| 16 o más | 14 |

Queremos quedarnos con el 95 % del medio. Sobra un 5 %, que se reparte en partes iguales: 2,5 % de cada punta. De 1000 remuestras, son **las 25 más bajas y las 25 más altas**.

- **Abajo:** 12 remuestras dan 3 o menos, y con las 23 que dan 4 llegamos a 35. Las 25 que sacamos terminan entre las que dan 4. La primera que queda da **4**.
- **Arriba:** 14 dan 16 o más, y con las 18 que dan 15 llegamos a 32. La última que queda da **15**.

4 de 50 es 8 % y 15 de 50 es 30 %. El **intervalo de confianza del 95 %** (*95% confidence interval*) va **del 8 % al 30 %**.

Esos dos cortes se llaman **percentil 2,5** y **percentil 97,5**. El percentil 2,5 es el valor que deja por debajo cerca del 2,5 % de los datos ordenados. La hoja de cálculo los busca con una función.

## Qué supone

El método trata a la muestra como si fuera una copia en chico de todos los pedidos. Es razonable cuando la muestra salió por sorteo y no es muy chica. Si los 50 fueran todos del mismo barrio, las remuestras repetirían ese barrio mil veces y el intervalo no avisaría nada.

Hacer 10.000 remuestras tampoco agrega información sobre los pedidos: los datos siguen siendo 50. Solo hace más estables los dos cortes. Con cuatro veces más pedidos sorteados, en cambio, el intervalo mediría cerca de la mitad, como la dispersión de las medias en la clase 12.

> **Fuente:** el método de la bolsa y los percentiles está adaptado de [Introduction to Modern Statistics, §§12.1 y 12.3](https://openintro-ims.netlify.app/foundations-bootstrapping), de Mine Çetinkaya-Rundel y Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen en castellano, caso y números propios. Que el método falla más con muestras chicas lo dice también [Poldrack, §8.5](https://statsthinking21.github.io/statsthinking21-core-spanish-site/resampling-and-simulation.html), CC BY-NC 2.0, solo enlace.
