# Cuando no falló ninguno (9 min)

Caso **ficticio**. Un club compró miles de lámparas de emergencia. Sorteó 60, encendió cada una y anduvieron todas: **0 fallas en 60**. ¿Qué puede decir de las demás?

## El bootstrap se queda sin nada que mostrar

Armá la bolsa: 60 papelitos y ninguno marcado. Saques lo que saques, el conteo da 0. Las mil remuestras dan 0, los dos percentiles dan 0 y el intervalo va «del 0 % al 0 %».

Eso no muestra que ninguna lámpara falle. El método solo puede repetir lo que está en la muestra, y en la muestra no hay fallas. Si falla 1 de cada 100, es fácil que en 60 no aparezca.

## Dar vuelta la pregunta

Probemos con distintos porcentajes de falla. Si fallara el 2 %, cada lámpara andaría con probabilidad 0,98. Que anden las 60 tiene probabilidad 0,98 multiplicado por sí mismo 60 veces. Multiplicamos porque suponemos que las pruebas son **independientes**: que una lámpara ande no cambia lo que pasa con otra.

| Si fallara el… | 60 pruebas sin fallas saldrían en… |
|---|---|
| 1 % | 55 de cada 100 muestras |
| 2 % | 30 de cada 100 |
| 5 % | cerca de 5 de cada 100 |
| 10 % | 0,2 de cada 100 |

Con 1 % o 2 %, un resultado como el del club es común. Con 10 %, sería rarísimo. El corte se pone donde ver 0 fallas pasa a ser raro, 5 de cada 100 veces. Acá cae cerca del 5 % de fallas. Que los dos números sean 5 es casualidad: con otra cantidad de pruebas, el corte cae en otro porcentaje.

## La regla del tres

Hay un atajo para encontrar ese corte. Si en *n* pruebas no hubo ninguna falla, el intervalo del 95 % va de 0 a **3 dividido *n***. Se llama **regla del tres** (*rule of three*). No es la «regla de tres» con la que se calculan proporciones.

Para el club, 3 ÷ 60 = 0,05. Se escribe así:

> En 60 lámparas sorteadas no falló ninguna. Con un 95 % de confianza, falla como mucho un 5 % de las que compramos.

El 95 % quiere decir lo mismo que antes: describe al método. Y el 5 % es un tope, no una estimación. No dice que falle el 5 %.

**Es aproximada.** El corte exacto para 60 es 4,9 %. La fuente la considera una buena aproximación cuando *n* es mayor que 30.

**Supone pruebas independientes, todas con la misma probabilidad de falla.** Encender 60 veces la misma lámpara no sirve para hablar de miles: es una sola lámpara. Tampoco sirven 60 lámparas de una caja si las cajas vienen de fábricas distintas.

**Vale para cero casos.** Con una falla o más ya no se usa 3 ÷ *n*.

## Para decidir

El club quiere escribir en el cartel de entrada: «Probamos 60 lámparas y ninguna falló: funcionan todas». Pensá qué le cambiarías y con qué número. Después seguí con el chequeo.

## Para llevarte

- El bootstrap vuelve a muestrear tus datos, devolviendo cada uno, para estimar cuánto puede moverse un porcentaje. No agrega datos ni corrige una muestra mal elegida.
- El 95 % describe al método: con una muestra sorteada y suficientes casos de cada tipo, el intervalo contiene el valor real en cerca de 95 de cada 100 muestras. No es la probabilidad de que el valor esté en el tuyo.
- Con 0 casos, el bootstrap da siempre 0. Con más de 30 pruebas independientes, sorteadas entre todo aquello de lo que querés hablar, usá la regla del tres: el tope es cerca de 3 ÷ *n*.

> **Fuente:** la regla del tres, lo que supone y desde qué *n* es buena están adaptados de [Rule of three (statistics)](https://en.wikipedia.org/w/index.php?title=Rule_of_three_(statistics)&oldid=1322415534), de colaboradores de Wikipedia, en inglés, versión del 16 de noviembre de 2025, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y aplicación a un caso propio. La tabla es propia, con *n* = 60 y redondeada.
