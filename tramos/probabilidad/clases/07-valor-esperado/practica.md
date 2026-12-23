# Una garantía, treinta compras (110 min)

**Ayuda permitida: sin ayuda para calcular y decidir.** Podés usar una calculadora común. Para entender el inglés de la parte 1 podés usar un diccionario o un traductor. Todos los casos son **ficticios**. Podés cortar entre una parte y otra.

**Qué necesitás:** papel, calculadora y dos dados. Si tenés un solo dado, tiralo dos veces por compra. Si no tenés ninguno, numerá seis papelitos iguales del 1 al 6, doblalos y sacá uno, **devolvelo, mezclá** y sacá otro.

## 1. Un juego para hacer la cuenta (20 min)

En la [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf) de Grinstead y Snell, abrí la §6.1, en la página 225 del libro (la 233 del PDF). Leé solo «Average Value», hasta la tabla 6.1 y la cuenta que sigue. Está en inglés:

| En el libro | Qué quiere decir |
|---|---|
| *die*, *is rolled* | un dado, se tira |
| *odd*, *even* | impar, par |
| *average winnings*, *average gain* | ganancia promedio |
| *relative frequency* | cuántas veces salió, dividido por el total |

El juego: si sale un número impar, ganás esa cantidad; si sale par, la perdés. Lo usamos para practicar la cuenta, no como algo para jugar por plata.

1. Antes de leer el resultado, anotá si creés que el promedio va a ser positivo, negativo o cero.
2. Calculá el valor esperado. Son seis resultados igual de probables, si el dado es parejo.
3. El libro simuló el juego dos veces: con 100 tiradas el promedio dio −0,57 y con 10.000 dio −0,4949. ¿Cuál quedó más cerca de tu cuenta? ¿El −0,57 muestra que hay un error?

Si el PDF no abre, hacé la parte igual: la regla del juego y los dos promedios están acá.

**Para retomar:** guardá tu predicción y la cuenta.

## 2. La garantía, con la cuenta (25 min)

Una tienda vende un lavarropas. Suponé esto:

- 1 de cada 36 falla durante el segundo año, y ninguno falla más de una vez.
- El arreglo cuesta 360 pesos.
- La garantía extendida cuesta 25 pesos y paga el arreglo entero.

1. Contá 36 compras. ¿Cuánto gastan en total las 36 personas si ninguna tiene garantía? ¿Y si la compran todas? Dividí para tener el gasto promedio por persona.
2. Escribí el valor esperado de **comprar la garantía**, con una ganancia, una pérdida y sus probabilidades. Tiene que coincidir con la diferencia entre los dos promedios.
3. Completá:

| | Sin garantía | Con garantía |
|---|---|---|
| Gasto promedio | | |
| Peor gasto posible | | |

4. ¿Con qué precio de la garantía daría lo mismo, en promedio, comprarla o no?
5. Escribí a quién le sirve mirar cada fila de la tabla. ¿Comprarías esta garantía? Decí en cuál de los dos números te apoyás.

**Para retomar:** guardá la tabla y tu respuesta.

## 3. Treinta compras con dados (30 min)

Cada tirada de dos dados es la compra de **una persona distinta**, sin garantía. Hay 36 combinaciones y una sola es 6 y 6, así que el doble seis hace de falla: 1 de cada 36. Suponemos que los dados son parejos y que una tirada no cambia la siguiente.

1. **Antes de tirar**, anotá cuántas fallas esperás ver en 30 compras y qué promedio de gasto te haría dudar de la cuenta de la parte 2.
2. Tirá 30 veces. Anotá cada tirada y marcá los dobles seis.
3. Calculá el gasto promedio: fallas × 360 ÷ 30.
4. Comparalo con el valor esperado de la parte 2 y con los 25 pesos de la garantía. En tu tanda, ¿las 30 personas juntas habrían gastado menos con la garantía?
5. Escribí qué muestra tu tanda sobre el 1 de cada 36 y **qué no muestra**.

No tires de nuevo porque el resultado te parezca raro. Una tanda sin fallas vale, y una con tres o cuatro también. Si te dieron cinco o más, fijate si contaste como falla un solo seis: tienen que ser dos. Si contaste bien, dejala como está.

Si no podés sortear, usá esta tanda. La sorteó un programa y es la primera que salió:

```
3-2  4-6  1-1  5-1  3-5  1-5  2-1  1-4  4-1  2-1
5-4  1-5  1-2  6-6  5-1  5-5  4-1  2-1  5-2  3-4
2-5  1-5  3-5  6-2  1-5  5-6  2-3  1-5  6-1  5-1
```

**Para retomar:** guardá las 30 tiradas, el promedio y lo que escribiste en el punto 5.

## 4. Un caso nuevo (25 min)

Una cooperativa de reparto tiene 300 bicicletas iguales. Reponer una cuesta 500 pesos. En la zona se roban, por año, 4 de cada 100. Un seguro contra robo cuesta 28 pesos por bicicleta y por año, y paga la bicicleta entera.

Hay tres situaciones:

- **A.** Cada persona de la cooperativa guarda su bicicleta en su casa, en barrios distintos. La cooperativa tiene 20.000 pesos de reserva.
- **B.** Lucía trabaja por su cuenta con una sola bicicleta. Tiene 60 pesos de reserva.
- **C.** La misma cooperativa, con la misma reserva, guarda las 300 bicicletas todas las noches en un solo galpón.

Suponé que en las tres vale el 4 de cada 100 para cada bicicleta.

Para cada situación, escribí qué recomendás, el número en el que te apoyás y qué dato te haría cambiar de idea.

## 5. Contrastar (10 min)

En el sitio, pegá la tabla de la parte 2, el resultado de tu tanda con lo que muestra y lo que no, y las tres recomendaciones. Antes de abrir la resolución, marcá la recomendación de la que estás menos seguro o segura y escribí por qué. Después compará.

> **Fuente:** el juego del dado y sus dos promedios son de [Introduction to Probability](https://math.dartmouth.edu/~prob/prob/prob.pdf), §6.1, de Charles M. Grinstead y J. Laurie Snell, versión del 4 de julio de 2006, con licencia GFDL. Se enlaza y se cuenta con palabras propias. El lavarropas, las bicicletas y sus números son propios.
