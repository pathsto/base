# Para comparar tus conclusiones

No hay una única redacción buena. En cada parte vas a encontrar qué no puede faltar, qué no puede afirmar ninguna versión y un ejemplo.

## 1. Frases para explicar un resultado

La lista tenía 11 frases cuando se preparó esta clase, en diciembre de 2026. Si ahora hay otras, usá los mismos criterios.

1. **Los grupos.**
   - **Posible:** siete. Usan *may*, *might*, *could* o *possible*.
   - **Una palabra más fuerte:** dos. Una habla de causas *likely*, a favor. La otra dice que algo *probably* no es la causa, en contra.
   - **Varias, o una sin descartar:** dos. Una dice que hay varias explicaciones y la otra, que algo no se puede descartar.

   Hay tres que entran en dos grupos. La de las causas *likely* menciona dos causas, así que también va en el tercero. Las dos del tercero llevan la palabra *possible*, así que también valen en el primero. Si las anotaste en los dos, está bien.
2. **La duda cae sobre la explicación.** Las que nombran un resultado lo dan por visto: hay una diferencia, un aumento, algo que no coincide. Lo que ponen en duda es por qué pasó. Si predijiste lo contrario, es la confusión de la versión 2 del horno.
3. **La que empieza con *Since*,** que acá quiere decir «como» o «dado que». Se apoya en que la diferencia no se encontró en otro lado.
4. **Ninguna dice por qué queda abierta.** La de *Since* dice en qué se apoya, que es otra cosa. Si contaste «hay varias explicaciones» como razón, vas bien, pero falta decir cuáles. Son moldes: te dan la forma y vos ponés la razón. Copiar el molde sin completarlo deja una cautela que no dice nada.
5. **Dos frases posibles:**
   - «Es probable que hayan salido crudos por la temperatura: el horno estuvo a 120 grados, en vez de 200, de 5:00 a 5:40. No es seguro, porque de la masa solo tenemos lo que cuenta el panadero.»
   - «Puede que la temperatura haya bajado por la perilla floja o por la puerta, que cerraba mal. No sabemos por cuál, porque nadie revisó el horno el sábado.»

   Las tuyas pueden usar otras palabras. Revisá que «es probable» muestre el dato que pone esa explicación por delante, que «es posible» no elija una de las dos fallas y que las dos digan qué falta saber.

## 2. El corte de Cloudflare

| Frase | Qué le pasa | Qué dato hay | Qué queda abierto y por qué |
|---|---|---|---|
| 1 | Dice de menos | A: 19 centros fuera de línea desde las 06:27 | Nada. El corte está contado con hora y alcance. |
| 2 | Dice de más | F: el 50 % de los pedidos que atiende Cloudflare | Cuántas personas. El informe cuenta pedidos, y una persona hace muchos. |
| 3 | Dice de más | B: a las 06:32 ya lo habían declarado | Quién o qué lo notó, y cuándo. El informe no lo dice. |
| 4 | Dice de menos | C: la causa, con los renglones del cambio | Nada que obligue a decir «podría ser». Sí hay que decir quién lo informa. |
| 5 | Dice de más | E: hubo demora | Cuánto duró esa demora. El informe no da minutos. |
| 6 | No dice nada útil | | No señala qué dato es flojo ni por qué. |

La frase 2 tiene dos saltos: pasa de pedidos a personas y de los pedidos de Cloudflare a todo internet.

**No puede faltar:**

- Que el corte ocurrió, con su alcance (19 centros, la mitad de los pedidos que atiende Cloudflare o las dos cosas) y su duración o sus horas.
- La causa, dicha sin «podría», y que quien la informa es la propia empresa.
- Al menos dos dudas, con su razón. Las más útiles son quién lo notó, cuántas personas quedaron afectadas y cuánto agregó la demora.

**Ninguna versión puede afirmar:**

- Que sonó una alarma, ni que lo notaron justo a las 06:32.
- Un número o una proporción de personas.
- Cuántos minutos se habrían ahorrado.

**Un ejemplo:**

> Según el informe de Cloudflare, el 21 de junio de 2022 un cambio en las reglas de su red dejó fuera de línea 19 centros de datos desde las 06:27 UTC. A las 07:42 ya funcionaban todos. Esos centros son el 4 % de la red, y el corte afectó a la mitad de los pedidos que atiende la empresa. No sabemos cuántas personas fueron, porque el informe cuenta pedidos. Tampoco sabemos quién o qué notó la falla: a las 06:32 ya la habían declarado, pero el informe no dice cómo se enteraron. Deshacer el cambio se demoró porque unos ingenieros pisaron los arreglos de otros, y el informe no dice cuánto tiempo se perdió. Todos los datos son de la empresa; no los comparamos con otra fuente.

**Otras decisiones que valen:** dejar afuera la demora o el 4 %, si no le sirven a quien lee. Sacar una frase sin apoyo es tan bueno como convertirla en duda, siempre que queden dos dudas bien escritas. También podés escribir la causa con más distancia, «la empresa sostiene que…», si explicás que es la única fuente. También vale decir que lo notaron entre las 06:27 y las 06:32, si aclarás que lo deducís de esas dos horas. Lo que no vale es un «podría ser» sin razón.

## 3. La huerta (caso ficticio)

**No puede faltar:**

- 31 de 50 plantines secos, sin «algunos» ni «al parecer»: los contaron.
- Que pasó entre el viernes a la tarde y el lunes a la mañana.
- Que no se sabe la causa, y por qué: nadie analizó una planta.
- Que no figura ningún riego en todo el fin de semana.

**Ninguna versión puede afirmar:**

- Que fue un hongo, ni que no lo fue.
- Que fue la falta de agua, como si estuviera comprobado.
- Que nadie regó. El registro es del riego automático: si alguien regó a mano, no aparece ahí.

**Un ejemplo:**

> El viernes los 50 plantines de tomate estaban sanos. El lunes encontramos 31 secos. El riego automático no registró ningún riego el sábado ni el domingo, así que es probable que les haya faltado agua. No lo podemos confirmar, porque nadie analizó una planta. Una ingeniera agrónoma que vio una foto cree que fue un hongo, y con lo que tenemos no podemos descartarlo. Quedan 19 plantines sanos.

**La palabra para cada explicación.** Para la falta de agua va «es probable»: el registro coincide con esos días y la pone por delante de las otras. No sabemos si 31 plantines se secan en dos días sin agua, pero eso es lo que queda sin descartar, y «probable» ya lo admite. «Es posible» vale solo si explicás por qué los datos no la ponen por delante del hongo; por ejemplo, porque le das el mismo peso a lo que la ingeniera vio en la foto.

Para el hongo, «es posible» o «según una ingeniera que vio una foto». Es la frase más segura de todas, con su «sin ninguna duda», y viene de alguien que sabe del tema. Pero esa seguridad es de ella, y lo que miró fue una foto. Tu conclusión lleva la fuerza de la prueba. Dejarla afuera por completo es peor que contarla con su límite, porque la explicación sigue abierta. Si te faltó lugar, alcanza con decir que hay otra explicación sin descartar.

> **Fuente:** los datos del corte salen de [Cloudflare outage on June 21, 2022](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), de Tom Strickx y Jeremy Hartman, y los grupos de frases, de [Academic Phrasebank](https://www.phrasebank.manchester.ac.uk/using-cautious-language/), de John Morley, © The University of Manchester. Ninguno tiene licencia abierta: se cuentan con palabras propias.
