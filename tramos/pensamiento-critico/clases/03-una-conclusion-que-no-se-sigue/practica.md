# Cinco explicaciones de un corte real (130 min)

**Ayuda permitida: sin ayuda para decidir y escribir.** Para entender el inglés podés usar las tablas de palabras, un diccionario o un traductor. Trabajá en papel. Podés cortar entre una parte y otra. Si hacés la clase en dos sesiones, cortá al terminar la parte 2.

## 1. Dos falacias en su libro (25 min)

Vas a leer dos fragmentos cortos de *Fundamental Methods of Logic*, en inglés. No hace falta leer el resto: el capítulo trae muchos ejemplos políticos de Estados Unidos y alguno con lenguaje grosero.

Antes de abrirlo, anotá tu predicción: **¿el autor va a decir que el orden no da ninguna razón para sospechar una causa, o que da alguna?**

- En [§2.3](https://human.libretexts.org/Bookshelves/Philosophy/Logic_and_Reasoning/Fundamental_Methods_of_Logic_%28Knachel%29/02%3A_Informal_Logical_Fallacies/2.03%3A_Fallacies_of_Weak_Induction), buscá el subtítulo «Post hoc ergo propter hoc». Leé desde ahí hasta el ejemplo del nacimiento del autor, inclusive.
- En [§2.4](https://human.libretexts.org/Bookshelves/Philosophy/Logic_and_Reasoning/Fundamental_Methods_of_Logic_%28Knachel%29/02%3A_Informal_Logical_Fallacies/2.04%3A_Fallacies_of_Illicit_Presumption), buscá el subtítulo «False Choice». Leé los dos primeros párrafos, hasta el ejemplo de las verduras, inclusive.

| En el libro | Qué quiere decir |
|---|---|
| *crudely and schematically* | Dicho a lo bruto y en forma de esquema. |
| *inductive argument* | Da razones que hacen más probable la conclusión, sin garantizarla. |
| *not nearly enough* | Ni cerca de alcanzar. |
| *resignation* | Renuncia a un cargo. |
| *illicit presumption* | Algo que se da por supuesto sin derecho a hacerlo. |
| *additional options* | Otras opciones, además de las que se nombran. |

Contestá en papel:

1. ¿Qué razón da el autor para que el orden sirva de algo? ¿Qué dice que no alcanza?
2. En el ejemplo de las verduras, ¿qué opciones quedaron afuera de lo que le dicen a la hija?
3. Escribí un argumento tuyo con cada forma. Las razones tienen que ser ciertas, o parecerlo. Al lado, poné el caso que lo rompe o la opción que falta.

Si la página no abre, hacé el punto 3 con las lecturas de la clase y seguí. Las otras partes no la necesitan.

**Para retomar:** guardá la predicción y tus dos argumentos.

## 2. Cinco explicaciones (45 min)

El 21 de junio de 2022 hubo un corte en Cloudflare, la empresa del informe de la clase 1. Esto dice [su informe](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), resumido:

| | Qué dice el informe |
|---|---|
| A | A las 03:56 UTC, un cambio en las reglas de la red llegó al primer lugar. Tenía el diseño anterior y ningún lugar se vio afectado. |
| B | A las 06:17 llegó a los lugares con más actividad, menos los que tenían el diseño nuevo. |
| C | A las 06:27 llegó a los 19 *data centers* con el diseño nuevo. Ahí empezó el corte. Un *data center* es un lugar con computadoras que atienden pedidos. |
| D | En esos data centers, el cambio dejó las reglas que avisan ciertas direcciones detrás de una que rechaza todo. La red dejó de avisarlas, y sin ese aviso no se podía llegar a esos data centers. |
| E | No fue un ataque. |
| F | A las 06:58 empezaron a deshacer el cambio. Terminaron a las 07:42. Se demoraron porque unos ingenieros pisaron los arreglos de otros. |

Las cinco explicaciones que siguen son **ficticias**: las escribimos para esta clase, y algunas tienen una falacia. El informe no razona así. No las uses como fuente.

> **1.** «El corte empezó apenas el cambio llegó a los 19 data centers. Por lo tanto, el cambio causó el corte.»
>
> **2.** «El corte empezó a las 06:27. Los ingenieros se pisaron los arreglos cuando ya estaban deshaciendo el cambio, desde las 06:58. Por lo tanto, no fue eso lo que inició el corte.»
>
> **3.** «O fue un ataque, o fue un descuido de quien escribió el cambio. No fue un ataque. Por lo tanto, fue un descuido de esa persona.»
>
> **4.** «En los 19 data centers, el cambio dejó unas reglas detrás de otra que rechaza todo. Por eso la red dejó de avisar esas direcciones, y sin el aviso no se podía llegar. Donde estaba el diseño anterior, a las 03:56, el mismo cambio no afectó a ningún lugar. Por lo tanto, el cambio causó el corte en esos data centers.»
>
> **5.** «El cambio causó el corte. Por lo tanto, la manera de aplicarlo, por etapas, no influyó en el tamaño del corte.»

**Antes de empezar**, anotá cuántas de las cinco creés que se sostienen.

Completá la tabla. Primero aceptá las razones y fijate si la conclusión se sigue. Si una razón dice «o esto o aquello», revisá además si la lista está completa: con una lista incompleta la conclusión puede seguirse y el argumento igual no se sostiene.

Juzgá cada explicación **solo por las razones que da**, aunque sepas algo más por la tabla de arriba o por la clase 1. Todavía no abras el informe.

| N.º | ¿Se sostiene? | Si no, qué falla: el caso que la rompe o la opción que falta | Qué evidencia falta |
|---|---|---|---|

Al final, si querés, poné el nombre de la falacia. Si dudás entre dos, anotá los dos y seguí.

**Para retomar:** guardá la predicción y la tabla.

## 3. Buscar lo que falta y arreglar (25 min)

Ahora sí, abrí el [informe](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Si no abre o cambió, usá la [copia del 22 de junio de 2022](https://web.archive.org/web/20220622152400/https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/). Si ninguna abre, hacé solo el punto 2 y volvé después.

| En el informe | Qué quiere decir |
|---|---|
| *stepped rollout*, *stagger* | Aplicar un cambio por etapas, de a unos lugares por vez. |
| *peer reviewed* | Revisado por colegas. |
| *procedural gap* | Un hueco en el procedimiento. |
| MCP | El nombre interno de los 19 data centers con el diseño nuevo. |
| *lessened* | Redujo, hizo menor. |

Leé solo esto: el párrafo de «Technical description of the error and how it happened» que nombra el *Change Request ticket*, y los puntos «Process» y «Automation» de «Remediation and follow-up steps».

Para cada explicación que marcaste «no se sostiene»:

1. **Buscá la evidencia que faltaba.** Puede estar en la tabla de arriba, en lo que acabás de leer o en ningún lado. Anotá dónde está y copiá diez palabras o menos. Si no está, escribí «no lo encontré en estas partes».
2. **Bajá la conclusión** hasta donde llegan las razones que quedan en pie.
3. **Decidí qué pasa con la conclusión original**: el informe la apoya, la contradice o no alcanza para saberlo.

**Para retomar:** guardá las conclusiones corregidas.

## 4. Un caso nuevo (25 min)

Caso **ficticio**. La encargada de una milonga manda este mensaje a la comisión del club:

> «La música se cortó en plena milonga los dos últimos sábados. El jueves anterior al primer corte habían instalado el ventilador grande, y antes no se había cortado nunca. Ayer probamos. Con el ventilador apagado, la música anduvo toda la tarde. Lo prendimos y se cortó al minuto. Lo hicimos tres veces en total, sin tocar nada más, y pasó siempre lo mismo. O sea que la música se corta por prender el ventilador. El técnico revisó el equipo de música y está sano. O fallaba el equipo, o instalaron mal el ventilador. Así que lo instalaron mal. Y como la culpa es del ventilador, la instalación eléctrica del salón no tiene nada que ver. No le paguemos al instalador.»

El sábado hay milonga otra vez. Escribile a la comisión, en 120 palabras como máximo, qué hacer el sábado y qué hacer con el pago. Debajo, justificá qué partes del mensaje aceptaste y cuáles no.

## 5. Contrastar (10 min)

En el sitio, pegá o resumí tus dos argumentos, la tabla, las conclusiones corregidas y el mensaje a la comisión. Antes de abrir la resolución, marcá la respuesta de la que estás menos seguro o segura y escribí por qué. Después compará. Donde no coincidan, fijate si tu caso deja quietas las razones o si muestra que falta una opción en la lista.

> **Fuente:** los dos fragmentos son de [*Fundamental Methods of Logic*](https://human.libretexts.org/Bookshelves/Philosophy/Logic_and_Reasoning/Fundamental_Methods_of_Logic_%28Knachel%29), de Matthew Knachel, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). El [informe](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/) es de Tom Strickx y Jeremy Hartman, Cloudflare, sin licencia abierta: se enlaza y se cuenta con palabras propias. Las cinco explicaciones, el caso de la milonga y las consignas son propios.
