# De dónde sale y qué se repite (110 min)

**Ayuda permitida: sin ayuda.** Vas a usar papel, una calculadora común y un dado o seis papelitos. La única página que se abre es la de la parte 1. Podés cortar entre una parte y otra.

Redondeá los porcentajes al entero. Una diferencia de 1 por el redondeo vale.

## 1. Dos definiciones en una página (12 min)

Abrí [Introducción a la ciencia de datos, capítulo 13](https://rafalab.dfci.harvard.edu/dslibro/probabilidad.html) y leé solo el **§13.1.1, «Frecuencia relativa»**. Son tres párrafos. Lo que ahí se llama «evento» es lo que en la lectura llamamos suceso. «Independientemente» quiere decir ahí que lo que sale una vez no cambia lo que sale en otra.

1. El ejemplo de las canicas da un 40 %. ¿Qué frase del texto permite contar 2 de 5? Buscá la condición que tienen que cumplir los cinco resultados.
2. El tercer párrafo define la probabilidad repitiendo. Anotá qué tres cosas pide de esa repetición. ¿Cuál no puede cumplir nadie?
3. ¿Cuál de las dos definiciones usarías para una bolsa que no podés abrir? ¿Por qué?

Si la página no abre, trabajá con este resumen y seguí: una bolsa tiene 2 canicas rojas y 3 azules, y cada una tiene la misma probabilidad de salir; la probabilidad de un suceso también es la proporción de veces que ocurre si se repite infinitas veces, sin que una vez cambie a otra y en las mismas condiciones.

**Para retomar:** guardá las tres respuestas.

## 2. Cuatro fichas (25 min)

Todos los casos son **ficticios**. Para cada uno completá una ficha.

| Renglón | Qué va |
|---|---|
| Suceso | A: «…», con palabras |
| Número | P(A) = … |
| De cada 100 | «… de cada 100 …», diciendo de qué |
| De dónde sale | Simetría, registro, pronóstico o ninguno |
| Qué supone | Qué tiene que ser cierto para que el número sirva |

- **Ficha 1.** Tirás un dado parejo y querés un 6.
- **Ficha 2.** El martes vas a tomar el colectivo de las 8. Te importa que llegue con más de 10 minutos de demora. Este es el registro de los últimos meses:

| Colectivo de las 8 | Viajes anotados | Con más de 10 minutos de demora |
|---|---|---|
| Lunes a viernes | 60 | 18 |
| Sábados | 20 | 2 |
| Todos | 80 | 20 |

- **Ficha 3.** Un servicio meteorológico anuncia 20 % de probabilidad de lluvia para el sábado de 14 a 20 en tu barrio.
- **Ficha 4.** El volante de un club dice: «El domingo tenemos 50 % de probabilidad de ganar, porque se gana o no se gana».

En la ficha 2, explicá qué renglón de la tabla elegiste. En la 4, escribí qué le pedirías al club para poder dar un número.

**Para retomar:** guardá las cuatro fichas.

## 3. Juzgá a quien pronostica (20 min)

Un servicio meteorológico **ficticio** publicó pronósticos para tu barrio. Acá están los 20 días que anunció con 30 % y los 20 que anunció con 70 %. Un punto (•) es un día con lluvia y una raya (–), un día sin lluvia.

- **Anunciados con 30 %:** • – – • – – – – – – • • – – – • – • – •
- **Anunciados con 70 %:** • – • • – – • – • – – • – – • • – – • –

Con 20 casos, el número observado puede apartarse de lo previsto por puro azar, aunque el porcentaje anunciado sea correcto. Esta tabla dice entre qué valores caen más de 90 de cada 100 tandas de 20, si el porcentaje anunciado es correcto. Usala en las partes 3 y 4.

| Probabilidad | Previsto en 20 | Más de 90 de cada 100 tandas dan entre |
|---|---|---|
| 1 de 6 (17 %) | 3,3 | 1 y 6 |
| 30 % | 6 | 3 y 9 |
| 2 de 6 (33 %) | 6,7 | 3 y 10 |
| 50 % | 10 | 6 y 14 |
| 70 % | 14 | 11 y 17 |

Los dos extremos están incluidos: con 30 %, 3 y 9 caen adentro; 2 y 10, afuera. Los rangos se calcularon de forma exacta; cómo se hace esa cuenta no hace falta para esta clase.

1. Antes de contar, mirá las dos filas y anotá cuál te parece peor.
2. Contá los días con lluvia de cada fila y pasalos a «de cada 100».
3. Compará cada número con la tabla. ¿Qué dirías de los «30 %» de este servicio? ¿Y de los «70 %»?
4. El primer día anunciado con 30 % llovió. ¿Qué muestra ese día solo?
5. La tabla supone que un día no influye en otro. La lluvia suele venir en rachas de varios días. ¿Tu conclusión sobre los «70 %» queda más firme o menos firme? ¿Qué pedirías para decidir?

**Para retomar:** guardá los dos conteos y tu conclusión, con lo que no permite afirmar.

## 4. Veinte tiradas, dos veces (30 min)

Suceso A: «sale 1 o 2».

**Si no tenés dado:** cortá seis papelitos iguales, numeralos del 1 al 6 y ponelos en una bolsa. En cada tirada mezclá, sacá uno sin mirar, anotalo y **devolvelo** antes de la siguiente. **Si tampoco podés sortear,** usá estas dos tandas, sorteadas con un programa que imita un dado parejo:

- Primera: 4 2 6 1 6 1 6 5 2 4 2 2 2 5 6 6 3 3 4 1
- Segunda: 4 5 4 4 5 2 1 5 4 6 2 4 5 2 5 2 1 5 6 4

1. Antes de tirar, anotá cuántas veces esperás que salga A en 20 y entre qué valores no te sorprendería.
2. Hacé la primera tanda. Anotá las 20 tiradas, en orden, y completá:

| Después de | Veces que salió A | Frecuencia |
|---|---|---|
| 5 tiradas | | |
| 10 tiradas | | |
| 15 tiradas | | |
| 20 tiradas | | |

3. Compará con lo que anotaste y con la tabla de la parte 3.
4. Antes de la segunda tanda, escribí cuántas veces esperás A en las 20 nuevas. ¿Cambia por lo que salió en la primera?
5. Hacé la segunda tanda y calculá la frecuencia de cada una y la de las 40 juntas.
6. Escribí dos frases: qué muestran tus tiradas y qué **no** muestran sobre tu dado o tus papelitos.

Caiga donde caiga cada tanda, revisá que hayas contado las 20 y, si usaste papelitos, que los hayas devuelto y mezclado. Si encontrás un error de procedimiento, anotalo y hacé otra tanda completa. Si no encontrás ninguno, dejala como está, también si cayó fuera del rango: es un resultado posible. No la borres ni la repitas hasta que «dé bien».

**Para retomar:** guardá las tiradas originales y las dos tablas.

## 5. Un caso nuevo (13 min)

Caso **ficticio**. En una kermés hay una ruleta con 5 sectores y uno dice «premio». El cartel promete: «Ganás 1 de cada 5 veces». En la foto se ve que el sector del premio es más angosto que los otros. Quien atiende el puesto anotó los últimos 100 giros: 8 dieron premio.

Tu hermana quiere saber qué probabilidad tiene de ganar en el próximo giro. Escribile la respuesta en no más de cinco frases.

## 6. Contrastar (10 min)

Pegá en el sitio las cuatro fichas, los conteos de la parte 3, las tablas de la parte 4 y tu respuesta sobre la ruleta. Marcá cuál te dejó menos seguro o segura y por qué. Después abrí la resolución y compará.

> **Fuentes:** la parte 1 usa [Introducción a la ciencia de datos, §13.1.1](https://rafalab.dfci.harvard.edu/dslibro/probabilidad.html), de Rafael A. Irizarry, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es), solo enlazado; el resumen de respaldo es propio. La parte 4 adapta la actividad 4.2 de [Grado 7, unidad 8, lección 4](https://im.kendallhunt.com/MS_ES/students/2/8/4/index.html), de Illustrative Mathematics y Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: cortes cada 5 tiradas, una segunda tanda y la versión con papelitos. Los casos, los datos y la tabla de rangos son propios.
