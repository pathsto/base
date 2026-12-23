# Compará tus cuentas

Las cuentas se rehicieron con un programa, con fracciones exactas. Los porcentajes están redondeados a un decimal.

## Los socios de un club

1. Solo pileta, 54 − 18 = 36. Las dos, 18. Solo gimnasio, 45 − 18 = 27. Ninguna, 120 − 81 = 39. La zona que se cuenta dos veces es la de los 18.
2. 54 + 45 − 18 = 81. P(pileta o gimnasio) = 81 ÷ 120 = **67,5 %**. Por zonas, 36 + 18 + 27 = 81.
3. Exactamente una: 36 + 27 = 63 socios, el **52,5 %**. Ninguna: 39 socios, el **32,5 %**. Fijate que 67,5 % y 32,5 % suman 100 %. El complemento de «al menos una» es «ninguna», no «exactamente una».
4. 36 + 30 = 66 socios, el **55 %**. No hay nada que restar: nadie paga dos cuotas, así que las dos cosas no pueden pasar a la vez.
5. La intersección es la zona de los 18, los que usan las dos cosas. El libro resta esa zona una vez porque la suma la contó dos.

## Nadie coincide

1. Calcula primero la probabilidad de que nadie comparta cumpleaños y después la resta de 1. Deja afuera los años bisiestos y a los gemelos. Supone que los 365 días son igual de probables.
2. Vale cualquier predicción. Sirve para ver cuánto se aleja del cálculo.
3. 12/12 × 11/12 × 10/12 × 9/12 = 0,5729: **57,3 %**. Cada fracción da por hecho que las personas anteriores ya ocuparon meses distintos.
4. 1 − 0,5729 = 0,4271: **42,7 %**. Con cuatro personas todavía es más probable que no coincidan.
5. Con **cinco**. Se multiplica una vez más, por 8/12: 0,3819 de que nadie coincida y 61,8 % de que al menos dos compartan mes.
6. Los meses no tienen la misma cantidad de días. También vale que en muchos lugares nace más gente en unos meses que en otros, o que en el grupo haya mellizos.

El complemento de «al menos dos comparten mes» es «todos nacieron en meses distintos». Si escribiste «nadie nació en mi mes», esa es otra pregunta: compara a todos con una sola persona.

## Tres entregas

1. No falla ninguna: 0,9 × 0,8 × 0,7 = 0,504, o sea, 504 mañanas. Falla al menos una en 1000 − 504 = **496 mañanas, el 49,6 %**.
2. Las ocho puntas:

| 1 | 2 | 3 | Cuenta | Mañanas |
|---|---|---|---|---|
| bien | bien | bien | 0,9 × 0,8 × 0,7 | 504 |
| falla | bien | bien | 0,1 × 0,8 × 0,7 | 56 |
| bien | falla | bien | 0,9 × 0,2 × 0,7 | 126 |
| bien | bien | falla | 0,9 × 0,8 × 0,3 | 216 |
| falla | falla | bien | 0,1 × 0,2 × 0,7 | 14 |
| falla | bien | falla | 0,1 × 0,8 × 0,3 | 24 |
| bien | falla | falla | 0,9 × 0,2 × 0,3 | 54 |
| falla | falla | falla | 0,1 × 0,2 × 0,3 | 6 |

Las ocho suman 1000. Las siete con alguna falla suman 56 + 126 + 216 + 14 + 24 + 54 + 6 = **496**. Da lo mismo que el complemento.

3. Exactamente una: 56 + 126 + 216 = 398. Exactamente dos: 14 + 24 + 54 = 92. Las tres: 6. Si respondiste 398 en el punto 1, dejaste afuera las 98 mañanas con dos o tres fallas.
4. Cada círculo suma lo suyo: 100, 200 y 300.

![Diagrama con tres círculos que se superponen, uno por entrega. Solo en 1, 56. Solo en 2, 126. Solo en 3, 216. En 1 y 2, 14. En 1 y 3, 24. En 2 y 3, 54. En el centro, 6. Fuera de los círculos, 504.](img/tres-conjuntos.svg)

Al sumar 600, las zonas de 14, 24 y 54 entran dos veces y sobran una. La zona de 6 entra tres veces y sobra dos. Entonces, 600 − 92 − 2 × 6 = **496**.

5. La 1 o la 2: 0,1 + 0,2 − 0,1 × 0,2 = 0,28. Con la 3: 0,28 + 0,3 − 0,28 × 0,3 = 0,28 + 0,3 − 0,084 = **0,496**. Da lo mismo. Las dos multiplicaciones suponen independencia. La segunda pide que la 3 no dependa de lo que pasó con las otras dos juntas.

## El mismo camión

1. La 1: 2 + 2 + 4 + 12 = 20, el 10 %. La 2: 6 + 2 + 20 + 12 = 40, el 20 %. La 3: 24 + 4 + 20 + 12 = 60, el 30 %.
2. 1 − 130 ÷ 200 = **35 %**. Sumando las otras siete filas, 2 + 6 + 24 + 2 + 4 + 20 + 12 = 70, y 70 ÷ 200 = **35 %**. Ninguno de los dos supone independencia: las mañanas están contadas.
3. La cuenta de la tercera parte daba 49,6 %. Multiplicar 0,9 × 0,8 × 0,7 no describe estas mañanas: predice unas 101 de 200 sin fallas, y hubo 130. Restar «ninguna» del total sigue valiendo.
4. Entre **30 % y 60 %**. El más bajo: cada mañana que falla la 1 o la 2, también falla la 3. El más alto: cada mañana falla como mucho una, y 10 + 20 + 30 = 60. Valen otras historias, si en ellas las fallas coinciden todo lo posible o no coinciden nunca. Fijate que 35 % queda adentro.
5. Con el registro nuevo falla al menos una en el 35 % de las mañanas. El 49,6 % de antes no está medido: es lo que daría si los tres vehículos fueran independientes. Si lo eran, ahora hay menos mañanas con alguna falla, pero las tres fallan juntas en 12 de 200, el 6 %, contra 0,6 %. Si no lo eran, no se sabe: con 10 %, 20 % y 30 %, antes podía ser cualquier valor entre 30 % y 60 %. Para decir que mejoró hace falta el registro de antes, mañana por mañana. Y qué es mejor depende de qué le cuesta más a la panadería: varias mañanas con un problema o una mañana sin ninguna entrega. Vale cualquier respuesta que use los dos números y diga que los de antes son calculados. También vale contestar que con estos datos no se puede saber si mejoró.
6. Por ejemplo, que el camión sea la **causa** de que fallen juntas: también pudo ser el clima de esas semanas. Tampoco demuestra que las próximas mañanas vayan a ser iguales, ni que antes las entregas fueran de verdad independientes: eso era una suposición.

## Un caso sin preguntas guía

Una versión posible:

> No firmaría la frase. «Al menos uno avisa» es lo contrario de «no avisa ninguno». En las pruebas no avisó ninguno en 35 de 500 aperturas, el 7 %. Entonces, al menos uno avisó en 465 de 500, el **93 %**, y no en el 99 %.
>
> El vendedor multiplicó 0,1 × 0,1. Eso supone que los sensores fallan de manera independiente. Si fuera así, esperaríamos que fallaran los dos en unas 5 aperturas de 500, y fueron 35. Están conectados a la misma central y eso podría explicarlo, pero las pruebas no lo demuestran.
>
> Comprobación: falló al menos uno en 50 + 50 − 35 = 65 aperturas. Avisaron los dos en 500 − 65 = 435. Avisó solo uno en 15 + 15 = 30. Y 435 + 30 = 465.
>
> El 93 % sale de estas pruebas. Supone que las aperturas de todos los días se parecen a las de la prueba.

Lo que no puede faltar: el 93 % o los 465 de 500, que salga de los 35 contados y que la multiplicación pide independencia. La comprobación puede ser otra.

Si te dio 87 %, calculaste que avisan **los dos**: 435 de 500. Si te dio 13 %, calculaste que **falla** al menos uno. Las dos cuentas están bien hechas, pero contestan otra pregunta.

> **Fuente:** resolución propia. El método de la segunda parte está adaptado de [Paradoja del cumpleaños](https://es.wikipedia.org/w/index.php?title=Paradoja_del_cumplea%C3%B1os&oldid=176609898), de colaboradores de Wikipedia, versión del 5 de diciembre de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es).
