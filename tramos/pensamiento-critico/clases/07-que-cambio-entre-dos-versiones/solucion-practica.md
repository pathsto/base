# Una resolución para comparar

Tus palabras pueden ser otras. Tienen que coincidir las horas, la versión de donde sale cada una y las razones.

## 1. Las horas de la noticia

En junio, el Este de Estados Unidos usa la hora de verano: cuatro horas menos que UTC. Para pasar de ET a UTC se suman cuatro.

| En la noticia | En UTC |
|---|---|
| Los avisos de problemas empezaron cerca de las 2:30AM ET | Cerca de las 06:30 |
| La empresa informó que lo resolvió a las 4:06AM ET | 08:06 |
| Actualización de las 4:36AM ET | 08:36 |

Si sumaste cinco, el comienzo te quedó a las 07:30. A esa hora, según la página de estado, ya había un arreglo aplicado. Una diferencia así, de una hora justa en todas las filas, es una señal para revisar la conversión.

## 2. La comparación

| Noticia, en UTC | Mi tabla | ¿Mismo hecho? | Resultado |
|---|---|---|---|
| Cerca de las 06:30, empiezan los avisos de problemas | 06:27, empieza el incidente (informe) | No exactamente. Uno cuenta avisos de usuarios y el otro, la falla. | Son hechos distintos, y encajan: es esperable que los avisos lleguen después de la falla. «Cerca de» no alcanza para mostrar el orden. |
| 08:06, resuelto | 07:42, se deshace el último cambio (informe) | No, si «resuelto» cuenta el aviso. | Son hechos distintos. |
| 08:06, resuelto | 08:00, se cierra el incidente (informe de hoy) | No se sabe. «Resuelto» puede querer decir «cerrado» o «avisamos que está resuelto». | No alcanza para comparar. |
| 08:06, resuelto | 08:06, se publica «resolved» (página de estado) | Sí, si la frase cuenta ese aviso, que es el que enlaza. | Coinciden. |

Las cuatro filas admiten otro resultado, si diste la razón:

- **La primera.** También vale «coinciden», si tomás los avisos como señal del comienzo: «cerca de» deja lugar para tres minutos.
- **La segunda.** También vale «difieren» o «no alcanza para comparar», si leíste «resuelto» como el momento en que todo volvió a andar. La noticia no aclara a qué llama así.
- **La tercera.** También vale «son hechos distintos», si leíste la frase como la hora del aviso. En la clase 6 comparaste el cierre con el aviso y eran dos hechos. Acá comparás el cierre con una frase que se puede leer de dos maneras.
- **La cuarta.** También vale «no alcanza para comparar» o «son hechos distintos», si leíste que el problema se resolvió a las 4:06. El aviso dice cuándo se publicó, no cuándo se resolvió.

En ninguna fila vale un resultado sin su razón, ni «la noticia se equivocó» por tres, seis o veinticuatro minutos. Tampoco vale «el problema se resolvió a las 08:06, porque las horas coinciden».

1. **De dónde sale.** La noticia enlaza la página de estado. Que las horas sean iguales encaja con que la haya tomado de ahí. No es una segunda medición del final. Además, la frase puede leerse como la hora en que se resolvió, y el aviso no da esa hora.
2. **Las duraciones.** De 2:30 a 4:06 hay unos 96 minutos. De 06:27 a 07:42 hay 75. La primera cuenta va hasta un aviso; la segunda, hasta que se deshizo el último cambio. Ninguna de las dos es «la» duración del corte para cada persona.
3. **No pudo usarlo para esta frase**, si esos datos están bien. El informe salió a las 12:38 UTC. La actualización dice 08:36, y una copia de las 09:07 ya trae las 4:06AM.

## 3. La noticia, antes y después

| Copia de las 07:50 UTC | Versión de hoy |
|---|---|
| Los problemas parecen haber empezado cerca de las 2:30AM ET. | Los avisos de problemas empezaron cerca de las 2:30AM ET. |
| A las 3:20AM ET, la empresa informa que están aplicando un arreglo. | La empresa informó que lo resolvió a las 4:06AM ET. |

La hora del comienzo es la misma y el hecho cambió: antes eran los problemas, ahora son los avisos. La frase nueva afirma menos. No sabemos por qué la cambiaron.

**Las 3:20AM ET** son las 07:20 UTC. La página de estado publicó a las 07:20 que el arreglo **ya estaba aplicado**. La noticia cita, para esa hora, que lo **estaban aplicando**. Esas palabras son las del aviso anterior, el de las 06:57. Parece una contradicción. Algunas explicaciones posibles:

- Quien escribió miró la página un momento antes del aviso nuevo. Los [datos de la página](https://www.cloudflarestatus.com/api/v2/incidents/xvs51y9qs9dj.json) guardan los segundos: salió a las 07:20:37. A las 07:20:10, por ejemplo, el último aviso seguía siendo el de las 06:57, y las dos cosas serían ciertas.
- Copió la frase antes y anotó la hora en que la escribió.
- Mezcló la hora del aviso nuevo con el texto del anterior.

Con esto no se puede elegir. Ayudaría una copia de la página de estado de ese minuto o las notas de quien escribió.

**El aviso de actualización** habla de la confirmación de que se resolvió. No menciona el cambio en la frase del comienzo. También pudiste notar otros cambios, como el paso del presente al pasado o el nombre de Peloton, que estaba mal escrito.

## 4. El informe, antes y después

| Versión | Último renglón |
|---|---|
| Copia del 21 de junio de 2022, 12:40 UTC | 09:00, incidente cerrado |
| Copia del 21 de junio de 2022, 17:31 UTC, y página de hoy | 08:00, incidente cerrado |

Cambió **entre las 12:40 y las 17:31 UTC**.

Si abriste otras copias, podés dar un rango menor: la [de las 16:06](https://web.archive.org/web/20220621160621/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) todavía dice 09:00 y la [de las 16:43](https://web.archive.org/web/20220621164322/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) ya dice 08:00. Los datos de la página en esa última copia ponen una modificación a las 16:23. Es una pista: no dicen qué se modificó.

Dos explicaciones posibles. Las dos son de esta clase: en las copias y en la página de hoy no vimos que se explique el cambio.

- **Un huso horario.** Alguien pudo anotar el cierre en la hora de un lugar con UTC+1, donde las 08:00 UTC son las 09:00. A favor: la diferencia es de una hora justa. En contra: los otros siete renglones no se movieron, así que tendría que haber pasado solo en ese.
- **Un número mal escrito**, al principio o al cambiarlo. La apoyaría un borrador o una nota de los autores con una hora distinta de la que se publicó, las dos en UTC. La debilitaría una nota que diga «09:00, hora local» en un lugar con UTC+1: eso apoyaría el huso.

El registro del cierre diría qué hora es la correcta, pero solo no separa estas dos explicaciones.

También puede ser que hayan cambiado qué llamaban «cerrar».

**Las 08:06 no deciden.** A esa hora la empresa publicó que estaba resuelto. Pudo haber cerrado el incidente antes, a las 08:00, o seguir con tareas internas hasta las 09:00. Lo resolvería el registro interno del cierre.

Si pusiste «la versión de hoy es la correcta porque la corrigieron», revisá qué dato lo muestra. Es razonable pensarlo, porque un autor suele cambiar un texto para mejorarlo. Sigue siendo una suposición: ninguna de las dos versiones muestra el registro.

## 5. Dos fichas de ejemplo

**Una coincidencia**

1. *The Verge*, versión actualizada a las 08:36 UTC del 21 de junio de 2022: la empresa informó que resolvió el problema a las 4:06AM ET. Página de estado de Cloudflare: aviso *Resolved* publicado a las 08:06 UTC.
2. Coinciden la hora de la noticia y la del aviso: las 4:06AM ET de junio son las 08:06 UTC. El aviso no dice a qué hora se resolvió.
3. Explicaciones: la noticia tomó la hora de la página de estado, o del tuit de la empresa que se ve en la copia del 22 de junio.
4. La primera la apoya que esa frase enlace la página. La segunda se debilitaría si el tuit tuviera otra hora. Si tuviera la misma, seguiría siendo posible, pero eso no la separa de la primera.
5. No se sabe por esta vía cuándo volvió el servicio para cada persona. Lo diría una medición del tráfico hecha por otros.

**Una diferencia**

1. Informe de Cloudflare, copia de las 12:40 UTC del 21 de junio de 2022: incidente cerrado a las 09:00. El mismo informe, copia de las 17:31 UTC y página de hoy: cerrado a las 08:00.
2. Difieren en una hora en el mismo renglón, «incidente cerrado». Tomo que las dos versiones llaman «cerrar» a lo mismo.
3. Explicaciones: una hora anotada en otro huso, o un número mal escrito.
4. La primera la debilita que no se haya movido ninguna otra hora; la apoyaría una nota con «09:00, hora local» en UTC+1. La segunda la apoyaría un borrador en UTC con una hora distinta de la publicada.
5. No se sabe cuál es la hora correcta ni por qué cambió. La hora la diría el registro del cierre. El motivo, los autores.

## 6. Villa Quebracho (caso ficticio)

**La radio.** No hay prueba de que haya inventado. Veinte minutos antes, la página decía que el agua había vuelto **al barrio Norte**. La nota dice «ya volvió el agua» y no aclara dónde. Con lo que tenemos, la diferencia puede estar en el alcance: faltan las palabras «al barrio Norte». Quizá leyó esa versión y la acortó. Quizá alguien del municipio le dijo otra cosa por teléfono. Para un vecino del Sur, la frase podía ser falsa a esa hora. Eso no dice de dónde salió.

**El portal.** Coincide con la página de hoy y cita al municipio. Copió bien. No es una segunda fuente sobre la hora en que volvió el agua.

**Una respuesta posible:** «A las 16:10 el municipio decía que el agua había vuelto al Norte. La radio no aclaró el barrio y por eso su frase dice más que esa versión. Las 17:40 las dio solo el municipio; el portal las repite. Para confirmarlas miraría un medidor de presión o preguntaría a qué hora volvió en varias casas».

Si solo comparaste las horas, 15:50, 16:30 y 17:40, puede habérsete pasado: la diferencia que importa está en **dónde**, no en **cuándo**.

> **Fuente:** los datos salen de [la noticia de *The Verge*](https://www.theverge.com/2022/6/21/23176519/cloudflare-outage-june-2022-discord-shopify-fitbit-peleton), de Jon Porter; del [informe de Cloudflare](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), de Tom Strickx y Jeremy Hartman; de los [avisos de Cloudflare Status](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj); y de copias de Internet Archive. Ninguno tiene licencia abierta. Se cuentan con palabras propias. Las explicaciones de las diferencias son de esta clase.
