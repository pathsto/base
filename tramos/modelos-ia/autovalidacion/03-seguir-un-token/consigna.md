# Desafío 3 · Seguir un token por la atención, las capas y la ventana de contexto

Cubre las clases 9 a 13 y se resuelve con lo visto hasta la 13.

**Usa clases para profundizar en todo el desafío:** la 10, la 12 y la 13. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases. Es para practicar y no frena nada.

Vas a seguir a mano un token por un modelo de juguete: qué texto le llega, a qué mira y qué contesta. Después cambiás una palabra para que se muevan los pesos y no la respuesta, y otra para que se mueva la respuesta. Lo validás con un agente o con la página para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las clases 1 a 13 y una calculadora. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. No hace falta programar, instalar nada ni tener una cuenta.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar entre un paso y otro, y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 14 o con otro tramo aunque no lo hayas terminado.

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

## Qué tenés que lograr

1. **Está claro qué recibe el modelo.** El límite, los tokens con su lugar, lo que quedó afuera y las dos cantidades de pares.
2. **El recorrido está completo y bien.** Comparaciones, pesos, suma, unidades, puntajes, probabilidades y la respuesta.
3. **Los dos cambios hacen lo que se pide**, con el recorrido de cada uno.
4. **La explicación separa peso y aporte**, con los números del recorrido.

## Qué entregás

Un solo texto con cuatro partes, una por paso. Redondeá a 3 decimales recién al final de cada cuenta. Una diferencia de 1 en el último vale. Elevar 2 a un número con decimales se puede hacer en cualquier calculadora con la tecla `xʸ`. Si no la tenés, dejá escrita la potencia: 2 elevado a 1 es 2 y a 2 es 4, así que alcanza para saber cuál es la más alta.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá el tuyo, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con un dato concreto de tu trabajo. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar todo.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que corrió algo que no corrió o aprobar de más. No le creas sin mirar:

- Pedile el número intermedio en el que se apoya. Hacelo también cuando diga «logrado».
- **Los pesos** los comprobás sumándolos: tienen que dar 1.
- **Un paso cualquiera** lo comprobás con las tablas de esta página. Empezá por las comparaciones: si están mal, todo lo demás también.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae el recorrido y el resultado de **todos** los cambios posibles. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre este mismo modelo. Una vuelve a la clase 9, que en el recorrido no aparece. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción. Dejalas para después de resolver.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **todos los objetivos quedan en «logrado»** y comprobaste un dato de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No sabés dónde cortar.** Compará con la ventana menos la reserva, y sacá el mensaje entero. Volvé a la [lectura 2 de la clase 13](../../clases/13-ventana-de-contexto/lectura-2.md).
- **No sabés cómo pasar un token por una tabla.** Volvé a la [lectura 1 de la clase 12](../../clases/12-el-modelo-completo-y-sus-parametros/lectura-1.md) y repetí primero la cuenta de `té`.
- **Una unidad te da negativa.** Entonces da 0. Volvé a la [lectura 2 de la clase 12](../../clases/12-el-modelo-completo-y-sus-parametros/lectura-2.md).
- **No encontrás un cambio.** Mirá qué signo tiene el primer número de la suma en cada respuesta y qué palabras lo empujan para cada lado. Volvé a la [lectura 3 de la clase 10](../../clases/10-atencion-que-mirar-del-contexto/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, el modelo y las preguntas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
