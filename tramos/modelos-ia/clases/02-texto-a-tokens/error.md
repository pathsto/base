# Notas sobre un tokenizer

Casos ficticios. Alguien aprendió uniones con el texto `motor rotor`, con las reglas de la clase: empieza por caracteres, vuelve a contar después de cada unión, en un empate gana el par que aparece primero y para cuando ningún par se repite. Después usó las tres primeras uniones, en orden, con otros textos.

El cuaderno tiene **cuatro notas equivocadas**.

- **J.** En la primera cuenta empatan tres pares con 2: `o`+`t`, `t`+`o` y `o`+`r`. Gana `o`+`t` porque es el que aparece primero en el texto.
- **K.** La segunda unión es `o`+`r`, porque ya tenía 2 en la primera cuenta.
- **L.** Después de tres uniones, `motor rotor` queda en 5 tokens, y uno de ellos es el espacio.
- **M.** `moto` no estaba en el texto con que se aprendió, y aun así se puede partir en 2 tokens.
- **N.** Si se aplican las mismas tres uniones en el orden inverso, `motor` queda en los mismos 2 tokens.
- **O.** `MOTOR`, todo en mayúsculas, ocupa 5 tokens, aunque `motor` ocupa 2.
- **P.** Al pegar los tokens de `¡Otro  motor, che!`, que tiene dos espacios juntos, una mayúscula y signos que no estaban en la muestra, vuelve exactamente el mismo texto.
- **Q.** Si se piden diez uniones en lugar de tres, el programa une hasta que `motor rotor` es un solo token.
- **R.** En `ooooo`, el par `o`+`o` se cuenta 4 veces, y al unirlo una vez quedan 3 pedazos.
- **S.** Con uniones de otra muestra, una frase en castellano usó 19 tokens y su traducción, 8. Tienen 20 caracteres cada una, así que el castellano necesita más tokens que el inglés.

Anotá tu veredicto para cada nota **antes** de hacer las cuentas. Después resolvelas a mano. Si completaste el programa de la práctica, podés usarlo para comprobar. Si no, alcanza con el papel.

Para cada error, citá la cuenta, los pedazos o el caso que lo refuta y escribí una nota que sí firmarías. Para cada acierto, señalá qué lo respalda. Guardá tu dictamen antes de abrir la solución.

El texto y las notas son propios.
