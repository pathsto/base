**Ayuda permitida:** sin ayuda en el primer intento de cada parte, con papel y una calculadora común. En la primera parte, documentación: los dos pasajes que se indican.

# Dos avisos en papel

Antes de cada cuenta, anotá a ojo qué esperás que dé. Conservá los intentos aunque los corrijas. Redondeá a un decimal recién al final, salvo donde se pida otra cosa. Todos los casos son ficticios y sus porcentajes son inventados.

## Las dos palabras, en dos páginas (35 min)

**En Wikipedia.** Abrí [Teorema de Bayes](https://es.wikipedia.org/w/index.php?title=Teorema_de_Bayes&oldid=175677607), sección «Teorema». Debajo de la fórmula hay una lista de tres renglones.

1. Copiá qué expresión es la probabilidad a priori y cuál es la probabilidad a posteriori.
2. Al lado de cada una, poné el número que le corresponde en la cancha de la lectura cuando suena el arco.
3. En la fórmula también está P(B). Decí qué cuenta en la tabla de la cancha y cuánto vale.

La página escribe Aᵢ porque admite más de dos posibilidades. En la cancha hay dos: con bengala y sin bengala.

**En el libro de Poldrack.** Abrí el [capítulo 11](https://statsthinking21.github.io/statsthinking21-core-spanish-site/bayesian-statistics.html) y leé del §11.3.1 al §11.3.5. Salteá el código y las fórmulas. El libro dice «probabilidad previa» y «probabilidad posterior» donde acá decimos a priori y a posteriori. Un aeropuerto pasa una valija tres veces por el mismo aparato y las tres veces avisa. El autor supone que 1 de cada 1.000.000 de pasajeros lleva un explosivo, y que el aparato avisa con 99 de cada 100 valijas con explosivo y con 1 de cada 100 sin explosivo.

4. Escribí cuánto esperás que dé la probabilidad después de los tres avisos.
5. Completá la tabla para 1.000.000 de valijas. Multiplicá por 0,99 en una columna y por 0,01 en la otra. No redondees en el camino. Los decimales son promedios, no pedazos de valija.

| | Con explosivo | Sin explosivo | Con explosivo, de cada 100 marcadas |
|---|---|---|---|
| Antes | 1 | 999.999 | 0,0001 |
| Un aviso | | | |
| Dos avisos | | | |
| Tres avisos | | | |

6. Compará la última fila con el resultado del §11.3.5.
7. Copiá la frase del §11.3.3 donde se decide tratar cada pasada como un intento separado. ¿Qué tendría que pasar con una valija sin explosivo para que esa decisión no valga?
8. Suponé el caso extremo: el aparato responde siempre igual ante la misma valija. ¿Qué probabilidad queda después de tres avisos?

Si una página no abre, seguí con los datos de arriba, que alcanzan para los puntos 3, 4, 5, 7 y 8. En el 7, contestá solo la pregunta. Anotá qué puntos quedaron sin cotejar.

**Para retomar**, guardá la tabla. Al volver, explicá sin mirar por qué la segunda fila arranca donde termina la primera.

## Compras con tarjeta robada (50 min)

Una tienda en línea recibió 20.000 compras. Calcula que 2 de cada 100 se hicieron con una tarjeta robada. El control A avisa cuando la compra se hace lejos de la casa de quien es titular: marca 80 de cada 100 compras robadas y 10 de cada 100 legítimas, casi siempre de gente que está de viaje. La primera tabla ya está hecha.

| | A avisa | A no avisa | Total |
|---|---|---|---|
| Robada | 320 | 80 | 400 |
| Legítima | 1.960 | 17.640 | 19.600 |
| Total | 2.280 | 17.720 | 20.000 |

1. ¿Cuál es la probabilidad a priori de que una compra sea robada y cuál es la probabilidad a posteriori después del aviso de A?
2. El control B avisa cuando el pedido sale de un teléfono o una computadora que esa cuenta nunca usó. Marca 75 de cada 100 compras robadas y 5 de cada 100 legítimas. Actualizá la tabla con las 2.280 compras que marcó A. ¿Qué probabilidad queda si los dos avisan? Escribí qué supusiste y un motivo por el que podría no cumplirse.
3. Con la misma tabla, ¿qué probabilidad queda si A avisa y B no? ¿Quedó por encima o por debajo del 2 % inicial?
4. En lugar de B, la tienda vuelve a pasar el control A sobre las mismas compras, con los mismos datos. Actualizá la tabla.
5. Alguien hace el punto 4 multiplicando por 80 % y por 10 % otra vez. ¿Qué porcentaje le da? Explicá en dos frases por qué ese número no vale.
6. La tasa base no se midió. Puede estar entre 1 % y 4 %. Rehacé las cuentas del punto 1 y del punto 2 en cada punta. Escribí los dos rangos, uno para cada punto, con la aclaración que le harías a la tienda.

Para revisar tus tablas, comprobá que cada fila sume lo que tenía antes del control nuevo. Si no suma, rehacé esa fila antes de seguir.

**Para retomar**, guardá las tablas de los puntos 2 y 4, una al lado de la otra. Al volver, tapá los títulos y decí cuál es cuál.

## La carta de quien instaló los sensores (40 min)

Una editorial guarda libros en depósitos. Cada depósito tiene dos sensores de agua en el piso, de marcas distintas. Quien los instaló mandó esta carta.

> Cada sensor suena en 95 de cada 100 días con una pérdida de agua y en 10 de cada 100 días sin pérdida. Son de dos marcas, así que se controlan entre sí. Hay pérdida 1 de cada 100 días. Si suenan los dos el mismo día, la probabilidad de que haya una pérdida es 47,7 %.

La encargada de los depósitos te pasa el registro. Son 10.000 días de depósito, y cada día alguien revisó el piso.

| | Suenan los dos | Solo el 1 | Solo el 2 | Ninguno | Total |
|---|---|---|---|---|---|
| Con pérdida | 90 | 5 | 5 | 0 | 100 |
| Sin pérdida | 792 | 198 | 198 | 8.712 | 9.900 |

En los días de mucha humedad se junta agua sobre el piso frío, aunque no haya ninguna pérdida.

Escribile a la encargada una opinión de hasta diez renglones. Tiene que poder rehacer cada número que le des. Va a usarla para decidir si pone un segundo sensor como este en otros depósitos, que hoy tienen solo el 1. Decí para qué lo usaría.

**Para retomar**, pasá tus tres partes a la entrega de la práctica. Después de comparar con la resolución, marcá la primera diferencia y rehacé esa cuenta. Si todo coincide, cambiá la fila «Sin pérdida» para que los dos avisos juntos valgan más. Mantené en 9.900 el total y en 990 los días en que suena cada sensor. Decí qué cambiaste y por qué.

> **Fuentes.** Primera parte: [Teorema de Bayes](https://es.wikipedia.org/w/index.php?title=Teorema_de_Bayes&oldid=175677607), de colaboradores de Wikipedia, versión del 5 de octubre de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), y [Statistical Thinking for the 21st Century, §11.3](https://statsthinking21.github.io/statsthinking21-core-spanish-site/bayesian-statistics.html), de Russell A. Poldrack, CC BY-NC 2.0, solo enlace y paráfrasis. El caso extremo, la tienda y los depósitos son propios y ficticios.
