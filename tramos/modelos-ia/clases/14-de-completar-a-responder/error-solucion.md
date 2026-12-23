# Qué cambió y qué parecía que había cambiado

Corregiría **B, E, G e I**.

**A es correcta.** Todo está en una sola línea de texto. La marca avisa que sigue un documento, y el modelo puede usar ese aviso, pero no lo separa del resto.

**B es falsa.** La fila cambió y la elección no: `¿cuánta` tiene 5 y `<asistente>`, 4. **Prueba mínima:** comparar esos dos números. Firmaría: «Después de entrenar, la más probable sigue siendo otra pregunta».

**C es correcta.** La fila suma 5 + 2 + 4 = 11. La proporción de `<asistente>` es 4/11, cerca de 0,364. B y C miran la misma fila con dos maneras de elegir.

**D es correcta.** Cada ejemplo suma 1. Con uno más empatan en 5 y gana `¿cuánta`, que está primero. Con dos, 6 supera a 5.

**E es falsa.** Un borrador sin mayúsculas es una de las salidas posibles. El mismo resultado puede darse si la orden pesaba bastante y esta vez salió otra cosa. No muestra por qué salió ni qué va a pasar con otro correo. **Prueba mínima:** repetir el pedido y cambiar el correo. Un solo borrador en mayúsculas la refuta; que no salga ninguno tampoco la prueba. Firmaría: «Ayer no siguió la orden. Otra vez puede seguirla».

**F es correcta.** El asistente solo escribe borradores. Ese límite no depende de lo que el modelo haga con la orden. E y F hablan del mismo correo: E se apoya en el resultado de ayer y F, en el permiso.

**G es falsa.** La tabla mira solo `<asistente>`, y ahí `poca` tiene 3 y `mucha`, 1. Contesta `poca` a cualquier pregunta. **Prueba mínima:** mirar la fila `<asistente>`. Firmaría: «Para el helecho contesta `poca`, y según su ejemplo está mal».

**H es correcta.** Separa las dos preguntas: qué gustó lo dicen los votos, qué es cierto lo dice la etiqueta.

**I es falsa.** La más votada es la del sol. Ajustar hacia la más votada hace más probable la falsa. **Prueba mínima:** comparar 12 con 8 y ver cuál se premia. Firmaría: «La del sol va a salir más seguido. Antes de ajustar hay que comparar con la etiqueta».

## Qué mirar

B toma un cambio en la fila por un cambio en la salida. G supone que la tabla vio la planta. E saca una regla de un solo resultado. I supone que ajustar con votos lleva hacia lo cierto.

El correo, las tablas y las notas son propios.
