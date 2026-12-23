# Pedir más y qué se pierde (8 min)

El museo **ficticio** de los 20 cuadros quiere una regla que no le dé un hallazgo falso en 64 de cada 100 tandas. La forma más simple es repartir el 5 % entre todas las comparaciones:

5 % ÷ 20 = **0,25 %**, o sea 1 de cada 400

Un cuadro cuenta como hallazgo solo si su valor p es de 0,25 de cada 100 o menos. Se llama **corrección de Bonferroni** (*Bonferroni correction*).

## Por qué alcanza

Si ningún cartel cambia nada, cada cuadro tiene como mucho 0,25 de cada 100 de dar un hallazgo falso. «Al menos uno» no puede pasar de la suma: 20 × 0,25 = 5 de cada 100. La suma es un techo aunque las comparaciones no sean independientes, así que la corrección también sirve si los visitantes son los mismos.

También se puede hacer al revés: multiplicar cada valor p por la cantidad de comparaciones y usar el 5 de siempre. Un 4 entre 12 rutinas pasa a 48.

Hay que contar **todas** las comparaciones que se podían elegir, también las que dieron algo aburrido. Dividir solo por las que parecían prometer es elegir después de mirar.

## Qué se pierde

Al pedir más prueba se escapan más cambios que sí funcionan.

**En el museo, se escapan todos.** Con 6 visitantes por cuadro y un solo lado, el valor p más chico posible es 1 de 20; con los dos lados, 2 de 20. Nunca llega a 1 de 400, por bueno que sea el cartel. Con 12 visitantes, 6 y 6, hay 924 repartos y el más chico es 1 de 924, o 2 de 924 con los dos lados: ahí sí se puede.

**En pruebas más grandes, se escapan muchos.** Supongamos un cambio que sirve de verdad: con él responden 60 de cada 100 personas y sin él, 40. Un programa calculó en cuántas pruebas de 200 personas, 100 y 100, se nota:

| Regla | Se nota en | Se escapa en |
|---|---|---|
| Valor p de 5 % o menos | 79 de cada 100 pruebas | 21 |
| Valor p de 0,25 % o menos | 36 de cada 100 pruebas | 64 |

Bajar el umbral cambia un error por otro: menos hallazgos falsos y más hallazgos perdidos. Para bajar los dos a la vez hacen falta más personas.

## Qué conviene

Depende de lo que cuesta cada error, y se decide **antes** de mirar.

- Si actuar es caro o difícil de deshacer, corregí o repetí la prueba antes de decidir.
- Si solo buscás ideas para probar después, podés no corregir. Entonces decí cuántas miraste y llamalas **pistas**.

En los dos casos se informa cuántas comparaciones hubo. Corregir no reemplaza contarlo. Tampoco arregla lo demás: un hallazgo que pasa la corrección puede ser una diferencia chica, o venir de grupos que no se sortearon.

## Para decidir

Caso **ficticio**. Una app de colectivos probó 30 textos nuevos para sus avisos, cada uno contra el de siempre y con un sorteo aparte. El mejor dio un valor p de 1 de cada 100. Hay dos propuestas: cambiar ese texto en la app, que es gratis y se deshace en un minuto, o imprimirlo en 4000 paradas. Decidí qué harías con cada una y con qué número. Después seguí con el chequeo.

## Para llevarte

- Con 20 comparaciones sin nada que encontrar y un 5 % cada una, se espera 1 hallazgo falso en promedio. Si son independientes, en unas 36 de cada 100 tandas no aparece ninguno.
- El 5 % sale de la regla que alguien eligió. Con otra regla cambian los dos números.
- Un informe tiene que decir cuántas comparaciones se hicieron o se podían elegir. Elegir después de mirar cuenta como haberlas hecho todas.
- Dividir el umbral por la cantidad de comparaciones reduce los hallazgos falsos y hace que se escapen más cambios que sirven. Lo que quedó como pista se prueba con datos nuevos.

> **Fuente:** la corrección y lo que se pierde al usarla están en [Statistics Done Wrong, «The p value and the base rate fallacy»](https://www.statisticsdonewrong.com/p-value.html), de Alex Reinhart, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), y en [Statistical Thinking for the 21st Century, §9.4](https://statsthinking21.github.io/statsthinking21-core-spanish-site/hypothesis-testing.html), de Russell A. Poldrack, CC BY-NC 2.0, solo enlace. Cambios: otros casos, el techo de la suma y las cuentas de lo que se escapa, hechas con un programa propio.
