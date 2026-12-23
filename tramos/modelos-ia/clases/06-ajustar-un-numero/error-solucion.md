# Qué decía cada nota

Caso ficticio. Corregiría **B, D y E**.

**A es correcta.** 2,054 → 1,248 → 1,000. Desde 0,5, los vecinos son 0,3, que da 1,004, y 0,7, que da 1,248. Ninguno baja de 1,000.

**B es falsa.** La tabla da 1,004 en 0,3 y 1,000 en 0,5. El valle no es simétrico: hacia el 0 sube más rápido que hacia el 1, porque el fondo está más cerca del 0. La prueba más corta es leer esas dos columnas. Firmaría: «Están a la misma distancia de 0,4 y 0,5 da un poco menos». Por eso, el lugar con menos sorpresa entre los que se probaron no siempre es el que está más cerca de la proporción.

**C es correcta.** 0,979 y 0,978 son mayores que 0,971. Como hay un solo valle, el fondo está entre 0,35 y 0,45. C no dice que esté justo en 0,4: eso se sabe por la cuenta de 2 de 5.

**D es falsa.** 0,971 es el fondo del valle para esta fila. Hay casos de los dos tipos, y ningún p les da poca sorpresa a los dos a la vez: lo que baja uno, sube el otro. La prueba más corta es correr `ajustar(0.4, 0.01, 2, 3)`: da `[0.4, 0]`. Con un paso más chico tampoco se mueve, y como hay un solo valle, no hay otro lugar más bajo lejos de ahí. (Redondeados a tres decimales, 0,39, 0,40 y 0,41 dan 0,971: la diferencia aparece en el cuarto). Firmaría: «0,971 es lo mínimo que puede dar un solo número con estos cinco casos. Se acercaría a 0 solo si siguiera siempre lo mismo».

**E es falsa.** `sigue` empieza en `True`, así que el cuerpo se cumple una vez. En esa vuelta se miden 0,6 y 0,2, ninguno mejora, `mejor` queda igual a p y `sigue` pasa a `False`. La prueba más corta es poner un `print("vuelta")` como primera línea del cuerpo: sale una vez. Firmaría: «Hubo una vuelta y ningún movimiento». Contar movimientos no es contar vueltas: siempre hay una más, la que comprueba que hay que frenar.

**F es correcta.** Desde 0,95, el vecino de arriba es 1 y queda afuera, y 0,90 da más. Se parece a D porque habla de acercarse a un borde. Acá los cinco casos tiran para el mismo lado y la sorpresa sí baja hacia 0 a medida que p sube.

**G es correcta.** El primer vecino es 0,9 + 0,2 = 1,1. A «cerca» le toca 1 − 1,1, que es negativo, y `math.log2` no acepta ni 0 ni negativos.

**H es correcta.** Los dos vecinos se comparan con el mejor que se encontró hasta ahí. En cada vuelta de esta corrida hay a lo sumo un vecino que mejora, así que el orden no cambia cuál gana.

## Qué mirar

Las tres notas falsas parten de algo cierto: la distancia es la misma, la sorpresa no llegó a 0 y hubo 0 movimientos. El salto está en lo que concluyen. Antes de aceptar una conclusión, buscá el valor que tendría que cumplirse y medilo.

Los datos y las notas son propios.
