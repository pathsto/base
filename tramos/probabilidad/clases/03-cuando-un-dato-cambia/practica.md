# ¿Cuál es el total? (160 min)

**Ayuda permitida: documentación.** Podés usar calculadora común y el capítulo que se indica en la parte 1. Las cuentas y las decisiones son sin ayuda, y las partes 2, 3 y 4 se hacen sin volver a las lecturas en el primer intento.

Necesitás papel y diez papelitos iguales. En cada cuenta escribí primero la fracción, después el porcentaje con un decimal. Si te da una diferencia de una unidad en ese último decimal, está bien: es el redondeo.

Son 160 minutos en cuatro partes. Podés cortar al terminar cualquiera y retomar otro día con tus anotaciones.

## 1. El juicio del libro (35 min)

Abrí el capítulo 13 de *Introducción a la ciencia de datos*, de Rafael Irizarry, y leé de §13.3 a §13.5.2: [en castellano](https://rafalab.dfci.harvard.edu/dslibro/probabilidad.html) o [en inglés](https://rafalab.dfci.harvard.edu/dsbook/probability.html). El código en R se puede saltear. El libro escribe Pr donde acá escribimos P.

Su ejemplo del juicio es imaginado, y se parece al caso real de la lectura.

1. En §13.3, el libro calcula la probabilidad de que la segunda carta sea una K cuando la primera ya fue una K. ¿Qué cambió en el total y qué cambió en la parte?
2. En el ejemplo del juicio (§13.5.2), copiá la cuenta exacta donde se supone independencia. Escribí con tus palabras qué habría que saber de los hombres con barba para poder hacerla.
3. Pensá en 1000 hombres con los números del libro. Antes de calcular, anotá cuántos esperás que tengan barba y bigote. Después armá la tabla de dos entradas, con las cuatro celdas y los totales, usando la condicional que da el libro.
4. Con tu tabla, calculá P(barba | bigote). El libro da la otra condicional; esta no la da.
5. El libro llama «correcto» a su segundo resultado. ¿De qué número depende y de dónde sale ese número?

**Si la página no abre,** trabajá con este resumen. *Cartas:* en un mazo de 52 hay 4 K; sale una K y no se devuelve. *Juicio:* un experto dice que 1 de cada 10 hombres tiene barba y 1 de cada 5 tiene bigote, multiplica y obtiene 0,02. El libro propone imaginar que, de los hombres con barba, el 95 % tiene también bigote, y rehace la cuenta. Anotá que usaste el resumen.

**Para retomar:** guardá la tabla de los 1000 hombres.

## 2. Lluvia y ausencias (50 min)

Datos **ficticios**. Un taller anotó durante ocho semanas, de lunes a viernes, si llovió (L) o estuvo seco (S), y cuántas personas faltaron. «L 4» quiere decir: llovió y faltaron 4.

| Semana | Lunes | Martes | Miércoles | Jueves | Viernes |
|---|---|---|---|---|---|
| 1 | S 2 | L 4 | L 2 | S 1 | S 4 |
| 2 | S 4 | S 2 | S 3 | S 1 | L 5 |
| 3 | S 5 | S 2 | S 1 | L 3 | S 3 |
| 4 | S 3 | L 4 | S 3 | S 1 | L 6 |
| 5 | S 1 | S 0 | S 2 | S 0 | L 1 |
| 6 | S 0 | S 2 | S 3 | S 1 | S 0 |
| 7 | L 0 | S 1 | S 0 | L 3 | S 1 |
| 8 | L 2 | S 0 | S 2 | S 6 | S 1 |

A es «faltaron **3 o más**» y B es «llovió». El caso es el día, no la persona.

1. Antes de contar, anotá qué esperás que sea más grande: P(A | B) o P(B | A).
2. Contá con palitos y armá la tabla de dos entradas. Los totales tienen que sumar 40 por filas y por columnas. Si no suman, volvé a contar semana por semana: cada una tiene cinco días.
3. Calculá P(A), P(B), P(A | B), P(B | A) y P(A y B). Al lado de cada una escribí una frase que empiece con «de los … días».
4. Explicá en dos renglones por qué P(A | B) y P(B | A) son distintas, si usan los mismos días. Nombrá los dos totales.
5. Llegá a P(A y B) multiplicando, por los dos caminos. Comprobá los dos con la celda de la tabla.
6. Ahora multiplicá P(A) × P(B) directamente. ¿Cuántos días de 40 anuncia? ¿Cuántos hay? ¿Qué supuesto falló?
7. Alguien elige al azar uno de los 40 días y te dice solo que faltaron 3 o más personas. ¿Apostarías a que llovió? Respondé con una fracción.

**Para retomar:** guardá la tabla con sus totales.

## 3. Papelitos que recuerdan y papelitos que no (35 min)

Marcá cuatro papelitos con R y seis con A. Doblalos igual y mezclalos. Vas a sacar dos, **sin devolver** el primero.

1. Hay 10 × 9 = 90 formas de sacar dos en orden, todas igual de probables si mezclaste bien. ¿En cuántas el primero es R? ¿En cuántas los dos son R? Calculá P(segundo R | primero R).
2. Calculá también P(segundo R | primero A). ¿El primer papelito cambia lo que esperás del segundo?
3. Hacelo de verdad: sacá dos, anotá el par en orden (por ejemplo, RA), devolvé los dos, mezclá y repetí hasta tener **20 pares**. Antes de empezar, anotá cuántos pares esperás que empiecen con R.
4. Separá tus pares en dos montones: los que empiezan con R y los que empiezan con A. ¿Con cuál se responde P(segundo R | primero R)? Contá en ese montón. ¿Cuántos pares te quedaron como total?
5. Compará con el resultado de la 1. ¿Tu tanda alcanza para saber cuál es la probabilidad exacta?
6. Sin sacar más papelitos: ¿qué cambiaría si devolvieras el primero antes de sacar el segundo? ¿En cuál de los dos juegos podés multiplicar 4/10 × 4/10 para «los dos son R»?

Si no tenés papelitos, sirven diez cosas que no se distingan al tacto, como botones o porotos con una marca. Si no podés hacer el sorteo, usá esta tanda, sorteada con un programa: RA AA RR AA AA AA RR AR RA RA RA AR AA AA AA RA RA AA AA RA. Si ningún par empezó con R, sacá cinco pares más: sin casos no hay total.

**Para retomar:** guardá los 20 pares.

## 4. La tienda y los cambios (40 min)

Caso **ficticio**. Una tienda en línea registró 500 pedidos de la temporada pasada:

- 100 se pidieron envueltos para regalo.
- 150 fueron por envío exprés.
- 60 terminaron en un cambio de producto. De esos 60, 27 eran para regalo y 18 habían ido por envío exprés.

El equipo prepara la próxima temporada y te hace cuatro consultas:

- (i) «Por cada 100 pedidos para regalo que entren, ¿cuántos cambios preparamos?»
- (ii) «Cuando alguien llega al mostrador a hacer un cambio, ¿qué tan seguido vamos a necesitar el comprobante de regalo?»
- (iii) «Un compañero estimó los pedidos que son para regalo y además se cambian: 20 % por 12 % da 2,4 %, unos 12 de cada 500. ¿Lo usamos?»
- (iv) «Si vemos que un pedido salió por exprés, ¿ajustamos la chance de que termine en un cambio?»

Escribí una respuesta para cada una, que alguien pueda seguir sin conocer la notación. Cada respuesta lleva la fracción con su total, y qué estás suponiendo para usar números de la temporada pasada en la próxima. Al final, inventá una pregunta sobre esos 500 pedidos que los datos **no** permitan contestar y decí qué número falta.

Antes de abrir la resolución, anotá de qué respuesta estás menos seguro o segura y por qué. En el sitio, pegá tu tabla de la parte 2, tus 20 pares con la cuenta y las cuatro respuestas.

> **Fuente:** la parte 1 remite a Rafael A. Irizarry, [Introducción a la ciencia de datos, cap. 13](https://rafalab.dfci.harvard.edu/dslibro/probabilidad.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es): solo se enlaza y se resume con palabras propias. Las partes 2, 3 y 4 son propias, con datos ficticios.
