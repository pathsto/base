# Una conversación, un solo texto

En una aplicación de chat ves globos separados: el tuyo de un lado, la respuesta del otro. Al modelo no le llegan globos. Le llega **un solo texto**, de principio a fin, y sigue haciendo una sola cosa: dar una probabilidad a cada token que podría venir después.

En esta clase cada palabra es un token. Es una simplificación: los modelos grandes usan pedazos más chicos.

## Las marcas

Para que se note quién habla, la aplicación agrega **marcas** (*control tokens* en muchos textos). Caso ficticio: el asistente de un club. En la pantalla se ve esto:

| Quién | Qué dice |
| --- | --- |
| El club, una vez y sin mostrarlo | Contestá en una frase. |
| Una persona | ¿A qué hora abre el gimnasio? |

Y el modelo recibe esto:

```text
<sistema> Contestá en una frase. <persona> ¿A qué hora abre el gimnasio? <asistente>
```

Hay tres marcas:

- `<sistema>`: siguen las indicaciones de quien armó la aplicación.
- `<persona>`: sigue lo que escribió quien usa el chat.
- `<asistente>`: sigue la respuesta. La aplicación la deja al final, sin nada detrás, para que lo que se complete sea una respuesta.

Cuando la respuesta termina, el modelo da el token `<fin>` y la aplicación deja de pedirle más. Si la persona vuelve a escribir, se arma otro texto, más largo, con todo lo anterior adentro, mientras entre.

Estas marcas son inventadas. Cada modelo usa las suyas, las que tenía el texto con el que se entrenó. Con otras funciona peor.

## Por qué el modelo sigue las marcas

No hay una regla escrita que diga «después de `<asistente>`, contestá». El modelo vio muchos ejemplos en los que, después de esa marca, venía una respuesta. Sus números se ajustaron con esos ejemplos. Es lo mismo que pasa con cualquier otra palabra: si después de «buenas» casi siempre viene «noches», «noches» recibe una probabilidad alta.

Un modelo que nunca vio esas marcas las recibe como tokens raros. Le falta el entrenamiento, no una instrucción.

## Dos columnas, y una no llega

Tomá el texto de arriba y anotá, para cada parte, quién la escribió:

| Parte del texto | Quién la escribió |
| --- | --- |
| `<sistema>` | la aplicación |
| Contestá en una frase. | el club |
| `<persona>` | la aplicación |
| ¿A qué hora abre el gimnasio? | la persona |
| `<asistente>` | la aplicación |

La segunda columna la sabés vos. El modelo recibe solo la primera, una parte detrás de la otra. Lo único que le queda de «quién lo escribió» son las marcas, y las marcas son parte del mismo texto.

## Cuánto entra

Ese texto tiene un máximo. La **ventana de contexto** (*context window*) es la cantidad máxima de tokens que el modelo puede usar de una vez, contando lo que recibe y lo que escribe. Por eso el programa guarda una **reserva** para la respuesta:

```text
límite del pedido = ventana − reserva
```

Caso ficticio. La ventana es de 50 tokens y la reserva, de 10. El límite es 40. El pedido trae cuatro partes, con sus marcas ya contadas:

| Parte, de la más vieja a la más nueva | Tokens |
| --- | --- |
| Indicaciones del club | 7 |
| Primer mensaje | 12 |
| Respuesta | 15 |
| Pregunta nueva | 9 |
| **Total** | **43** |

43 es menos que 50, y aun así no entra: pasa el límite de 40. Este programa saca mensajes enteros, desde el más viejo, sin tocar las indicaciones. Sin el primer mensaje quedan 31, y eso manda.

**Esa regla la eligió quien hizo el programa.** Otro podría sacar también las indicaciones, cambiar lo viejo por un resumen o avisar que no entra. El modelo no elige qué olvidar: lo que quedó afuera no lo recibió. En la pantalla, mientras tanto, se puede seguir viendo la charla entera.

## Entrar no es lo mismo que usarse

Con lo que sí entró, el modelo calcula cuánto pesa cada parte para elegir lo que sigue. A eso se le dice **atención** (*attention*). La cuenta está en las clases 10 y 12, para profundizar. Acá alcanza con dos ideas:

- Puede usar cualquier parte de lo que entró, la haya escrito quien la haya escrito.
- Que algo esté no asegura que se use.

Entonces, si una respuesta ignora un dato, preguntá en este orden:

1. ¿Estaba en el pedido que se mandó? Se contesta leyendo ese pedido, no la pantalla.
2. Si estaba, ¿por qué no se usó? Eso hay que probarlo.

## Antes de seguir

La persona ahora pega un correo adentro de su mensaje. ¿Qué marca pondrías y qué cambiaría en la segunda columna? Guardá tu respuesta para la lectura que sigue.

> **Fuentes:** que una conversación se convierte en una secuencia de tokens con marcas, que cada modelo usa las suyas y para qué sirve la marca del final adaptan [Plantillas de chat](https://huggingface.co/docs/transformers/es/chat_templating), de Hugging Face, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: resumen con palabras propias. Que algo esté no asegura que se use es una adaptación del resumen y la introducción de Nelson F. Liu y colegas, [Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9/), en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. La atención se cuenta con palabras propias a partir de Dan Jurafsky y James H. Martin, [Speech and Language Processing, capítulo 7](https://web.stanford.edu/~jurafsky/slp3/7.pdf), en inglés. Solo enlace. Las marcas, los casos y las tablas son propios.
