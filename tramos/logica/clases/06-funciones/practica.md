**Ayuda permitida:** sin ayuda en el primer intento de cada bloque, con papel y esta consigna. Al cerrar cada bloque, documentación: las secciones de *Discrete Mathematics* de Levin y de *Sets, Logic, Computation* que se indican, en inglés, recién después de anotar qué esperás encontrar.

# ¿De cada entrada sale una sola imagen?

Antes de decidir, anotá qué esperás. Antes de abrir una corrección del libro o la resolución, anotá qué esperás que confirme. Conservá los intentos aunque los corrijas. En cada bloque dejá escrito qué fila, qué columna o qué preimagen decide cada respuesta.

## Las funciones en el libro (35 min)

Abrí [Discrete Mathematics: An Open Introduction, §5.2](https://discrete.openmathbooks.org/dmoi4/sec_structures-functions.html), de Oscar Levin. Leé desde el principio hasta el ejemplo 5.2.3 y después la subsección *Surjections, Injections, and Bijections*. El libro escribe una función chica en dos renglones (*two-line notation*): cada entrada arriba y su imagen abajo. Es la tabla de esta clase leída por filas. Llama *range* al recorrido, *one-to-one* a la función inyectiva y *onto* a la sobreyectiva.

1. En el ejemplo 5.2.2, el libro muestra que asignarle a cada persona su número de teléfono no es una función, ni en una dirección ni en la otra. Para cada dirección, decí cuál de las dos condiciones de la lectura 1 falla y con qué caso lo muestra el libro. ¿Hay otra condición que podría fallar y el libro no menciona?
2. En el ejemplo 5.2.3, la regla h falla por dos razones. Decí cuál es la existencia y cuál la unicidad.
3. Resolvé la pregunta de lectura 2 (*Reading Questions*) con un ejemplo de tres elementos para cada caso que digas que es posible. El libro no publica la respuesta: comprobala con el argumento de las columnas de la lectura 2 y después con la resolución de esta clase.
4. Resolvé los ejercicios 1, 2 y 3 (*Exercises*). Para cada función, anotá en papel la preimagen que refuta cada propiedad o di que recorriste todas las columnas. Después tocá *Activate* y usá la corrección automática con *Check Responses*. Si tocás *Randomize*, el libro cambia los datos; trabajá con los que muestra.

**Para retomar**, guardá tus decisiones con su fila, su columna o su preimagen. Al volver, explicá sin mirar por qué en el ejercicio 2 una función inyectiva tiene que ser también sobreyectiva.

## Números de usuario (45 min)

Caso ficticio. En un sistema de prueba, cada archivo guarda el número de su dueño, no su nombre. Para mostrar el nombre del dueño, el sistema busca el número en una planilla. Los usuarios son U = {lucas, mía, nahuel, olivia, pablo} y los números, N = {1000, 1001, 1002, 1003}.

| usuario | número |
|---|---|
| lucas | 1000 |
| mía | 1001 |
| nahuel | 1002 |
| olivia | 1001 |
| pablo | (todavía no tiene) |

Antes de calcular, predecí si la planilla va a poder leerse al revés, del número al nombre, y cuántos cambios va a necesitar.

1. Escribí la planilla como un conjunto de pares u. ¿Es u una función de U en N? Nombrá el elemento que lo decide.
2. A pablo le asignan el 1003. Armá la tabla de u, con una fila por usuario y una columna por número. Escribí u⁻¹(y) para cada y de N y decidí si u es inyectiva y si es sobreyectiva.
3. Un archivo tiene como dueño al 1001. ¿Qué nombre debería mostrar el sistema? ¿Qué condición le falla a la relación inversa para ser una función de N en U?
4. Buscá el cambio más chico que haga que la relación inversa sea una función. Antes de buscarlo, anotá si creés que alcanza con cambiar un número dentro de N. Escribí la inversa como conjunto de pares y comprobá con su tabla que cada fila tiene un solo ✓.
5. Con N de cuatro números, ¿puede existir alguna función inyectiva de U en N? Justificalo sin probar casos.

**Para retomar**, guardá la tabla y la inversa del paso 4. Al volver, explicá sin mirar por qué el paso 4 no se resuelve cambiando el número de olivia por otro de N.

## Encadenar funciones (40 min)

Si f: A → B y g: B → C son funciones, su **composición** (*composition*) es la función g ∘ f: A → C con (g ∘ f)(x) = g(f(x)): primero se aplica f y después g. La que se aplica primero queda a la derecha. Como pares, (x, z) está en g ∘ f si hay un y con (x, y) en f e (y, z) en g. Son los pares a dos pasos de la clase 05, ahora con una flecha de cada relación.

**Ejemplo resuelto.** Con f(1) = b y g(b) = 5, (g ∘ f)(1) = g(f(1)) = g(b) = 5: el par (1, b) de f y el par (b, 5) de g dan el par (1, 5) de g ∘ f.
Se lee de derecha a izquierda: primero f, que está a la derecha, y después g, aunque g se escriba primero.

Seguí con el sistema de prueba. Después del arreglo, los números son N' = {1000, 1001, 1002, 1003, 1004} y la función que da el nombre de cada número es

nombre = {(1000, lucas), (1001, mía), (1002, nahuel), (1003, pablo), (1004, olivia)}.

Hay cuatro archivos, K = {a1, a2, a3, a4}, y la función dueño: K → N' es dueño = {(a1, 1000), (a2, 1004), (a3, 1001), (a4, 1000)}.

1. Antes de calcular, predecí si nombre ∘ dueño va a ser inyectiva. Calculala como conjunto de pares y decí con palabras qué hace.
2. Decidí si nombre ∘ dueño es inyectiva y si es sobreyectiva sobre U, con la preimagen que decide cada una. nombre es biyectiva: ¿por qué la composición no lo es?
3. ¿Tiene sentido dueño ∘ nombre? Explicá qué haría falta.
4. Resolvé el ejercicio 20 de [Levin, §5.2](https://discrete.openmathbooks.org/dmoi4/sec_structures-functions.html). En las dos primeras preguntas, si la respuesta es sí, demostralo siguiendo un elemento cualquiera, como en la clase 04. En las dos últimas, dá un ejemplo chico para lo que no se puede asegurar.

Las dos primeras preguntas del ejercicio 20 son los problemas 3.5 y 3.6 de [Sets, Logic, Computation](https://slc.openlogicproject.org/), cap. 3. Ni Levin ni ese libro publican soluciones: comprobá cada ejemplo recorriendo sus pares y después contrastá con la resolución de esta clase.

**Para retomar**, guardá la composición y los ejemplos del punto 4. Al volver, rehacé sin mirar el ejemplo de la tercera pregunta.

## Un dictamen sobre los códigos de descarga (45 min)

Caso ficticio. Un servidor de descargas de prueba guarda 250 archivos. Para cada uno, un programa calcula a partir de su contenido un checksum (código de verificación) de dos cifras, de 00 a 99. La responsable tiene esta muestra de seis archivos.

| archivo | código |
|---|---|
| informe.pdf | 41 |
| informe-v2.pdf | 17 |
| fotos.zip | 41 |
| backup.tar | 08 |
| clave.txt | 17 |
| notas.md | 63 |

Un compañero preparó estas afirmaciones para la responsable.

- (i) «Que informe.pdf y fotos.zip tengan el mismo código no impide que la tabla sea una función: cada archivo tiene un solo código.»
- (ii) «La función no es inyectiva, porque hay códigos, como el 00, que no le corresponden a ningún archivo de la muestra.»
- (iii) «Si bajo clave.txt y su código da 17, tengo exactamente el clave.txt del servidor.»
- (iv) «Con códigos de tres cifras, de 000 a 999, cada código identificaría un solo archivo, porque habría más códigos que archivos.»

Redactá un dictamen. Para cada afirmación, decidí si la conclusión es verdadera y si la razón que da la sostiene. Justificalo con filas, columnas y preimágenes de la tabla. Escribí la preimagen de cada código que aparece en la muestra y decidí si la función de los seis archivos en {00, …, 99} es inyectiva y si es sobreyectiva. Decí cuántos códigos de la muestra, como mínimo, habría que cambiar para que sea inyectiva. Decí también si se puede asegurar que dos de los 250 archivos comparten código aunque en la muestra no hubiera ningún choque. Otra persona tiene que poder comprobar cada respuesta con la tabla. Cerrá con lo que la tabla no demuestra: qué haría falta revisar fuera de ella para confiar en que un código que coincide garantiza el archivo.

**Para retomar**, guardá el dictamen y las predicciones de los cuatro bloques. Transcribí tus resultados en la entrega de práctica. Después de comparar con la resolución, marcá la primera diferencia y rehacé ese razonamiento. Si todo coincide, agregá a la muestra un séptimo archivo sin romper la inyectividad que lograste y explicá por qué con 101 archivos ya no se podría.

> **Fuentes de los cuatro bloques.** El primero y el punto 4 del tercero remiten a Oscar Levin, [Discrete Mathematics: An Open Introduction, 4.ª ed., §5.2](https://discrete.openmathbooks.org/dmoi4/sec_structures-functions.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): solo se enlaza y no se copian sus ejemplos ni sus ejercicios. La definición de composición del tercero es una adaptación de Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), §3.5 (definición 3.21), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), con la traducción y la relación con los pares a dos pasos, que el libro plantea en el problema 3.7. El segundo bloque, los puntos 1 a 3 del tercero y el cuarto bloque son casos propios y ficticios.
