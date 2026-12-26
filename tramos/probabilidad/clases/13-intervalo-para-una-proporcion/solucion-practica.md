# Para comparar tus intervalos

## 1. Remuestras a mano

El método supone que la muestra se parece a todos los viajes del mes. Es más arriesgado cuando la muestra es chica.

Las del programa dan **A: 17, B: 9, C: 13 y D: 12**. Las tuyas pueden ser otras. Con esta bolsa, unas 98 de cada 100 remuestras caen entre 6 y 18. Un conteo fuera de ese rango es raro, pero vale: revisá que hayas hecho 40 extracciones y contado del 1 al 12, y dejalo como está.

En la A, el 4 sale cinco veces y el 1 no sale. Si no devolvieras los papelitos, después de 40 extracciones habrían salido todos y el conteo sería siempre 12.

## 2. Mil remuestras en la hoja

Con los 1000 conteos de la tabla:

- **Abajo:** 1 + 5 + 19 = 25 remuestras dan 6 o menos. Son justo las 25 que se sacan. La primera que queda da **7**.
- **Arriba:** 6 + 9 = 15 dan 19 o más, y con las 16 que dan 18 llegamos a 31. La última que queda da **18**.

7 ÷ 40 = 17,5 % y 18 ÷ 40 = 45 %. El intervalo del 95 % va **del 17,5 % al 45 %**.

Con esos mismos conteos, la función PERCENTIL da 6,975 y 18. Cuando el corte cae entre dos valores, calcula un número intermedio. Por eso se redondea, y queda 7.

En tu hoja los extremos pueden cambiar un poco, porque tus remuestras son otras. Repetimos las 1000 remuestras 2000 veces: abajo salió siempre 6 o 7, y arriba casi siempre 17 o 18, y pocas veces 19. Vale cualquier intervalo que empiece en 15 % o 17,5 % y termine en 42,5 %, 45 % o 47,5 %.

Si predijiste un intervalo mucho más angosto, no sos la única persona: 40 viajes dicen menos de lo que parece.

## 3. Qué afirma y qué no

1. Una versión posible: «Con un 95 % de confianza, entre el 17,5 % y el 45 % de los viajes del mes llegó tarde. El 95 % quiere decir que el método da un intervalo que contiene el valor real en cerca de 95 de cada 100 muestras sorteadas así». Tienen que estar los dos extremos, que se habla de **todos** los viajes del mes y que el 95 % es del método.
2. No lo contradice: 25 % está dentro del intervalo. Tampoco lo confirma, porque también están adentro 20 % y 40 %.
3. Que esta muestra apunta en contra: 50 % queda fuera del intervalo. No es una prueba, porque cerca de 5 de cada 100 intervalos no contienen el valor real.
4. La respuesta pasa a hablar solo de los viajes de la mañana. De los de la tarde y la noche no hay datos. Con 10.000 remuestras se repiten los mismos 40 viajes, así que no se arregla: hay que sortear entre todos.
5. La segunda lectura corrige la frase que dice que el valor real tiene un 95 % de probabilidad de estar entre dos números, porque ese valor no cambia. Si hiciste la optativa, es lo que Irizarry llama incorrecto. Si escribiste «hay un 95 % de probabilidad de que el valor esté entre 17,5 % y 45 %», es esa frase. «Con un 95 % de confianza» es la forma usual, siempre que quede dicho que el 95 % es del método.

## 4. Cero de cuarenta

1. De 0 % a 0 %.
2. Toda la columna A da 0.
3. Con B1 en 0, la fórmula pregunta si un número del 1 al 40 es 0 o menos, y nunca lo es. En la bolsa pasa lo mismo: sin papelitos marcados, no se puede sacar uno marcado.
4. 0,98 multiplicado por sí mismo 40 veces da cerca de 0,446. Si fallara el 2 %, en unas **45 de cada 100** muestras de 40 no se vería ninguna falla. Ver cero no permite descartar ese 2 %.
5. 3 ÷ 40 = 0,075: de 0 % a **7,5 %**. Si fallara el 7,5 %, cada lectora andaría con probabilidad 0,925, y 0,925 multiplicado por sí mismo 40 veces da cerca de 0,044: unas 4 de cada 100 muestras. El corte exacto, donde daría 5 de cada 100, es 7,2 %. La regla es aproximada y acá queda un poco más alta.
6. Una versión posible: «En 40 lectoras sorteadas no falló ninguna. Con un 95 % de confianza, falla como mucho cerca del 7,5 % de las lectoras de la ciudad. Supone que todas tenían la misma probabilidad de fallar y que una falla no cambia la probabilidad de otra». Si las 40 dependieran de una misma conexión, por ejemplo, no serían independientes.

El 7,5 % es un tope. «Falla el 7,5 %» no se sigue de estos datos.

## 5. Tres informes nuevos

**A. No pondría ese intervalo.** Es angosto porque contestaron 2000, pero contestó quien quiso. Si quienes están conformes contestan más, el porcentaje queda alto, y ninguna cantidad de remuestras lo muestra. Se puede afirmar que el 65 % de quienes contestaron está conforme. Pediría cuántas personas usan la app y una encuesta a un grupo sorteado, insistiendo con quienes no contestan.

**B. No pondría ese intervalo.** La cuenta 3 ÷ 90 está bien hecha, pero las 90 pruebas son del mismo calefactor. Hablan de cómo arranca ese, no de los otros 499. Pediría encender una vez cada uno de muchos calefactores sorteados. Si querés hablar solo de ese aparato, 3,3 % puede servir si un arranque no cambia el siguiente, y en una sola tarde eso es dudoso.

**C. Valen dos respuestas: ponerlo con un aviso o no publicarlo todavía.** Las cajas salieron por sorteo y no hay cero casos, así que la regla del tres no va. Pero hay una sola caja con algo roto, y con tan pocos casos el método puede acertar bastante menos de 95 de cada 100 veces. Los dos extremos lo muestran. Abajo, 0 % no puede ser, porque ya apareció una. Arriba, 6 % no es un tope firme: si tuviera algo roto el 8 % de las cajas, en unas 8 de cada 100 muestras de 50 aparecería una o ninguna. En los dos casos pediría lo mismo: sortear más cajas. Publicarlo sin aviso no alcanza.

**No puede faltar:** en A, quién contestó; en B, que se probó un solo calefactor; en C, que hay un solo caso. Si elegiste el informe A como el más firme porque tiene más datos, es el error que buscaba esta parte.

> **Fuente:** todos los conteos salen de programas propios. Los porcentajes de «cada 100» están redondeados al entero.
