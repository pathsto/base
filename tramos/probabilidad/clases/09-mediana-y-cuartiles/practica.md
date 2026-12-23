# Quince esperas, a mano y en la hoja (144 min)

**Ayuda permitida: documentación.** En la parte 1 se lee un capítulo, y en la 4 podés consultar la ayuda de la hoja de cálculo. Las partes 2, 3 y 5 van **sin ayuda**, con papel y calculadora común. Todos los casos son **ficticios**, salvo el ejemplo del libro de la parte 1. Podés cortar entre una parte y otra.

**Qué necesitás:** papel, lápiz, calculadora y, para la parte 4, una computadora con LibreOffice Calc. Es gratis y no pide cuenta. Instalalo antes desde [libreoffice.org](https://www.libreoffice.org/download/download-libreoffice/): ese tiempo no está contado. Si no podés usar una computadora, la parte 4 tiene una vía en papel.

## 1. Un dato que no puede ser (12 min)

Leé los §§11.1 a 11.4 de [Introducción a la ciencia de datos](https://rafalab.dfci.harvard.edu/dslibro/robust-summaries.html), de Irizarry. Del código, mirá solo los números que salen debajo de `mean` y de `median`: son el promedio y la mediana, con punto decimal. Salteá el resto del código y lo que hable de «desviación estándar», que no vimos. En el §11.4, donde dice que los datos «se distribuyen normalmente», leé «tienen cierta forma»: con eso alcanza para la pregunta 3. Las alturas están en **pies**: 6 pies son unos 183 cm. Al final del §11.4 dice «180 pulgadas», pero el dato es de 180 pies.

1. Anotá el promedio y la mediana de las 500 alturas. ¿Cuál de los dos describe mejor a un varón del grupo y cuál es el dato que los separa?
2. Suponé que esa altura era de 6 pies y se cargó mal. Al corregirla, ¿cuánto baja el promedio? Es una cuenta con los 500 datos.
3. El §11.4 da una regla para marcar valores apartados. Según ese mismo texto, ¿todo valor que la regla marca es un error?

Si la página no abre, usá estos datos: promedio 6,1, mediana 5,74 y un valor de 180. Contestá 1 y 2 y seguí.

**Para retomar:** guardá las respuestas.

## 2. Dibujar y resumir a mano (30 min)

En una oficina, 15 personas esperaron estos minutos para hacer un trámite, en el orden en que llegaron:

11, 6, 19, 8, 27, 13, 4, 16, 9, 21, 12, 7, 25, 14, 18

1. Dibujá una línea del 0 al 30 y poné una marca por persona. Escribí dos cosas que veas, sin calcular nada.
2. Ordená los datos de menor a mayor. Control: tienen que seguir siendo 15.
3. Calculá la media, la mediana, Q1, Q3 y el rango intercuartil. Usá la regla de la clase: la mediana va en las dos mitades.
4. Ahora cambiá un solo dato. La persona que esperó 27 minutos en realidad esperó **177**, porque se cayó el sistema. **Antes de calcular**, anotá qué creés que pasa con cada uno de los cinco números: sube, baja o queda igual.
5. Calculalos de nuevo y compará con lo que anotaste. ¿Dónde iría la marca de 177 en tu dibujo?

**Para retomar:** guardá la lista ordenada y una tabla con los cinco números, antes y después del cambio.

## 3. Elegir el resumen (15 min)

Usá los datos con 177. Hay dos decisiones:

- **El cartel.** La oficina quiere escribir en la entrada: «La mayoría espera ___ minutos o menos».
- **El estacionamiento.** La oficina paga el estacionamiento de quienes esperan: 2 pesos por minuto. Quiere calcular cuánta plata separar para las próximas 300 personas.

1. Para el cartel, probá con tres números: la mediana, un valor cerca de Q3 y la media. Contá cuántas de las 15 personas esperaron eso o menos. Elegí uno y decí por qué.
2. Para el estacionamiento, elegí un resumen y calculá el total. Calculalo también con el otro resumen y escribí qué quedaría sin cubrir.
3. Escribí qué estás suponiendo sobre las próximas 300 personas. ¿Qué dato averiguarías antes de separar la plata?

**Para retomar:** guardá las dos elecciones con sus números.

## 4. Tu primera hoja de cálculo (55 min)

Antes de abrir el programa, poné al lado tus resultados de la parte 2 **con 27**, no con 177. Son lo que la hoja tiene que devolver.

### Abrir y cargar (15 min)

1. Abrí LibreOffice y elegí **Hoja de cálculo de Calc**. Aparece una cuadrícula vacía.
2. Hacé clic en la celda A1, escribí `minutos` y apretá Enter. El cursor baja a A2.
3. Escribí los 15 datos **ordenados**, uno por celda, con Enter después de cada uno. Van de A2 a A16. Solo el número, sin «min».
4. Guardá con **Archivo ▸ Guardar**. Ponele `esperas` y dejá el formato que propone.

### Escribir las cuentas (20 min)

En la columna C va el nombre de cada cuenta y en la D, la fórmula. Si tu programa está en inglés, usá la última columna.

| Celda | En C escribí | En D escribí | Con el programa en inglés |
|---|---|---|---|
| Fila 2 | cuántos | `=CONTAR(A2:A16)` | `=COUNT(A2:A16)` |
| Fila 3 | total | `=SUMA(A2:A16)` | `=SUM(A2:A16)` |
| Fila 4 | media | `=PROMEDIO(A2:A16)` | `=AVERAGE(A2:A16)` |
| Fila 5 | mediana | `=MEDIANA(A2:A16)` | `=MEDIAN(A2:A16)` |
| Fila 6 | Q1 | `=CUARTIL.INC(A2:A16;1)` | `=QUARTILE.INC(A2:A16;1)` |
| Fila 7 | Q3 | `=CUARTIL.INC(A2:A16;3)` | `=QUARTILE.INC(A2:A16;3)` |
| Fila 8 | rango intercuartil | `=D7-D6` | `=D7-D6` |

- **Punto y coma o coma.** Solo Q1 y Q3 llevan un separador entre el rango y el número. Según la configuración, puede ser `;` o `,`. Se ve y se cambia en **Herramientas ▸ Opciones ▸ LibreOffice Calc ▸ Fórmula**, en «Separadores». En Mac, esas opciones están en **LibreOffice ▸ Preferencias**.
- **Decimales.** También según la configuración, vas a ver 8,5 u 8.5. Es el mismo número.

Compará con el papel. Si algo no coincide:

| Qué ves | Qué revisar |
|---|---|
| `#¿NOMBRE?` o `#NAME?` | El nombre de la función: probá con el del otro idioma y mirá que no falte una letra |
| `Err:` y un número | Los paréntesis, los dos puntos del rango y el separador |
| La fórmula escrita, sin resultado | Que empiece con `=` |
| «Cuántos» no da 15 | Una celda vacía, un número escrito con texto o un rango mal escrito |
| «Cuántos» da 15 y el total no | Un dato mal copiado: comparalos de a uno |
| Todo coincide menos Q1 o Q3 | En la hoja, que Q1 lleve un 1 y Q3, un 3. En el papel, que la mediana esté en las dos mitades |

**Podés cortar acá.** Guardá el archivo. Al volver, la media tiene que seguir dando 14.

### Hacer un gráfico (8 min)

1. Seleccioná de A1 a A16: hacé clic en A1 y arrastrá hasta A16.
2. Elegí **Insertar ▸ Gráfico**. En el asistente, elegí **Línea**, después **Solo puntos**, y **Finalizar**.
3. Cada punto es una persona, en el orden de tu lista, y la altura son los minutos. Es otra manera de ver lo que dibujaste: la línea de números ahora está parada.

### Tres pruebas (12 min)

**Antes de cada prueba**, anotá qué esperás en «cuántos», media y mediana. Después de cada una, volvé al dato original y comprobá que la media dé lo mismo que al principio.

| Prueba | Qué hacer |
|---|---|
| A | En A16, cambiá 27 por 177. Mirá también el gráfico |
| B | En A14, que tiene 21, borrá el contenido con la tecla Suprimir. Si se abre un cuadro que pregunta qué borrar, aceptá |
| C | En A14, escribí 0 |

Anotá los tres resultados y explicá en una frase por qué B y C no dan lo mismo. En B, los cuartiles de la hoja pueden no coincidir con la regla de papel, porque quedan 14 datos: no es un error.

Al terminar, dejá los 15 datos originales y guardá.

**Si no usás computadora:** hacé las pruebas B y C con la calculadora. En B tachá el 21 y trabajá con 14 datos. En C cambiá el 21 por 0 y volvé a ordenar los 15. Podés comparar con la tabla de la solución, que trae lo que tiene que dar cada celda.

**Si usás otra hoja de cálculo:** en Excel las funciones se llaman igual que en estas dos columnas, y el separador también depende de la configuración. Los menús del gráfico cambian. En otros programas, buscá esos nombres en su ayuda.

**Para retomar:** guardá el archivo y los resultados de las tres pruebas.

## 5. Un caso nuevo (22 min)

Un club anotó cuántos pesos gastó en traslados en cada partido de la temporada. Uno de los 12 comprobantes se perdió y esa celda quedó vacía:

50, 0, 70, 40, 430, 60, (vacía), 40, 0, 80, 50, 60

- Los dos 0 son partidos en casa, sin traslado.
- El de 430 fue en una ciudad lejana. Todas las temporadas hay uno.
- La próxima temporada también tiene 12 partidos.

La persona que lleva las cuentas escribe: «El 430 es un valor raro y arruina el promedio. Usemos la mediana, que es 50: con 600 pesos cubrimos los 12 partidos».

Contestale en 120 palabras como máximo. Decí cuánto recomendás separar, con la cuenta, qué hiciste con la celda vacía y con los ceros, y qué no muestran estos datos. Podés hacerlo a mano o en tu hoja.

## 6. Contrastar (10 min)

En el sitio, pegá tu tabla de la parte 2, las dos elecciones de la parte 3, los resultados de las tres pruebas y la respuesta al club. Antes de abrir la resolución, anotá en qué número confiás menos. Después compará.

> **Fuente:** la parte 1 usa la [Introducción a la ciencia de datos, §§11.1 a 11.4](https://rafalab.dfci.harvard.edu/dslibro/robust-summaries.html), de Rafael A. Irizarry, CC BY-NC-SA 4.0. Solo enlace, con preguntas propias. Los nombres de las funciones, los menús y los errores están tomados de la ayuda de LibreOffice, Mozilla Public License 2.0: [funciones estadísticas](https://help.libreoffice.org/latest/es/text/scalc/01/04060184.html), [CONTAR](https://help.libreoffice.org/latest/es/text/scalc/01/04060181.html), [opciones de fórmula](https://help.libreoffice.org/latest/es/text/shared/optionen/01060900.html), [gráficos](https://help.libreoffice.org/latest/es/text/schart/01/type_line.html) y [códigos de error](https://help.libreoffice.org/latest/es/text/scalc/05/02140000.html). Los datos de la oficina y del club son propios.
