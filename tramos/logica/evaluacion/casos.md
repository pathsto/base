# Casos para validarte Lógica y matemática discreta

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale del material del tramo.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**, en papel o en un archivo. Las demostraciones se escriben enteras: si las decís en voz alta, grabate y copiá después los renglones que importan. Guardá lo que respondiste. En cada respuesta escribí qué pide la definición que usás, marcá el renglón donde usás cada hipótesis y, en los grafos, nombrá las aristas que revisaste.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** Leé «Para comparar», que trae también el dato nuevo de la pregunta 5, y marcá la [lista](lista.md) con tu renglón o tu cuenta al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Mide lo mismo con otra situación: no esperes la misma respuesta.

Cada caso trae cinco preguntas, una por criterio. En cada una hay una afirmación que alguien da por buena. A veces vale y a veces no: **decidilo vos y demostralo o refutalo**. La quinta tiene dos tiempos: primero decidís y predecís, y después, en «Para comparar», mirás el dato y comprobás.

Reservá entre 60 y 90 minutos por caso. Es una estimación que todavía nadie probó: si tardás más, seguí, porque no se evalúa el tiempo.

**Tu demostración puede ser distinta de la que está escrita.** «Para comparar» muestra una o dos maneras. La tuya vale si cubre todo lo que afirma la pregunta y cada renglón se sigue de los anteriores, de una definición o de los datos del caso. **No puede faltar** marca el paso donde más se corta un argumento: buscalo en el tuyo, con otras palabras o con otra cuenta. Si tu argumento va por otro camino y es completo, ese paso puede no aparecer. Que aparezca tampoco alcanza si otro renglón no se sigue.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste. Todavía no lo probamos en ningún asistente.

**Notación.** Es la de las clases: ¬, ∧, ∨, →, ∀ y ∃. «Recorrido» y «camino» tienen el sentido de la clase 12, y el largo es la cantidad de aristas. Todo nodo es alcanzable desde sí mismo, con largo 0.

---

## Caso A · El riego del vivero

Un vivero cambia su sistema de riego. La persona que lo instala dejó un cuaderno con afirmaciones que se quieren usar también en otros viveros.

1. **La regla.** Sobre los sectores de un vivero, G(x) significa «x tiene goteo» y A(x), «x tiene aspersor». El cuaderno dice que en cualquier vivero vale esta regla: «Si todo sector tiene goteo o aspersor, entonces todos los sectores tienen goteo o todos tienen aspersor». Escribila con cuantificadores, decí qué tendría que pasar en un vivero para que falle y decidí si vale en todos.
2. **Los turnos.** Cada sector se riega en un solo turno, así que hay una función f del conjunto S de los sectores en el conjunto T de los turnos. En ningún turno el riego queda sin sectores: f es sobreyectiva. Algunos sectores tienen frutales. Un turno es «con frutales» si en él se riega al menos un sector con frutales, y «sin frutales» si no se riega ninguno. El cuaderno dice: «Los turnos sin frutales son exactamente los turnos en los que se riega algún sector que no tiene frutales». Son dos conjuntos de turnos: decidí si cada uno está siempre incluido en el otro, para cualquier vivero con f sobreyectiva.
3. **El tanque.** El nivel se mide al final de cada día. El día 0 es de 20 cm. Cada día siguiente se gasta exactamente la mitad del agua que había y después entran 6 cm. El cuaderno dice: «El nivel medido queda por encima de 12 cm todos los días». Decidí si vale para todo n ≥ 0 y demostralo o refutalo.
4. **La cañería.** Estas son las aristas del sistema, en el orden de los renglones. Cada una lleva agua en un solo sentido:

    ```text
    tanque → bomba
    bomba → filtro
    bomba → desagüe
    tanque → filtro
    filtro → rosales
    rosales → frutales
    frutales → filtro
    cactus → rosales
    ```

    Mostrá un camino de tanque a frutales y decí su largo. Después decidí: «Todo recorrido de tanque a frutales pasa por filtro». Tu argumento tiene que alcanzar también a los recorridos que dan vueltas.
5. **La búsqueda.** Un programa quiere marcar exactamente los nodos a los que se llega desde tanque con 3 aristas o menos. Se llama `buscar(tanque, 0)`, sin nada marcado:

    ```text
    buscar(v, usadas):
        marcar v
        si usadas < 3:
            para cada arista v → w, en el orden de los renglones:
                si w no está marcado:
                    buscar(w, usadas + 1)
    ```

    Decidí si lo usarías para eso y defendelo con la traza en el sistema de la pregunta 4 o con un argumento. Después predecí: si el renglón tanque → filtro pasa a ser el primero de la lista y los demás no cambian de orden entre sí, ¿qué nodos quedan marcados y en qué orden? Escribí la predicción con su motivo antes de leer «Para comparar», que trae el dato.

### Para comparar (A)

**Dato del renglón cambiado.** Se corrió el programa con tanque → filtro en el primer renglón. Marcó, en este orden: tanque, filtro, rosales, frutales, bomba, desagüe. ¿Acertaste? Explicá la diferencia o la coincidencia y qué no demuestra este dato.

- **La regla.** Es ∀x (G(x) ∨ A(x)) → (∀x G(x) ∨ ∀x A(x)). Falla si todos los sectores tienen goteo o aspersor y, a la vez, hay un sector sin goteo y hay un sector sin aspersor. Es falsa. Alcanza un vivero con dos sectores: el 1 solo con goteo y el 2 solo con aspersor. El antecedente es V, porque cada uno tiene algo. ∀x G(x) es F por el 2 y ∀x A(x) es F por el 1, así que el consecuente es F.
  - **No puede faltar:** un vivero concreto y el valor de las dos partes de la regla en él. Decir «puede haber de los dos» sin mostrar que las dos afirmaciones del consecuente fallan no alcanza.
  - **Para destacado:** la recíproca vale. Si todos tienen goteo, cada uno tiene goteo o aspersor, y lo mismo si todos tienen aspersor.
- **Los turnos.** Una inclusión vale siempre y la otra no, así que «exactamente» es falso.
  - Vale: todo turno sin frutales riega algún sector que no tiene frutales. Sea t un turno sin frutales. Como f es sobreyectiva, hay un sector s con f(s) = t. Si s tuviera frutales, t sería un turno con frutales; entonces s no tiene.
  - No vale la otra: un turno puede regar un sector con frutales y otro sin. Por ejemplo, S = {1, 2, 3}, T = {a, b}, f(1) = a, f(2) = a y f(3) = b, con frutales solo en el 1. f es sobreyectiva y en el turno a se riega el 2, que no tiene frutales, pero a es un turno con frutales.
  - **No puede faltar:** en la primera, el renglón que saca el sector s de que f es sobreyectiva; en la segunda, un turno con sectores de los dos tipos y la comprobación de que tu f cumple lo pedido.
  - **Para destacado:** sin la sobreyectividad tampoco vale la primera. Un turno sin sectores es «sin frutales» y no riega ninguno.
- **El tanque.** Vale. Sea xₙ el nivel del día n: x₀ = 20 y xₙ₊₁ = xₙ/2 + 6. P(n) dice xₙ > 12.
  - Caso base: x₀ = 20 > 12.
  - Paso: sea k ≥ 0 y supongamos xₖ > 12. Entonces xₖ/2 > 6 y xₖ₊₁ = xₖ/2 + 6 > 12.
  - Otra manera: demostrar por inducción xₙ = 12 + 8/2ⁿ y observar que 8/2ⁿ > 0.
  - Otra manera: si fallara, habría un primer día n con xₙ ≤ 12. No es el 0, así que xₙ₋₁ = 2(xₙ − 6) ≤ 12 y habría fallado antes. Contradicción.
  - Los primeros niveles son 20, 16, 14, 13 y 12,5. Que se acerquen a 12 no refuta nada: ninguno llega.
  - **No puede faltar:** un argumento que cubra todos los días: el paso para un k cualquiera con la hipótesis xₖ > 12 usada en un renglón, la fórmula demostrada o la contradicción a partir del primer día que falla. Comprobar algunos días, o decir que baja cada vez menos, no alcanza.
  - **Para destacado:** el 6 importa. Si entraran 5 cm, el nivel sería 20, 15, 12,5 y 11,25, y la afirmación fallaría el día 3.
- **La cañería.** Un camino es tanque → filtro → rosales → frutales, de largo 3. También sirve tanque → bomba → filtro → rosales → frutales, de largo 4. La afirmación vale.
  - Sea R = {tanque, bomba, desagüe}. Las aristas que empiezan en un nodo de R son tanque → bomba, bomba → filtro, bomba → desagüe y tanque → filtro. Las que no terminan en R terminan en filtro. Un recorrido de tanque a frutales empieza en R y termina fuera, así que en algún momento sale de R por primera vez, y ese paso llega a filtro.
  - Otra manera: ir hacia atrás. A frutales solo llega una arista desde rosales. A rosales llegan desde filtro y desde cactus. A cactus no llega ninguna, así que un recorrido que empieza en tanque no pasa por cactus y tiene que haber entrado a rosales desde filtro.
  - **No puede faltar:** un argumento sobre cualquier recorrido, apoyado en las aristas que revisaste. Listar los dos caminos no alcanza: hay infinitos recorridos.
  - **Para destacado:** una arista nueva cambiaría el dictamen, por ejemplo desagüe → rosales, bomba → rosales o tanque → cactus.
- **La búsqueda.** No sirve para eso. Traza: `buscar(tanque, 0)`, `buscar(bomba, 1)`, `buscar(filtro, 2)`, `buscar(rosales, 3)`, que ya no mira aristas; vuelve a bomba, `buscar(desagüe, 2)`, que no tiene aristas; vuelve a tanque y saltea filtro, que está marcado. Marca tanque, bomba, filtro, rosales y desagüe. Falta frutales, al que se llega con 3 aristas por filtro. Filtro quedó marcado al final de un recorrido de 2 aristas, y desde ahí ya no alcanzaba para llegar a frutales.
  - Con el renglón cambiado, filtro se visita con 1 arista usada, rosales con 2 y frutales con 3. Después bomba, y desagüe. Marca los seis nodos que están a 3 aristas o menos.
  - **No puede faltar:** un nodo que está a 3 aristas o menos y queda sin marcar (acá, frutales, o uno de otro sistema que des completo), con la traza o el motivo; y tu predicción escrita antes del dato, aunque no haya acertado.
  - **Para destacado:** que esta vez dé bien no arregla el programa. El resultado depende del orden de los renglones, y basta otro orden para que falle. Lo que sí vale siempre es que ningún nodo marcado está a más de 3 aristas.

---

## Caso A2 · Variante (otro día)

Un hospital manda muestras y remedios en cápsulas que viajan por tubos neumáticos. Quien mantiene la red dejó afirmaciones que se quieren usar también en otros hospitales.

1. **La regla.** Sobre las cápsulas de un envío, U(x) significa «x es urgente» y D(x), «x es delicada». La nota dice: «Si ninguna cápsula urgente es delicada y hay al menos una urgente, entonces no todas las cápsulas son delicadas». Escribila con cuantificadores, decí qué tendría que pasar en un envío para que falle y decidí si vale en todos.
2. **Las prioridades.** «x llegó antes que y» y «x pesa menos que y» son dos relaciones entre las cápsulas que esperan, y las dos son transitivas. La nota propone: «x tiene prioridad sobre y si x llegó antes que y o x pesa menos que y. Como las dos relaciones son transitivas, la prioridad también». Decidí si la prioridad es transitiva en cualquier espera. Después decidí lo mismo si se cambia «o» por «y».
3. **La presión.** Se mide una presión cada hora. La medición 1 da 10 y la medición 2 da 16. Desde la 3, cada una es el promedio de las dos anteriores. La nota dice: «Todas las mediciones quedan entre 10 y 16, incluidos los extremos». Decidí si vale para todo n ≥ 1 y demostralo o refutalo.
4. **La red.** Estas son las aristas, en el orden de los renglones:

    ```text
    guardia → laboratorio
    laboratorio → central
    central → quirófano
    central → archivo
    quirófano → laboratorio
    farmacia → central
    depósito → farmacia
    depósito → archivo
    cocina → depósito
    ```

    Mostrá un camino de guardia a archivo y decí su largo. Después leé la nota: «Todo recorrido de guardia a farmacia pasa por central. Por eso, una cápsula puede ir de guardia a farmacia si se la manda por central». Decidí si la primera oración es verdadera y si la segunda lo es.
5. **La búsqueda.** Un programa busca desde dos orígenes sin borrar las marcas en el medio:

    ```text
    buscar(v):
        marcar v
        para cada arista v → w, en el orden de los renglones:
            si w no está marcado:
                padre(w) ← v
                buscar(w)

    buscar(guardia)
    si depósito no está marcado:
        buscar(depósito)
    ```

    La nota dice que al terminar están marcadas exactamente las estaciones a las que se llega desde guardia o desde depósito, y que eso vale en cualquier red con esas dos estaciones. Decidí si lo usarías para eso y defendelo con un argumento. Después predecí, para la red de la pregunta 4: si se busca primero desde depósito y después desde guardia, ¿cambian las estaciones marcadas?, ¿cambian el total de llamadas a `buscar` y el total de aristas miradas? Escribí los números de los dos órdenes, con su motivo, antes de leer «Para comparar».

### Para comparar (A2)

**Dato de los dos órdenes.** Se corrió el programa en los dos órdenes. Las dos veces marcó las mismas 7 estaciones, con 7 llamadas y 8 aristas miradas en total. ¿Acertaste? Explicá la diferencia o la coincidencia y qué no demuestra este dato.

- **La regla.** Es (∀x (U(x) → ¬D(x)) ∧ ∃x U(x)) → ¬∀x D(x). Falla si ninguna urgente es delicada, hay una urgente y todas son delicadas. Vale en todos los envíos. Sea c una cápsula urgente, que existe por la segunda parte. Por la primera, c no es delicada. Entonces no todas son delicadas.
  - Otra manera: si todas fueran delicadas, la urgente que existe sería urgente y delicada, contra la primera parte.
  - **No puede faltar:** la cápsula urgente que existe por hipótesis, y la primera parte aplicada a esa misma cápsula, de forma directa o para llegar a una contradicción.
  - **Para destacado:** sin «hay al menos una urgente» deja de valer. En un envío con una sola cápsula, delicada y no urgente, la primera parte vale por antecedente falso y todas son delicadas.
- **Las prioridades.** Con «o», no siempre es transitiva. Tres cápsulas alcanzan:

    | Cápsula | Orden de llegada | Peso |
    |---|---|---|
    | a | 2 | 3 |
    | b | 3 | 1 |
    | c | 1 | 2 |

  - a tiene prioridad sobre b porque llegó antes, y b sobre c porque pesa menos. Pero a no tiene prioridad sobre c: llegó después y pesa más.
  - Otra manera, con dos cápsulas: a llegó antes que b y b pesa menos que a. a tiene prioridad sobre b y b sobre a, pero a no la tiene sobre sí misma.
  - Con «y», siempre es transitiva. Si a llegó antes que b y pesa menos, y b llegó antes que c y pesa menos, entonces a llegó antes que c, por la transitividad de la primera, y pesa menos que c, por la de la segunda.
  - **No puede faltar:** en la primera, dos prioridades seguidas que valen y las dos razones por las que falta la que pide la transitividad; en la segunda, elementos cualesquiera y cada transitividad usada por separado.
  - **Para destacado:** con «y» hacen falta las dos transitividades. Si a, b y c llegaron en ese orden y la segunda relación fuera solo {(a, b), (b, c)}, la prioridad sería {(a, b), (b, c)}: le falta (a, c).
- **La presión.** Vale. Sea p₁ = 10, p₂ = 16 y pₙ = (pₙ₋₁ + pₙ₋₂)/2 para n ≥ 3.
  - Casos base: 10 y 16 están entre 10 y 16.
  - Paso: sea k ≥ 2 y supongamos que p₁, …, pₖ están entre 10 y 16. La suma pₖ + pₖ₋₁ está entre 20 y 32, así que pₖ₊₁, que es la mitad, está entre 10 y 16.
  - Otra manera: demostrar la fórmula pₙ = 14 − 4 · (−1/2)ⁿ⁻¹. La parte que cambia va de −4 a 2, así que pₙ está entre 10 y 16.
  - Las primeras son 10, 16, 13, 14,5 y 13,75.
  - **No puede faltar:** los dos casos base y una hipótesis que cubra las **dos** mediciones anteriores, o la fórmula demostrada y por qué deja todo entre 10 y 16. Con la hipótesis solo sobre pₖ, no se sabe nada de pₖ₋₁.
  - **Para destacado:** el 10 y el 16 podrían ser otros números. El mismo paso demuestra que todas quedan entre la menor y la mayor de las dos primeras.
- **La red.** Un camino es guardia → laboratorio → central → archivo, de largo 3. La primera oración es verdadera y la segunda, falsa.
  - Sea C = {guardia, laboratorio, central, quirófano, archivo}. Las aristas que empiezan en un nodo de C son guardia → laboratorio, laboratorio → central, central → quirófano, central → archivo y quirófano → laboratorio. Todas terminan en C, así que de C no sale ninguna. Un recorrido que empieza en guardia no sale nunca de C, y farmacia no está en C.
  - Como no hay ningún recorrido de guardia a farmacia, «todo recorrido de guardia a farmacia pasa por central» no tiene contraejemplo: es verdadera sin que exista ninguno. Por eso no permite concluir que se llega.
  - **No puede faltar:** un conjunto con guardia y sin farmacia del que no sale ninguna arista, o la búsqueda completa desde guardia con todas sus aristas miradas; y que la primera oración no afirma que haya un recorrido. Que la única arista a farmacia sale de depósito también sirve, si seguís hacia atrás hasta mostrar que a depósito solo llega cocina y a cocina, nadie.
  - **Para destacado:** una arista nueva cambiaría el dictamen, por ejemplo central → farmacia o archivo → depósito.
- **La búsqueda.** Sirve para eso, en cualquier red. Hay que mostrar dos cosas.
  - Todo lo marcado es alcanzable desde alguno de los dos: cada llamada nueva sale de un origen o sigue una arista desde un nodo marcado.
  - Todo lo alcanzable queda marcado. Los dos orígenes quedan marcados. Supongamos que hay un recorrido desde uno de ellos hasta una estación sin marcar, y sea w la primera sin marcar del recorrido. No es el origen, así que tiene una anterior, v, marcada. La llamada `buscar(v)`, sea de la primera búsqueda o de la segunda, miró la arista v → w. Si w no estaba marcada, la marcó en ese momento. Contradicción.
  - Desde guardia hay 5 llamadas y 5 aristas miradas; depósito agrega 2 llamadas (depósito y farmacia) y 3 aristas. En el otro orden, depósito hace 6 llamadas y mira 7 aristas, y guardia agrega 1 y 1. Los totales son 7 y 8 porque cada estación marcada recibe una sola llamada y su lista se mira una sola vez.
  - **No puede faltar:** que todo lo marcado es alcanzable desde alguno de los dos orígenes; que la segunda búsqueda no pierde nada al saltear lo ya marcado, porque la lista de cada nodo marcado se mira entera; y tu predicción escrita antes del dato.
  - **Para destacado:** el dato es de una red y dos órdenes, así que no demuestra que valga en cualquiera: eso lo hace el argumento. Además, las marcas no dicen desde cuál de los dos orígenes se llega.

---

## Caso B · El juego de mesa

Un grupo prueba un juego de mesa y su aplicación. Quien escribió la aplicación defiende varias afirmaciones sobre el juego.

1. **La regla.** R significa «la carta es roja», A, «la carta es un as» y N, «tirás de nuevo». El reglamento dice (R ∨ A) → N. La aplicación usa (R → N) ∨ (A → N). Quien la escribió afirma: «Dicen lo mismo: solo repartí la flecha». Escribí cuándo falla cada una y decidí si son equivalentes.
2. **Las cartas.** «x le gana a y» es una relación Q en el conjunto de las cartas del juego. La aplicación define otra: «x le gana de rebote a z» si hay una carta y con x Q y e y Q z. Quien la escribió afirma dos cosas, para cualquier juego de cartas: (i) «si "le gana a" es transitiva, "le gana de rebote a" también» y (ii) «si "le gana de rebote a" es transitiva, "le gana a" también». Decidí cada una.
3. **El tablero redondo.** Un tablero circular tiene 7 casillas, numeradas de 0 a 6. La ficha empieza en la 0. En el turno 1 avanza 1 casilla; en el turno 2, 2; en el turno n avanza n, y después de la 6 sigue la 0. La aplicación jugó 20 turnos y quien la escribió afirma: «La ficha nunca termina un turno en la 2, la 4 ni la 5». Decidí si vale para todo n ≥ 1 y demostralo o refutalo.
4. **El mapa.** El otro tablero es un mapa. Estos son sus pasajes, de un solo sentido, en el orden de los renglones:

    ```text
    faro → muelle
    muelle → bosque
    bosque → faro
    faro → cueva
    cueva → mina
    mina → puente
    puente → faro
    ```

    Mostrá un camino de muelle a mina y decí su largo. Después decidí: «Desde cualquier lugar se llega a cualquier otro». Tu argumento tiene que cubrir todos los pares.
5. **La búsqueda.** Para recorrer cualquier mapa, la aplicación usa este programa, sin marcas. Se empieza con `buscar(faro, ninguno)`:

    ```text
    buscar(v, desde):
        para cada pasaje v → w, en el orden de los renglones:
            si w es distinto de desde:
                buscar(w, v)
    ```

    Quien lo escribió afirma: «Termina siempre, porque nunca vuelve al lugar del que acaba de venir». Decidí si lo usarías y defendelo con la traza en el mapa de la pregunta 4 o con un argumento. Después predecí qué pasa si el mapa se cambia por este, con pasajes de ida y vuelta: ¿termina?, ¿cuántas llamadas a `buscar` hace? Escribí la predicción con su motivo antes de leer «Para comparar».

    ```text
    faro → muelle
    muelle → faro
    muelle → bosque
    bosque → muelle
    muelle → cueva
    cueva → muelle
    ```

### Para comparar (B)

**Dato del mapa nuevo.** Se corrió el programa en el mapa de ida y vuelta. Terminó después de 4 llamadas, en este orden: faro, muelle, bosque, cueva. ¿Acertaste? Explicá la diferencia o la coincidencia y qué no demuestra este dato.

- **La regla.** No son equivalentes. El reglamento falla cuando la carta es roja o es un as y no tirás de nuevo: (R ∨ A) ∧ ¬N. La de la aplicación falla solo si fallan las dos partes: R ∧ A ∧ ¬N. Con una carta roja que no es un as y sin tirar de nuevo (R = V, A = F, N = F), el reglamento da F. La aplicación da V, porque A → N tiene el antecedente falso.
  - **No puede faltar:** una fila en la que dan distinto, con el valor de las dos fórmulas calculado.
  - **Para destacado:** hay exactamente dos filas así, VFF y FVF, y en las dos falla el reglamento y no la aplicación. Si se cumple el reglamento, se cumple la aplicación; al revés, no. Una regla equivalente al reglamento es (R → N) ∧ (A → N).
- **Las cartas.** (i) vale y (ii) no.
  - (i) Supongamos que Q es transitiva, que x le gana de rebote a y y que y le gana de rebote a z. Hay cartas u y v con x Q u, u Q y, y Q v y v Q z. Como Q es transitiva, x Q y e y Q z. Entonces x le gana de rebote a z, con y en el medio. Otra manera: Q transitiva es Q ∘ Q ⊆ Q, y entonces (Q ∘ Q) ∘ (Q ∘ Q) ⊆ Q ∘ Q.
  - (ii) Con tres cartas, Q = {(a, b), (b, c)}. El único par de rebote es (a, c). Esa relación es transitiva, porque no tiene dos pares seguidos. Q no lo es: tiene (a, b) y (b, c), y le falta (a, c).
  - **No puede faltar:** en (i), las cartas del medio de cada rebote y el uso de que Q es transitiva para mostrar que una misma carta queda en el medio entre x y z: que x le gana a esa carta y esa carta le gana a z. Sirve la carta y; también, la u o la v. Con x Q z solo no alcanza. También vale la cuenta con conjuntos completa; en (ii), los pares de Q, los de rebote y el par que falta.
  - **Para destacado:** en (i) no se puede sacar la hipótesis. Con Q = {(a, b), (b, c), (c, d), (d, e)}, los pares de rebote son (a, c), (b, d) y (c, e), y falta (a, e).
- **El tablero redondo.** Vale, pero los 20 turnos solos no lo demuestran. Después del turno n, la ficha está en el resto de 1 + 2 + ⋯ + n al dividir por 7.
  - Los siguientes siete turnos suman (n + 1) + (n + 2) + ⋯ + (n + 7) = 7n + 28 = 7(n + 4), un múltiplo de 7. Entonces la posición después del turno n + 7 es la misma que después del turno n.
  - Las posiciones después de los turnos 1 a 7 son 1, 3, 6, 3, 1, 0 y 0. Ninguna es 2, 4 ni 5. Por inducción fuerte con esos siete casos base, ninguna posición lo es.
  - Otra manera: recorrer las siete clases de n módulo 7. Módulo 7, 4 · 2 ≡ 1, así que la posición es ≡ 4 · n(n + 1). Para n ≡ 0, 1, 2, 3, 4, 5 y 6 da 0, 1, 3, 6, 3, 1 y 0.
  - **No puede faltar:** por qué las posiciones se repiten cada siete turnos, con las siete primeras calculadas; o las siete clases de n módulo 7, con sus cuentas y por qué alcanzan; u otro argumento que cubra todos los n. «Se ve que se repite» en 20 turnos no alcanza.
  - **Para destacado:** depende del 7. En un tablero de 8 casillas, las posiciones después de los turnos 0 a 7 son 0, 1, 3, 6, 2, 7, 5 y 4: aparecen todas.
- **El mapa.** Un camino es muelle → bosque → faro → cueva → mina, de largo 4. La afirmación vale.
  - Desde cada lugar se llega a faro: muelle → bosque → faro y cueva → mina → puente → faro pasan por todos los demás. Y desde faro se llega a cada uno: faro → muelle → bosque y faro → cueva → mina → puente. Para ir de un lugar x a otro y, se va de x a faro y de faro a y.
  - Otra manera: el recorrido faro → muelle → bosque → faro → cueva → mina → puente → faro pasa por todos y vuelve al principio. Dándole dos vueltas, después de cualquier lugar aparece cualquier otro.
  - **No puede faltar:** algo que cubra todos los pares: pasar por faro, con la llegada desde todos y la salida hacia todos; un recorrido cerrado que los incluya a todos; o las seis búsquedas. Mostrar algunos pares, o solo que desde faro se llega a todos, no alcanza.
  - **Para destacado:** si se cierra cualquiera de los siete pasajes, deja de valer. Por ejemplo, sin mina → puente no se sale de {cueva, mina} ni se llega a puente.
- **La búsqueda.** No termina siempre. En el mapa de la pregunta 4: faro, muelle, bosque, faro. En esa segunda llamada a faro se viene de bosque, y muelle es distinto de bosque, así que vuelve a llamar a muelle desde faro, igual que al principio, y sigue dando la misma vuelta. No volver al lugar anterior evita ir y venir por un pasaje, pero no evita un ciclo de tres.
  - En el mapa de ida y vuelta: `buscar(faro, ninguno)` llama a muelle; desde muelle se saltea faro y se llama a bosque y a cueva; en cada uno, el único pasaje vuelve a muelle y se saltea. Son 4 llamadas y termina.
  - **No puede faltar:** una vuelta que se repite, con los lugares nombrados y sin ningún paso que vuelva al anterior, en este mapa o en otro que des completo, o el argumento de que se llega a una llamada igual a otra que todavía no terminó; y tu predicción escrita antes del dato. Decir que no hay marcas no alcanza: en el mapa nuevo tampoco hay y termina.
  - **Para destacado:** que termine en este mapa no arregla el programa: el otro sigue siendo un contraejemplo. Con las marcas de la clase 13, termina en cualquier mapa finito.

---

## Caso B2 · Variante (otro día)

En un campamento hay reglas, juegos y senderos. Quienes lo coordinan discuten varias afirmaciones y te piden que las revises.

1. **La regla.** L significa «llueve», A, «suena el aviso» y G, «vamos a la carpa grande». El reglamento dice (L ∧ A) → G. Alguien lo reescribió como (L → G) ∨ (A → G) y otra persona protesta: «Cambió el sentido: la nueva se conforma con que valga una de las dos, así que pide menos». Escribí cuándo falla cada una y decidí si son equivalentes.
2. **Los regalos.** En un juego, cada persona del grupo P le hace un regalo a una sola persona del grupo: f(x) es quien recibe el regalo de x. La única regla es esta: si x le regala a y, entonces y le regala a x. Es decir, f(f(x)) = x para todo x. Se afirman dos cosas, para cualquier grupo finito: (i) «así cada persona recibe exactamente un regalo» y (ii) «si cada persona recibe exactamente un regalo, entonces se cumplió la regla». Decidí cada una y nombrá qué propiedad de f pide «recibe exactamente un regalo».
3. **Las fichas.** Dos equipos empiezan con 1 ficha cada uno. En cada ronda, el equipo rojo multiplica sus fichas por 5 y el azul suma 4 a las suyas. Alguien afirma: «Después de cualquier cantidad de rondas, la diferencia entre rojo y azul es múltiplo de 16». Decidí si vale para todo n ≥ 0 rondas y demostralo o refutalo.
4. **Los senderos.** Son de un solo sentido. Estas son las aristas, en el orden de los renglones:

    ```text
    arco → río
    arco → loma
    río → fogón
    loma → fogón
    loma → arco
    fogón → cabaña
    cabaña → mirador
    mirador → fogón
    ```

    Mostrá un camino de arco a mirador y decí su largo. Después decidí: «De todo puesto sale un sendero y a todo puesto llega uno, así que desde cualquier puesto se llega a cualquier otro». Decí si vale lo que se da como motivo y si vale la conclusión.
5. **La búsqueda.** Un programa revisa los senderos y suena una alarma cada vez que mira una arista que llega a un puesto marcado:

    ```text
    buscar(v):
        marcar v
        para cada arista v → w, en el orden de los renglones:
            si w está marcado:
                sonar la alarma
            si no:
                buscar(w)
    ```

    Se empieza con `buscar(arco)`, sin nada marcado. Se afirman dos cosas, para cualquier red de senderos: (i) «si la alarma suena, hay un ciclo» y (ii) «si la alarma no suena, ningún puesto al que se llega desde arco está en un ciclo». Decidí cada una y defendela con una red o con un argumento. Después predecí: si se cierran loma → arco y mirador → fogón, ¿cuántas veces suena la alarma?, ¿queda algún ciclo? Escribí la predicción con su motivo antes de leer «Para comparar».

### Para comparar (B2)

**Dato de los senderos cerrados.** Se corrió el programa sin loma → arco ni mirador → fogón. Visitó arco, río, fogón, cabaña, mirador y loma, y la alarma sonó una vez, al mirar loma → fogón. ¿Acertaste? Explicá la diferencia o la coincidencia y qué no demuestra este dato.

- **La regla.** Son equivalentes. El reglamento falla solo cuando llueve, suena el aviso y no vamos a la carpa: L = V, A = V, G = F. La nueva es una disyunción: falla solo si fallan L → G y A → G a la vez, y eso pide L = V, A = V y G = F. Fallan en la misma fila, así que en las otras siete las dos dan V.
  - Otra manera: la tabla de ocho filas, con las dos columnas iguales. También con equivalencias: las dos son ¬L ∨ ¬A ∨ G.
  - **No puede faltar:** las ocho filas cubiertas, con la tabla, con el argumento de cuándo falla cada una o con equivalencias paso a paso. Una fila en la que coinciden no demuestra la equivalencia.
  - **Para destacado:** si el reglamento dijera (L ∨ A) → G, la nueva no sería equivalente. Con L = V, A = F y G = F, esa regla da F y la nueva da V.
- **Los regalos.** «Recibe exactamente un regalo» pide que f sea biyectiva. (i) vale y (ii) no.
  - (i) Inyectiva: si f(x) = f(y), aplicando f a los dos lados queda f(f(x)) = f(f(y)), es decir, x = y. Nadie recibe dos. Sobreyectiva: dada una persona y, la persona f(y) le regala a f(f(y)) = y. Nadie queda sin regalo. Otra manera: si (x, y) ∈ f, entonces (y, x) ∈ f. Así, f⁻¹ = f, que es una función, y una función cuya inversa es función es biyectiva.
  - (ii) Tres personas en ronda: f(a) = b, f(b) = c y f(c) = a. Cada una recibe exactamente un regalo, pero f(f(a)) = c, distinta de a.
  - **No puede faltar:** en (i), que nadie recibe dos y que nadie queda sin regalo, con el uso de f(f(x)) = x, o que f es su propia inversa y por eso es biyectiva; en (ii), una f completa, que cada persona recibe uno y una x con f(f(x)) ≠ x. En un grupo finito, demostrar una mitad de (i) alcanza si decís por qué: con tantos regalos como personas, una mitad da la otra.
  - **Para destacado:** sin la regla, (i) no se puede asegurar. Con f(a) = b, f(b) = a y f(c) = a, a recibe dos regalos y c, ninguno: falla f(f(c)) = c.
- **Las fichas.** Vale. Después de n rondas, el rojo tiene 5ⁿ y el azul, 4n + 1. Hay que ver que 5ⁿ − 4n − 1 es múltiplo de 16.
  - Caso base: con n = 0, 1 − 0 − 1 = 0 = 16 · 0.
  - Paso: sea k ≥ 0 y supongamos 5ᵏ − 4k − 1 = 16j, con j entero. Entonces 5ᵏ = 16j + 4k + 1 y 5ᵏ⁺¹ − 4(k + 1) − 1 = 5(16j + 4k + 1) − 4k − 5 = 80j + 16k = 16(5j + k).
  - Otra manera: 5ᵏ⁺¹ − 5ᵏ = 4 · 5ᵏ, así que la diferencia crece 4 · 5ᵏ − 4 = 4(5ᵏ − 1). Como 5 ≡ 1 (mod 4), 5ᵏ − 1 es múltiplo de 4 y lo que crece es múltiplo de 16.
  - Otra manera: módulo 16, 5⁴ = 625 ≡ 1, así que las potencias de 5 se repiten cada cuatro: 1, 5, 9 y 13. Y 4n + 1 da 1, 5, 9 y 13 y también se repite cada cuatro, porque 4(n + 4) ≡ 4n.
  - Las primeras diferencias son 0, 0, 16, 112 y 608.
  - **No puede faltar:** el paso para un k cualquiera, con el renglón en que se usa la hipótesis y el 16 a la vista como factor; o las cuatro clases de n módulo 4 y por qué alcanzan; u otro argumento que cubra todos los n. Cinco rondas calculadas no son una demostración.
  - **Para destacado:** el argumento usa que el azul suma 4. Si sumara 3, después de una ronda la diferencia sería 5 − 4 = 1, que no es múltiplo de 16.
- **Los senderos.** Un camino es arco → río → fogón → cabaña → mirador, de largo 4; por loma también da 4. El motivo vale y la conclusión no.
  - El motivo: arco, río, loma, fogón, cabaña y mirador aparecen todos a la izquierda y a la derecha de alguna arista.
  - La conclusión falla: sea C = {fogón, cabaña, mirador}. Las aristas que empiezan en un nodo de C son fogón → cabaña, cabaña → mirador y mirador → fogón. Todas terminan en C, así que de C no sale ninguna. Desde fogón no se llega, por ejemplo, a arco.
  - Otra manera, hacia atrás: a arco solo llega una arista desde loma, y a loma, solo una desde arco. Ningún otro puesto llega a esos dos.
  - **No puede faltar:** la decisión sobre el motivo, con los seis puestos revisados; dos puestos nombrados y el conjunto del que no sale ninguna arista, la búsqueda completa desde el primero o el argumento hacia atrás hasta que no aparezcan puestos nuevos. «No encontré cómo» no alcanza.
  - **Para destacado:** una arista nueva haría verdadera la conclusión, por ejemplo mirador → loma o fogón → arco. ¿Por qué mirador → río no alcanza?
- **La búsqueda.** (i) es falsa y (ii) vale.
  - (i) Alcanza una red sin ciclos con dos caminos que se juntan: arco → río, arco → loma, río → fogón y loma → fogón. Al mirar loma → fogón, fogón ya está marcado y suena. El dato muestra lo mismo: sonó una vez y ya no queda ningún ciclo.
  - (ii) Demostración: supongamos que un puesto alcanzable desde arco está en un ciclo. Entonces todos los del ciclo son alcanzables, y la búsqueda los marca a todos. Sea v el primero del ciclo que se marca y sea u el anterior a v en el ciclo, el que tiene la arista u → v. Cuando `buscar(u)` mira esa arista, v ya está marcado, y la alarma suena. Entonces, si no suena, no hay ciclo. Otra manera: si no suena, cada arista mirada llega a un puesto que se marca después. En un ciclo de puestos alcanzables, cada uno se marcaría después que el anterior y el primero, después que sí mismo.
  - Sin los senderos cerrados, sonaba tres veces: en mirador → fogón, en loma → fogón y en loma → arco.
  - **No puede faltar:** en (i), una red sin ciclos y la arista que hace sonar la alarma; en (ii), por qué una arista del ciclo llega a un puesto ya marcado, o por qué sin alarma el orden en que se marcan impide que haya un ciclo; y tu predicción escrita antes del dato.
  - **Para destacado:** el dato refuta (i), pero no demuestra (ii): es una sola red, y ahí la alarma sonó.
