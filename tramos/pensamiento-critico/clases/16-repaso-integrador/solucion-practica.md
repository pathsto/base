# Para revisar tu cierre

Tus palabras van a ser otras. En el apéndice D y en el museo, compará el dato que usaste y hasta dónde llegaste. En el dossier, usá los criterios.

## 1. El apéndice D

| Hecho | «Root Causes» | «Trigger» | Con las preguntas de la clase |
|---|---|---|---|
| (a) Se pierde un recurso | Sí | Sí, como *latent bug* | Causa: ya estaba, y seguiría ahí si no lo arreglaban |
| (b) De golpe busca muchísima gente | Sí, como carga excepcional | Sí, como aumento repentino | Trigger: es lo que pasó ese día |
| (c) La palabra nueva | Sí | No la nombra | Trigger: también es de ese día, y llevó las búsquedas al defecto |

**El informe no las separa como la clase.** El aumento de búsquedas y el defecto aparecen en los dos renglones. La nota al pie ayuda a entenderlo: «Root Causes» cuenta las circunstancias del incidente, y ahí entra la combinación completa. «Trigger» no tiene nota, así que el apéndice no dice qué entiende por esa palabra. Ninguno está mal. Son dos maneras de ordenar los mismos hechos.

Si en la (c) pusiste «causa» o «las dos», vale si escribiste por qué: la palabra apareció ese día, y que faltara en los textos también hacía posible la falla.

**Las tres acciones.**

- *Plug file descriptor leak* actúa sobre el defecto, es decir, sobre la causa.
- *Add load shedding* hace que un aumento no tire todo. No evita que llegue. Si pusiste que actúa sobre el trigger, porque recorta la carga, también vale.
- *Update playbook* sirve para responder mejor. No toca ni una cosa ni la otra.

Ninguna acción intenta que la gente busque menos. El trigger estaba fuera de su control, y el próximo puede ser otro. Lo que sí podían cambiar era el defecto y cuánta carga aguanta el servicio.

**Con el defecto arreglado.** «Root Causes» habla de una combinación y aclara que, en un día normal, el defecto solo no se nota. No dice qué habría hecho la carga sola, y «Trigger» tampoco. Si escribiste que la carga sola no habría alcanzado, lo sacaste de «combinación», como en la clase 2. Vale si aclaraste que el informe lo da por supuesto y no lo muestra. «No habría pasado nada», sin esa aclaración, dice más que esos renglones.

## 2. Criterios para cualquier dossier

| Parte | Está cerrada si… | Le falta si… |
|---|---|---|
| Las afirmaciones | Son tres, cada una dice una sola cosa y algo podría descartarla. | Una es una valoración, o junta dos hechos. |
| Los pasajes | Otra persona los encuentra con lo que escribiste. | Hay un resumen tuyo en su lugar. |
| Los veredictos | Se llega a ellos leyendo el pasaje. Si la única fuente es la empresa, dicen «según la empresa». | Hace falta agregar «seguro que…». |
| Las fuentes | Contaste orígenes, no textos. Si dos números se parecen, dijiste qué mide cada uno. | Sumaste como apoyo algo que mide otra cosa. |
| Lo que no se decidió | Dice por qué, dónde buscaste y quién tendría la prueba. | Dice «no está» y nada más. |
| La objeción | Está en su versión más fuerte y la respuesta le quita fuerza, o la ficha cambió. | La respuesta es cierta y la objeción sigue igual. |
| El hallazgo | Nombra a quién le importa, y su límite habla de este hallazgo. | El límite sirve para cualquier trabajo. |
| La ayuda | Dice qué se pidió, qué se descartó y por qué, y cómo se comprobó lo aceptado. | Dice «usé ayuda» y nada más. |
| La revisión | Dice con qué lo validaste y qué no pudiste comprobar. | Da a entender que otra persona lo aprobó. |

Tres veredictos iguales no son un problema. Tampoco que ninguno se haya podido decidir.

### Un ejemplo completo: el dossier preparado, cerrado

**Qué había que arreglar.**

- **Ficha 2.** El veredicto está bien y la razón está mal. El 50 % del informe cuenta pedidos; el 52 % de Kentik, volumen de tráfico. Un solo pedido puede mover muchísimos datos. No son dos mediciones de lo mismo. La afirmación se sostiene por el pasaje de Kentik, sin sumar el otro. Faltaba también el límite.
- **Ficha 3.** «No está» no dice dónde se buscó ni quién lo sabría. «Hasta dónde llega» quedó vacío, y ese es el lugar para contarlo.
- **La objeción** estaba sin contestar, y el **hallazgo**, sin destinatario ni límite.
- **A las tres** les faltaba el día de lectura. En lo demás, la **ficha 1** ya estaba bien.

**Informe de verificación**

1. **Qué se contrastó.** El corte de Cloudflare del 21 de junio de 2022. Las tres afirmaciones las escribió la clase a partir del informe de la empresa y de la medición de Kentik.
2. **Cada resultado.** Todo leído el 22 de diciembre de 2026.
   - *Según la empresa, el cambio llegó a todos sus* data centers *a la misma hora.* **Se descarta.** Informe, cronología: 03:56, «We deploy the change to our first location»; 06:27, «The rollout reached the MCP-enabled locations». Si a un lugar llegó a las 03:56 y a otros a las 06:27, no fue a la misma hora. Límite: son horas que da la empresa; no vimos los logs.
   - *Según la medición de Kentik, el volumen de tráfico hacia Cloudflare cayó cerca de la mitad.* **Se sostiene.** Kentik, párrafo debajo del gráfico: «52% drop in traffic volume to Cloudflare». 52 % es cerca de la mitad. Límite: son las redes que Kentik observa, y mide volumen, no pedidos.
   - *Una alarma avisó del corte antes que ninguna persona.* **No se pudo decidir.** El informe cuenta que a las 06:32 declararon un incidente interno. No dice quién o qué lo notó. La [página de estado](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj) tampoco. Lo sabría Cloudflare.
3. **Cuántas fuentes distintas hay.** Dos: Cloudflare, que escribió el informe y la página de estado, y Kentik.
4. **En contra.** Nada contradice la segunda. Para la tercera se leyeron enteros el informe y los avisos de la página de estado, y no apareció nada.
5. **Objeción.** «Kentik no ve todo internet, así que su 52 % no muestra cuánto cayó en total». Respuesta: tiene razón sobre el total. La afirmación ya decía «según la medición de Kentik», y se agregó el límite de las redes que observa.
6. **Hallazgo.** «Una empresa de afuera midió, en las redes que observa, una caída del 52 % en el volumen de tráfico hacia Cloudflare». Le importa a quien revisa los cortes de un proveedor: puede buscar una medición externa, además del informe del proveedor. Límite: «Mide volumen de tráfico, no cuántos pedidos ni cuántas personas».
7. **Ayuda recibida.** Un diccionario de inglés, para *drop* y *rollout*. No se usó un asistente.
8. **Cómo se validó.** Con las preguntas de «Revisar», ficha por ficha. No se pudo comprobar quién o qué avisó primero del corte, ni ver los logs de la empresa. Es un ejemplo de la clase y no cuenta como proyecto de nadie.

Si en la objeción sacaste la ficha 2, cediste de más: el 52 % sigue siendo lo que midió Kentik.

## 3. El oral

### Lista para compararte

Marcá un renglón solo si podés copiar al lado la frase que dijiste.

- [ ] **Reconstruí.** Dije la conclusión final, las premisas y algo que se da por supuesto.
- [ ] **Evalué el paso.** Dije si se sigue, nombré la falla o expliqué por qué no hay, y lo mostré con números del caso.
- [ ] **Pesé la evidencia.** Separé lo comprobable de la opinión. Dije qué fuente sirve, si es primaria para esa pregunta, qué no puede decir, qué descartaría la afirmación y cuánta certeza hay.
- [ ] **Vi qué se aceptó sin revisar.** Señalé dónde aparece el sesgo y cómo comprobar la respuesta del asistente.
- [ ] **Decidí, predije y comprobé.** Justifiqué la decisión con datos del caso. Di números antes de mirar. Después dije si acerté, por qué, y qué no demuestra el dato.
- [ ] **Terminé en 20 minutos o menos,** y sé dónde me trabé.

Los cinco primeros siguen los criterios de la [lista del tramo](https://github.com/pathsto/base/blob/main/tramos/pensamiento-critico/evaluacion/lista.md), más cortos. Comparada con la grabación o con lo que anotaste, muestra lo que dijiste. Para encontrar lo que se te pasó, hacele una pregunta en contra a tu mejor frase y contestala.

### Una respuesta posible

**Reconstruir.** «Me quiere convencer de comprar las 40 azules. Sus razones: volvieron 20 rotas y 15 eran grises. De ahí saca que las grises salen malas, que es una conclusión intermedia, y de esa, la compra. Da por supuesto que se prestan tantas grises como azules.»

**El paso.** «No se sigue: compara cantidades de rotas sin mirar cuántas se prestaron. Se prestaron 900 grises y 300 azules: el triple. Es lo que esperaría si los dos modelos se rompieran igual. 15 de 900 es una cada 60 préstamos, y 5 de 300 también.»

**La evidencia.** «Que se rompan más se puede comprobar. Que ‘salgan malas’ es una opinión hasta que alguien diga qué mide. Sirve el cuaderno. Es primario para saber cuántas se prestaron y cómo volvieron. No dice cómo ni cuándo se rompieron. Que las grises se rompan más por préstamo lo descartaría que la cuenta dé igual en los dos modelos, y en octubre da igual. Está confirmado que 15 de las 20 rotas eran grises. Que el modelo sea peor no tiene apoyo en estos datos. Es un solo mes, con pocas roturas.»

**Lo que se aceptó sin revisar.** «El guía ya estaba convencido y sumó el caso que le daba la razón. Tres de cada cuatro préstamos son de grises, así que ver romperse una gris es lo esperable también si se equivoca. Se notaría contando las azules rotas, por cada préstamo. El asistente nombra una fuente que existe: la abro. Hay el triple de grises **rotas**. No dice que se rompan tres veces más, porque también se prestaron el triple.»

**Decidir.** «No elegiría el modelo por este dato. Miraría el precio, y de qué se rompen las 20.» Comprar azules por otra razón también vale, si la decís.

**Predecir.** «Si se rompe una cada 60 préstamos, espero 5 grises y 15 azules. Si la encargada tuviera razón, con 300 préstamos las grises tendrían que romperse bastante más de una cada 60.»

**Comprobar.** «Fueron 6 y 14. Está cerca de lo que dije, y ahora la mayoría de las rotas son azules. No demuestra que los dos modelos sean iguales: con tan pocas roturas, una o dos cambian la cuenta. Tampoco sabemos quién usó cada uno.»

**La repregunta de las escuelas.** Cambia algo: si las grises las usan grupos que las golpean más, el modelo gris podría ser más resistente y la cuenta no lo mostraría. Es una razón más para no decidir por el 15 de 20.

**Errores comunes.** Decir «es una falacia» y no nombrar los 900 y los 300. Contestar que el cuaderno está mal, cuando nada lo indica. Saltar a «las azules son peores». Dar la predicción después de mirar.

> **Fuente:** el apéndice D es de [*Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), de Betsy Beyer, Chris Jones, Jennifer Petoff y Niall Richard Murphy (eds.), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es). Los pasajes del ejemplo son citas breves del [informe de Cloudflare](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), de Tom Strickx y Jeremy Hartman, y de la [medición de Kentik](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/), de Doug Madory, sin licencia abierta. Las clasificaciones, los criterios y las respuestas son de esta clase, no de las fuentes.
