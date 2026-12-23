# Cuartiles, promesas y totales (9 min)

Seguimos con las 15 entregas **ficticias** de la rotisería, ya con la moto rota:

22, 24, 25, 25, 27, 28, 28, **30**, 31, 31, 33, 35, 36, 37, 188

La media es 40 y la mediana, 30. Falta decir cuánto varían.

## Partir en cuatro

La mediana parte la lista en dos mitades. Los **cuartiles** (*quartiles*) parten cada mitad otra vez. El primero, Q1, deja más o menos un cuarto de los datos por debajo. El tercero, Q3, deja más o menos un cuarto por encima.

El «más o menos» importa: 15 datos no se dividen justo en cuatro. Por eso **hay más de una regla** y no todas dan lo mismo. En esta clase usamos esta:

1. Ordená los datos y marcá la mediana.
2. Armá dos mitades y poné la mediana **en las dos**. Con 15 datos, cada mitad tiene ocho.
3. Q1 es la mediana de la mitad de abajo y Q3, la de la mitad de arriba.

- Mitad de abajo: 22, 24, 25, **25, 27**, 28, 28, 30. Q1 = (25 + 27) ÷ 2 = **26**.
- Mitad de arriba: 30, 31, 31, **33, 35**, 36, 37, 188. Q3 = (33 + 35) ÷ 2 = **34**.

El **rango intercuartil** (*interquartile range*, IQR) es la resta: 34 − 26 = **8 minutos**. Dice cuánto ocupa, más o menos, la mitad del medio de los datos. El 188 no lo agranda. Si restáramos el mayor y el menor, daría 166, casi todo por una sola entrega.

Elegimos esta regla porque, con una cantidad **impar** de datos, da lo mismo que `QUARTILE.INC`, la función que usa la hoja de cálculo de la práctica. Con una cantidad **par**, la mediana no es un dato de la lista: partila en dos mitades iguales, sin agregar nada. Ahí la hoja puede dar algo distinto. Otra función, `QUARTILE.EXC`, acá daría 25 y 35. Ninguna está mal. Lo que hay que hacer es decir cuál se usó y no mezclar dos reglas en una comparación.

## ¿Media o mediana? Depende de la decisión

**Decisión 1: qué prometer en la puerta.** Acá importa cuántas entregas cumplen el plazo. Contamos en la lista:

| Si el cartel dice | Cumplen |
|---|---|
| 30 minutos (la mediana) | 8 de 15 |
| 34 minutos (Q3) | 11 de 15 |
| 40 minutos | 14 de 15 |

La mediana describe una entrega del medio, pero como promesa falla en casi la mitad de los casos. Q3 se cumple en unos tres de cada cuatro. Qué plazo poner depende de cuántas promesas rotas se aceptan, y eso no lo dice ninguna cuenta.

**Decisión 2: cuánto pagar.** Cada minuto de reparto cuesta 1 peso. Las 15 entregas costaron 600, que es 15 × 40: cantidad por **media**. Con la mediana daría 15 × 30 = 450, y faltarían 150 pesos. El viaje de la moto rota también se paga.

Ninguna de las dos es «la correcta» en general. La media sirve para volver al total. La mediana dice dónde está el medio y no se deja arrastrar por un caso raro. Si están lejos una de otra, eso ya es una noticia: conviene mostrar las dos y decir por qué.

Las dos cuentas hablan de estas 15 entregas. Usarlas para las próximas supone que van a ser parecidas, también en cuántas veces pasa algo como lo de la moto.

## Te toca completar

La rotisería quiere estimar cuántos pesos van a costar las próximas 60 entregas, y ahora cada minuto cuesta 2 pesos. Completá: «60 × ___ × 2 = ___. Uso la ___ porque…». Escribilo antes de pasar al chequeo.

> **Fuente:** las definiciones de mediana y rango intercuartil están contadas con palabras propias a partir de la [Introducción a la ciencia de datos, §§11.2 y 11.3](https://rafalab.dfci.harvard.edu/dslibro/robust-summaries.html), de Rafael A. Irizarry, CC BY-NC-SA 4.0. Solo enlace. Que hay dos funciones con cuentas distintas está en la [ayuda de LibreOffice](https://help.libreoffice.org/latest/es/text/scalc/01/04060184.html), Mozilla Public License 2.0. La comparación entre la regla y las funciones y los números del caso son propios.
