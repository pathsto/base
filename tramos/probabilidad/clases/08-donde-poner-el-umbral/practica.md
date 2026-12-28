# Elegí el umbral de un filtro de mensajes (97 min)

Sin las partes optativas, la práctica suma 97 minutos. La parte 1 y una sección al final de la parte 4 son **optativas** y agregan 33. Lo demás de la clase se hace entero sin ellas.

**Ayuda permitida: sin ayuda, con papel y calculadora común.** En la parte 1 se abre un artículo, después de anotar tu respuesta. Podés cortar entre una parte y otra.

Los mensajes, los puntajes, los costos y las tasas son **ficticios**.

## 1. Optativa: qué error preferís evitar (15 min)

**Esta parte es optativa.** Si la salteás, no ves dos ejemplos de salud donde conviene evitar errores distintos. La primera y la segunda lectura ya dicen cómo se decide: pasá a la parte 2.

Estas dos situaciones están resumidas de Wikipedia. Son ejemplos para pensar el umbral, no consejos médicos.

- **A.** Un resultado positivo lleva a operar a la persona.
- **B.** Hay una epidemia y un resultado positivo lleva a aislar a la persona, para que no contagie.

1. Para cada una, anotá qué error querés evitar más, el falso positivo o el falso negativo, y si eso empuja el umbral hacia arriba o hacia abajo.
2. Abrí [Sensibilidad y especificidad](https://es.wikipedia.org/wiki/Sensibilidad_y_especificidad) y leé los dos últimos párrafos de «Punto de corte». *Sensible* (*sensitive*) quiere decir que avisa en la mayoría de los casos que tienen lo que se busca. *Específica* (*specific*), que no avisa en la mayoría de los que no lo tienen. ¿Cuál de las dos crece cuando subís el umbral? Compará con lo que anotaste.
3. El artículo dice que en clínica una especificidad de más del 80 % se considera buena. Con lo que leíste en esta clase, ¿qué dos datos faltan para saber si alcanza en un caso dado?

Podés saltear las curvas ROC. Si la página no abre, contestá 1 y 3 y seguí: el resto de la práctica no la necesita.

**Para retomar:** guardá tus respuestas.

## 2. Contar con tres umbrales (20 min)

Una cooperativa recibe consultas por mensaje. Un filtro le pone a cada mensaje un puntaje de 0 a 100: más alto, más parecido a una estafa. La regla es **avisar si el puntaje es mayor o igual al umbral**.

Para probarlo, juntaron 10 estafas y 10 mensajes legítimos. Dos personas leyeron cada uno y lo clasificaron.

| Mensaje | Puntaje | Es |
|---|---|---|
| 1 | 44 | legítimo |
| 2 | 76 | estafa |
| 3 | 18 | legítimo |
| 4 | 50 | estafa |
| 5 | 61 | legítimo |
| 6 | 30 | estafa |
| 7 | 91 | estafa |
| 8 | 6 | legítimo |
| 9 | 36 | legítimo |
| 10 | 70 | estafa |
| 11 | 25 | legítimo |
| 12 | 58 | estafa |
| 13 | 30 | legítimo |
| 14 | 97 | estafa |
| 15 | 47 | legítimo |
| 16 | 41 | estafa |
| 17 | 12 | legítimo |
| 18 | 83 | estafa |
| 19 | 66 | legítimo |
| 20 | 63 | estafa |

1. Antes de contar, anotá cuál de estos umbrales te parece mejor: 30, 50 o 70.
2. Ordená los 20 mensajes por puntaje, de menor a mayor, y marcá las estafas.
3. Contá los falsos positivos y los falsos negativos con cada umbral. Rodeá los mensajes cuyo puntaje es igual a uno de los tres umbrales y anotá qué pasa con ellos.
4. Control: en cada umbral, las estafas con aviso más las estafas sin aviso tienen que dar 10. Lo mismo los legítimos. Si no da, buscá primero en los empates.

**Para retomar:** guardá la lista ordenada y la tabla de errores.

## 3. Sumar los costos (20 min)

| Error | Qué pasa | Costo de más |
|---|---|---|
| Falso positivo | Alguien revisa un mensaje legítimo y lo libera | 5 minutos |
| Falso negativo | Alguien contesta una estafa y hay que arreglar lo que pasó | 40 minutos |

1. Calculá el costo de cada umbral en estos 20 mensajes y elegí uno.
2. Ahora el falso negativo cuesta 5 minutos, igual que el falso positivo. Antes de hacer la cuenta, anotá hacia dónde creés que se mueve la elección. Después calculá.
3. Volvé a los 5 minutos por falso positivo. ¿Cuánto tiene que costar un falso negativo para que el 30 y el 50 cuesten lo mismo?

**Para retomar:** guardá las cuentas.

## 4. Cambiar la tasa base (27 min)

En la prueba, la mitad eran estafas. En la casilla llegan **10 estafas de cada 100 mensajes**. Volvé a los costos de 5 y 40 minutos.

1. Pensá en 1000 mensajes de la casilla. ¿Cuántas son estafas y cuántos, legítimos? ¿A cuántos representa cada estafa de la prueba, y a cuántos cada legítimo?
2. Calculá el costo cada 1000 mensajes con 30, 50 y 70. Elegí.
3. En otra casilla llegan 2 estafas de cada 100 mensajes. Calculá el costo cada 1000 con 30, 50 y 70. ¿Cambia la elección?
4. Escribí qué supone esta cuenta sobre los puntajes de los mensajes que llegan.

**Para retomar:** guardá las dos elecciones.

### Optativa: recorrer todos los umbrales (18 min)

**Esta parte es optativa.** Si la salteás, comparás solo los tres umbrales dados, y no sabés si hay otro mejor. Lo que sigue usa siempre umbrales dados: pasá a la parte 5.

1. Revisá si entre todos los umbrales hay uno mejor. Empezá con umbral 6, que avisa por los 20 mensajes, y calculá su costo cada 1000. Después subí al puntaje siguiente de tu lista. Si el mensaje que dejaste atrás era legítimo, el costo baja; si era una estafa, sube. ¿Cuánto, en cada caso? Si dejás atrás dos mensajes con el mismo puntaje, sumá los dos cambios. Terminá en 98, que no avisa nunca.
2. Control: al llegar a 30, 50 y 70 tenés que tener los costos que ya calculaste, y en 98, el costo de dejar pasar las 100 estafas. Si no coincide, revisá el último mensaje que dejaste atrás.

**Para retomar:** guardá la lista de costos.

## 5. Un caso nuevo (20 min)

Caso **ficticio**. Un hotel tiene un sensor que mide la humedad de las paredes, de 0 a 10. Avisa si la medida es mayor o igual al umbral. Lo probaron en 50 baños: 10 tenían una pérdida de agua y 40 no.

| Umbral | Falsos positivos | Falsos negativos |
|---|---|---|
| 3 | 16 de 40 | 0 de 10 |
| 5 | 6 de 40 | 2 de 10 |
| 7 | 1 de 40 | 6 de 10 |

En el hotel tienen una pérdida 4 de cada 100 baños. Ir a mirar un baño sin pérdida lleva 10 minutos. Una pérdida sin aviso termina en un arreglo que lleva 600 minutos más que si se la encuentra a tiempo.

La gerenta escribe: «Las pérdidas son raras y con el 7 casi no hay avisos falsos. Pongamos 7».

Contestale en 120 palabras como máximo. Decí qué umbral elegís entre los tres, con la cuenta cada 1000 baños, qué dato haría cambiar tu elección y qué no muestran estos números.

## 6. Contrastar (10 min)

En el sitio, pegá tus tablas, tus elecciones y la respuesta a la gerenta. Antes de abrir la resolución, anotá en qué número confiás menos. Después compará.

> **Fuente:** las situaciones A y B están adaptadas de [Sensibilidad y especificidad](https://es.wikipedia.org/wiki/Sensibilidad_y_especificidad), de colaboradores de Wikipedia, versión del 12 de agosto de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen. Lo demás es propio.
