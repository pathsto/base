# Qué números se ajustan

Seguir a `primero` usó muchos números. Solo algunos son **parámetros** (*parameters*): los que están guardados en las tablas y se ajustan al entrenar. Los demás se calculan con cada texto y se descartan.

| Se ajustan | Se calculan cada vez |
| --- | --- |
| El vector de cada token y el de cada lugar | La suma de los dos |
| Las tablas de query, key y value | Las queries, keys y values de cada token, y los pesos de la atención |
| Los pesos y el umbral de cada unidad | Lo que da cada unidad |
| La tabla de salida | Los puntajes y las probabilidades |

Un vector también se puede sacar contando qué palabras aparecen cerca. Acá es un parámetro más: empieza con números cualesquiera y se mueve si eso baja la **sorpresa** (*surprise*), la medida de cuánto se equivoca el modelo. Se mide en bits: si lo que siguió tenía probabilidad 1/2 es 1; con 1/4, 2. En otros textos aparece como *loss* o *cross-entropy*.

## Contar sin olvidarse de nada

Cada tabla tiene filas por columnas. Un 0 guardado en una tabla cuenta, porque al entrenar se puede mover. En un modelo de otro tamaño, con 20 tokens, 8 lugares y vectores de 4 números, las primeras tablas dan:

- vectores: 20 × 4 = 80;
- posiciones: 8 × 4 = 32;
- query: entran 4 números y salen 4, así que 4 × 4 = 16.

En la práctica contás el modelo de `té` y `pan` completo.

El total depende del tamaño de las tablas, no del texto que le des. Con dos palabras o con tres, el modelo es el mismo.

## De este modelo a uno real

La manera de contar es la misma: tabla por tabla, filas por columnas. Cambian los tamaños, y también hay más tablas. En GPT-2 XL, un modelo de 2019 con los tamaños publicados, el vocabulario es de unos 50 000 tokens y cada vector tiene 1600 números. Solo la tabla de vectores tiene unos 80 millones, de un total cercano a 1500 millones. De muchos modelos comerciales esos datos no se publican.

**Tablas que acá no están.** Hay una a la salida de la atención, y otra que lleva lo que dieron las unidades otra vez al largo del vector. La tabla de salida se aplica a ese vector. En algunos modelos es la misma tabla de vectores usada de nuevo, y entonces se cuenta una sola vez.

**Pasos que acá faltan.** Los modelos reales hacen varias atenciones a la vez y apilan muchos bloques de atención y unidades. Dividen las comparaciones por un número fijo, que depende del largo de la key, antes de pasarlas a pesos. Vuelven a sumar la entrada después de las unidades y ajustan la escala de los vectores entre paso y paso. Suelen usar potencias de *e*, un número cercano a 2.718, en lugar de 2, y muchos meten la posición de otra manera.

**Otros nombres.** En otros textos vas a ver *embedding* por el vector de un token, *logits* por los puntajes, *softmax* por pasarlos a partes que suman 1, *ReLU* por el recorte que deja en 0 lo negativo y *bias* por el umbral con el signo cambiado.

## Cuándo cuenta el orden

Suponé que se intercambian dos palabras anteriores a la última. **Sin posición,** cada una lleva la misma key y el mismo value adonde vaya. La query de la última tampoco cambia, así que cada palabra conserva su peso, y una suma da lo mismo en cualquier orden.

**Con posición,** la key y el value de cada palabra pueden depender de su lugar. Entonces los pesos y el promedio pueden cambiar. Que cambien o no depende de las tablas: si la query multiplica por 0 el número donde entró el lugar, esa comparación no lo nota.

## Para llevarte

- La query de un token se compara con las keys, y de ahí salen los pesos. Con esos pesos se promedian los values.
- Con un solo bloque y sin posición, cambiar de orden las palabras anteriores no cambia el resultado de la última.
- Sumar la posición permite que el orden cuente. No asegura que cuente siempre: depende de las tablas.
- Son parámetros los números guardados en las tablas, también los que valen 0. Los pesos de la atención se calculan con cada texto.

> **Fuentes:** el conteo tabla por tabla adapta [Dive into Deep Learning, §5.1.5.2](https://d2l.ai/chapter_builders-guide/model-construction.html), y lo que pasa sin posición, [§10.4.1](https://d2l.ai/chapter_attention/positional-information.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, tamaños y ejemplos propios. El nombre *ReLU* está en [§4.1.2.2](https://d2l.ai/chapter_multilayer-perceptrons/mlp.html) del mismo libro. Los tamaños de GPT-2 XL, que faltan datos de modelos comerciales y las piezas que acá no están salen de [Speech and Language Processing, §§7.1, 7.2, 7.4, 7.5 y 7.8](https://web.stanford.edu/~jurafsky/slp3/), de Dan Jurafsky y James H. Martin, en inglés. Solo enlace. La multiplicación, 50 000 × 1600, es propia.
