# Compará qué puede hacer quien lee

Tu informe puede tener otra regla, otros pasos y otro resultado. Sirve si Abel puede seguirlo sin preguntarte y si, con tu regla, salen tus entradas.

## Leer sobre quién lee

1. «good documentation = knowledge and skills your audience needs to do a task − your audience's current knowledge and skills». Con otras palabras: el documento trae lo que la persona necesita y todavía no tiene.
2. «Roles, by themselves, are insufficient for defining an audience». También influyen la cercanía con el tema y el tiempo. El ejemplo del tiempo es el cálculo: casi todos los programadores lo estudiaron y muchos lo fueron olvidando por no usarlo.
3. Quien sabe mucho de un tema se olvida de que otras personas no lo saben. Entonces nombra al pasar cosas que habría que explicar.
4. La respuesta de la página marca, entre otras, *assembly language*, *C Standard Library* y *pointers*. También marca *program* y *language*, que son más fáciles de pasar por alto porque parecen de uso corriente. Si se te pasó una palabra que usás todos los días, ese es el efecto del punto 3.

## Escribir para una persona definida

Una resta posible:

| Para repetir la cuenta hace falta saber… | ¿Abel lo sabe? | ¿Va? |
|---|---|---|
| Abrir un enlace o un PDF | Sí | No |
| Qué aviso y qué copia se usó | No | Sí |
| Qué es una entrada y cómo se reconoce | No | Sí |
| Qué es un componente y en qué parte del título está | No | Sí |
| Si «Graphics: Text» cuenta como «Graphics» | No, es una decisión tuya | Sí |
| Qué hacer con la entrada que no nombra ninguno | No, es una decisión tuya | Sí |

Que *use-after-free* sea un tipo de falla no hace falta para contar componentes. Abel no lo sabe y tampoco va en el informe.

Un informe posible:

> **Para quién.** Para alguien que usa el navegador todos los días, lee inglés con diccionario y nunca abrió un aviso de Mozilla.
>
> **Qué se verifica.** ¿Cuántas entradas del aviso MFSA 2026-75 nombran en el título un componente que empieza con *Graphics*?
>
> **Material.** `mfsa2026-75.pdf`, copia del aviso abierta el 22 de diciembre de 2026 y guardada junto con este informe. El original está en el sitio de Mozilla.
>
> **Pasos.** Si en algún paso no ves lo que dice, no sigas. Anotá el número del paso y qué ves.
> 1. Abrí `mfsa2026-75.pdf`. Arriba tiene que decir «Mozilla Foundation Security Advisory 2026-75».
> 2. Ubicá las entradas. Cada una empieza con un título que tiene un código CVE. Tienen que ser 13.
> 3. En cada título, subrayá el componente, que es la parte del programa donde está la falla. Está al final, entre «in the» y «component». Una entrada no nombra ninguno: dejala sin subrayar.
> 4. Marcá las entradas cuyo componente empieza con la palabra *Graphics*, aunque sigan dos puntos y otro nombre. Por ejemplo, «Graphics: Text» se marca y «Layout: Text and Fonts», no. En todas las marcadas, *Graphics* tiene que estar justo después de las palabras *in the*.
> 5. Contá las marcadas y anotá sus códigos. Recién después abrí la hoja del resultado.
>
> **Resultado** (en otra hoja)**.** 8 de 13: CVE-2026-74934, 74940, 74943, 74945, 74946, 74948, 74973 y 74974.
>
> **Qué no demuestra.** Que las otras cinco no tengan relación con los gráficos: el título solo nombra un componente, o ninguno. Tampoco dice qué tan graves son, ni si pasa lo mismo en otros avisos. Tampoco dice qué parte de todas las fallas arregladas es de gráficos: la última entrada agrupa varias y no aclara cuántas.

«Casi todo» no se sostiene con esta regla: son 8 de 13 entradas, un poco más de la mitad.

El paso 5 no tiene control, porque el único posible sería «tienen que ser 8», y ese es el número que Abel tiene que encontrar. En el paso 2, en cambio, el 13 dice cuántas entradas hay que revisar. No adelanta cuántas son de gráficos.

## Probar y corregir el primer paso

Tu registro va a ser distinto. Este es un ejemplo de lo que puede pasar si el paso 4 dice «Marcá las que son de gráficos»:

| Lectura | Total | Entradas |
|---|---|---|
| El componente se llama *Graphics* y nada más | 2 de 13 | CVE-2026-74948 y 74973 |
| El componente empieza con *Graphics* | 8 de 13 | Las ocho de arriba |
| También cuenta el texto en pantalla | 9 de 13 | Las ocho y CVE-2026-74969, de «Layout: Text and Fonts» |

El texto permite las tres, así que hay que corregirlo. La primera diferencia está en el paso 4, aunque se note al contar en el 5.

Revisá tu corrección con estas preguntas:

- ¿La persona hizo algo que el texto permitía? Si el texto era claro y hubo un descuido, no hacía falta cambiarlo.
- ¿Volviste a probar desde ese paso?
- ¿Quien probó la segunda versión ya había escuchado tu explicación? Si es así, o si la probaste vos, falta que la intente otra persona.

Si no apareció ninguna diferencia, el registro también sirve. Dice que el texto le alcanzó a esa persona. No garantiza que le alcance a otra.

## Dos personas siguen el mismo informe

**Lo primero es el paso 2.** Noemí se queja del 4, y ahí es donde perdió tiempo. Pero ya en el paso 2 le habían quedado 11 filas y a Mirta, 8. Noemí dejó aperturas y cierres. Mirta dejó solo las aperturas. «Los eventos que importan» permite las dos cosas, y Noemí siguió sin enterarse.

El 8 de 11 sale de ahí. Si a las filas de Mirta se les aplica el paso 3, quedan marcadas la 2, la 3, la 5, la 8 y la 11. Noemí aplicó el mismo paso y sumó tres cierres: 4, 6 y 12.

Un informe corregido:

> **Qué se verifica.** ¿Cuántas aperturas hubo fuera del horario del club, de 8:00 a 22:00?
>
> **Material.** `alarma.csv`, copiado el 10 de agosto de 2026 y guardado junto con este informe.
>
> **Pasos.** Si en algún paso no ves lo que dice, no sigas. Anotá el número del paso y qué ves.
> 1. Abrí `alarma.csv`. Tienen que verse 12 filas.
> 2. En la columna Evento, dejá solo las filas que dicen «Apertura». No tiene que quedar ningún cierre ni ninguna prueba.
> 3. En la columna Hora, marcá las que son antes de las 8:00 o después de las 22:00. Entre las marcadas no tiene que haber ninguna hora de 8:00 a 22:00.
> 4. Contá las marcadas y el total que dejaste. Anotá los números de fila.

**La pregunta.** También la cambié, porque «movimiento» puede incluir los cierres. Que Mirta contó solo aperturas lo deduje de sus 8 filas: conviene confirmárselo. Si escribiste «sacá los cierres y la prueba», llegás a lo mismo. Si decidiste contar también los cierres, tu paso puede ser claro y dar 8 de 11, pero contesta otra pregunta que la de Mirta. Decilo en el informe.

**El paso de exportar.** Lo saqué: para contar no hace falta, y Noemí pudo terminar sin hacerlo. Si el resumen del mes necesita el archivo, es otra tarea y ahí hay que nombrar el formato. También vale conservarlo con el formato escrito. Lo que no alcanza es arreglar solo ese paso: Noemí volvería a contar 8 de 11.

**Lo que ya funcionaba.** El paso 1 funcionó con los dos. El 3 también: cada uno marcó bien las filas que tenía. Le agregué la columna y un control, porque un error ahí pasaría sin que se note. Ninguno de los dos agregados explica la diferencia. El horario no aclara qué hacer a las 8:00 o a las 22:00 justas. En este registro no hay ninguna fila así, por lo que no cambia el resultado.

**El intento de Ciro.** Muestra que con las aperturas se llega a 5 de 8. No muestra que el informe se entienda: Ciro arma ese resumen con Mirta y ya sabía qué eventos importaban. Si solo lo hubiera probado Ciro, el problema seguiría escondido.

**Qué falta probar.** El informe nuevo desde el paso 2, con alguien que no conozca la alarma y no haya escuchado la explicación. Noemí puede intentarlo si nadie le contó qué cambió ni cuál era el resultado, y un informe claro para ella todavía puede tener huecos para otra persona.

> **Fuentes:** Google, [«Audience»](https://developers.google.com/tech-writing/one/audience), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Mozilla, [MFSA 2026-75](https://www.mozilla.org/en-US/security/advisories/mfsa2026-75/), [CC BY-SA 3.0 o posterior](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Cambios: selección de citas, traducción, conteo, informe y análisis propios.
