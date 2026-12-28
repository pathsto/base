Seguís a mano un token por un modelo de juguete: qué texto le llega, a qué mira y qué contesta. Después cambiás una palabra para que se muevan los pesos y no la respuesta, y otra para que se mueva la respuesta.

<!-- con-niveles
**Usa clases para profundizar en todo el desafío:** la 10, la 12 y la 13. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases.
-->

- **Ayuda permitida: documentación.** Valen las clases 1 a 13 y una calculadora. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. No hace falta programar, instalar nada ni tener una cuenta.
- **A tu ritmo.** Podés cortar entre un paso y otro, y no hay límite de intentos.

## El caso

Caso ficticio, con números elegidos a mano. En un invernadero, una persona va mandando mensajes con lo que ve. Al final el programa agrega la palabra `ahora`, y el modelo contesta `regar` o `tapar` las plantas. Cada palabra es un token.

Hoy llegaron tres mensajes, en este orden: `granizo helada`, `viento` y `seco granizo`.

**La ventana.** Es de 7 tokens y se reservan 3 para la respuesta. El programa arma el pedido con todos los mensajes, del más viejo al más nuevo, y `ahora` al final. Si no entra, saca **mensajes enteros** desde el más viejo. Nunca saca `ahora`. Los lugares se numeran **después** de recortar.

**El modelo.** Es de la forma del de la clase 12, con otros números. Solo se sigue al último token, `ahora`, que mira a todos los que entraron y a sí mismo.

| Token | Vector |
| --- | --- |
| `seco` | (−2, 0) |
| `helada` | (2, 0) |
| `granizo` | (1, 0) |
| `viento` | (0, 0) |
| `ahora` | (0, 1) |

| Lugar | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Posición | (0, 2) | (0, 2) | (0, −1) | (0, 0) |

El modelo tiene más lugares. Acá van solo los que hacen falta.

| | Query | Key | Value |
| --- | --- | --- | --- |
| Fila 1 | (0, 1) | (1, 0) | (2, 0) |
| Fila 2 | (1, 0) | (1, 0) | (0, 0) |

| Unidad | Pesos | Umbral |
| --- | --- | --- |
| A | 1 y 1 | 2 |
| B | −1 y 2 | 1 |

| Respuesta | Fila (A, B) |
| --- | --- |
| `tapar` | (1, 0) |
| `regar` | (0, 1) |
| `<fin>` | (0, 0) |

**El recorrido**, igual que en la clase 12:

1. A cada token se le suma la posición de su lugar.
2. Con cada tabla se saca la key y el value de todos los tokens, y la query de `ahora`. El primer número del token multiplica la fila 1; el segundo, la fila 2; después se suman las dos filas.
3. Se compara la query con cada key, se pasa a potencias de 2 y se reparte en pesos.
4. Se promedian los values con esos pesos y se suma la entrada de `ahora` (su vector más su posición).
5. Cada unidad da cuánto se pasó de su umbral, y 0 si no lo pasó.
6. Cada respuesta tiene un puntaje. Con potencias de 2 salen las probabilidades, y se elige la más alta.

## Qué tenés que hacer

1. **Qué entra.** Escribí los tokens que recibe el modelo, con su lugar, qué quedó afuera y la cuenta que lo decide. Decí cuántos pares compara la atención con ese texto, si cada token mira a los anteriores y a sí mismo, y cuántos compararía si hubiera entrado todo.
2. **La respuesta.** Hacé el recorrido completo, con todos los números intermedios, hasta las tres probabilidades.
3. **Dos cambios.** Partí del texto que entró y cambiá **una sola palabra** cada vez, por otra de la tabla que no sea `ahora`. `ahora` se queda al final.
   - **Cambio X:** los pesos cambian y la respuesta sigue siendo la misma.
   - **Cambio Y:** la respuesta pasa a ser otra.

   Para cada uno, escribí el recorrido con los números nuevos.
4. **La explicación.** Alguien mira los pesos del paso 2 y dice: «La respuesta sale de la palabra que más pesa». Decí si es así en este caso, con los números de tu recorrido: cuánto pesa cada palabra y cuánto aporta.

## Qué entregás

Un solo texto con cuatro partes, una por paso. Redondeá a 3 decimales recién al final de cada cuenta. Una diferencia de 1 en el último vale. Elevar 2 a un número con decimales se puede hacer en cualquier calculadora con la tecla `xʸ`. Si no la tenés, dejá escrita la potencia: 2 elevado a 1 es 2 y a 2 es 4, así que alcanza para saber cuál es la más alta.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola: trae el recorrido, el resultado de **todos** los cambios posibles y qué hace falta para que cada objetivo quede en «logrado».

1. **Abrila con tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Si el texto que entra no es el que corresponde, cambia todo lo que sigue: corregilo antes de pasar a la otra.
3. **Buscá en tu trabajo el dato que muestra cada objetivo** y comprobalo.
4. **Si uno queda en «todavía no»,** corregí y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno. Lo decidís vos.

Al final de la página hay tres preguntas optativas. Leelas cuando hayas terminado: nombran resultados del desafío. La primera usa el coseno, de la clase 9.

**Para comprobar un dato:**

- **Los pesos:** sumalos. Tienen que dar 1, con el redondeo.
- **Un paso cualquiera:** rehacelo con las tablas de esta página. Empezá por las comparaciones: si están mal, todo lo que sigue también.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje. Si escribiste en papel, pasalas a texto.
- **Por cada objetivo contesta** «logrado» o «todavía no», con un dato concreto de tu trabajo. Si falta algo, nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que corrió algo que no corrió o dar por logrado algo que no lo está. No le creas sin mirar:

- Pedile el número intermedio en el que se apoya. Hacelo también cuando diga «logrado».
- Comprobá lo que diga con la lista de arriba. Si no coincide, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés dónde cortar.** Compará con la ventana menos la reserva, y sacá el mensaje entero. Volvé a la [lectura 2 de la clase 13](../../clases/13-ventana-de-contexto/lectura-2.md).
- **No sabés cómo pasar un token por una tabla.** Volvé a la [lectura 1 de la clase 12](../../clases/12-el-modelo-completo-y-sus-parametros/lectura-1.md) y repetí primero la cuenta de `té`.
- **Una unidad te da negativa.** Entonces da 0. Volvé a la [lectura 2 de la clase 12](../../clases/12-el-modelo-completo-y-sus-parametros/lectura-2.md).
- **No encontrás un cambio.** Mirá qué signo tiene el primer número de la suma en cada respuesta y qué palabras lo empujan para cada lado. Volvé a la [lectura 3 de la clase 10](../../clases/10-atencion-que-mirar-del-contexto/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte 1.

> **Fuente:** el caso, el modelo y las preguntas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
