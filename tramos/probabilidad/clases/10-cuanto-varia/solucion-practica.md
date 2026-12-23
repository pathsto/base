# Para comparar tus cuentas

## 1. Qué forma tiene

1. En 20 aciertos: la mitad de 40.
2. Con más intentos, la forma es más baja y más ancha.
3. No. Con 160 intentos hay más resultados posibles y la probabilidad se reparte entre más. El más probable sigue siendo el del medio, pero cada resultado exacto se lleva una parte más chica.

## 2. De 0 a 4, a mano

**Supuestos.** Cada llamada tiene 6 de cada 10 de probabilidad de que la atiendan, y que atiendan una no cambia la probabilidad de las demás.

| Atendidas | Caminos | Un camino | Probabilidad | Tandas de 10.000 |
|---|---|---|---|---|
| 0 | 1 | 0,0256 | 0,0256 | 256 |
| 1 | 4 | 0,0384 | 0,1536 | 1.536 |
| 2 | 6 | 0,0576 | 0,3456 | 3.456 |
| 3 | 4 | 0,0864 | 0,3456 | 3.456 |
| 4 | 1 | 0,1296 | 0,1296 | 1.296 |

De cada 100 tandas: cerca de 3, 15, 35, 35 y 13. Con el redondeo suman 101. Que 2 y 3 empaten es una casualidad del 0,6.

Si tu columna de tandas suma 3.376, usaste un solo camino por fila.

**Promedio.** (1 × 1.536 + 2 × 3.456 + 3 × 3.456 + 4 × 1.296) ÷ 10.000 = 24.000 ÷ 10.000 = **2,4 atendidas**.

**Desvío.**

| Atendidas | Distancia a 2,4 | Al cuadrado | Cuadrado × tandas |
|---|---|---|---|
| 0 | 2,4 | 5,76 | 1.474,56 |
| 1 | 1,4 | 1,96 | 3.010,56 |
| 2 | 0,4 | 0,16 | 552,96 |
| 3 | 0,6 | 0,36 | 1.244,16 |
| 4 | 1,6 | 2,56 | 3.317,76 |

Suman 9.600. Dividido 10.000 da 0,96, y la raíz es **0,98**. El atajo da lo mismo: 4 × 0,6 × 0,4 = 0,96.

Una frase posible: «En promedio atienden 2,4 de cada cuatro llamadas, y una tanda suele apartarse de ahí alrededor de una llamada». Si escribiste 0,96 como desvío, te faltó la raíz. Acá casi no se nota porque el número está cerca de 1.

**Cuándo falla.** Valen muchas respuestas. Si se llama a la hora de un partido, atienden menos: la probabilidad no es la misma. Si los cuatro números son de una misma oficina que cerró, no son independientes.

## 3. Doscientas tandas

| Atendidas | Esperado | Desvío del conteo | En al menos 95 de cada 100 hojas sale entre |
|---|---|---|---|
| 0 | 5,1 | 2,2 | 1 y 10 |
| 1 | 30,7 | 5,1 | 21 y 41 |
| 2 | 69,1 | 6,7 | 56 y 82 |
| 3 | 69,1 | 6,7 | 56 y 82 |
| 4 | 25,9 | 4,7 | 17 y 36 |

Cada rango mira una sola fila. Como la tabla tiene cinco, es común que alguna se salga: en unas 19 de cada 100 hojas, alguna fila se aparta más de dos desvíos. Más de tres, en cerca de 1 de cada 100. Si te quedó una entre dos y tres, anotala: no hace falta rehacer nada.

En unas 95 de cada 100 hojas, el promedio de las 200 tandas queda entre 2,27 y 2,53. En otras tantas, el desvío queda entre 0,89 y 1,06. Un poco afuera también puede pasar.

**Las 200 del programa:**

| Atendidas | Salió | Diferencia | Diferencia ÷ desvío |
|---|---|---|---|
| 0 | 2 | −3,1 | −1,4 |
| 1 | 36 | 5,3 | 1,0 |
| 2 | 74 | 4,9 | 0,7 |
| 3 | 66 | −3,1 | −0,5 |
| 4 | 22 | −3,9 | −0,8 |

El promedio es 2,35 y el desvío, 0,93. La fila que más se apartó es la de 0, con 1,4 desvíos: común. En cambio, si mirás solo la diferencia, parece que las peores son las de 1 y 2. Por eso conviene medir en desvíos: que falten 3 cuando esperás 5 no es lo mismo que cuando esperás 69. Si te dio 1,3 o 1,5 por redondear antes, vale.

**Los diez conteos con 2 atendidas.** Los del programa van de 63 a 82, y ninguno es 69 justo. Los tuyos pueden ser otros. Lo que no puede pasar es que los diez den siempre el mismo número: si pasa, la hoja no está recalculando.

**Qué muestra tu hoja:** cuánto varían 200 tandas cuando la probabilidad es 0,6 y las llamadas son independientes, y que tu cuenta de caminos es compatible con eso. **Qué no muestra:** que en la encuesta de verdad atiendan 6 de cada 10, ni que sean independientes. Las dos cosas las escribiste vos en la fórmula.

## 4. El restaurante

**No tiene razón.** El promedio coincide porque sacó el 0,8 del mismo registro: iba a coincidir siempre. Hay que mirar el resto de la tabla.

| Se presentaron | Esperado en 100 mesas con la cuenta | Registro |
|---|---|---|
| 0 | 0,2 | 16 |
| 1 | 2,6 | 2 |
| 2 | 15,4 | 3 |
| 3 | 41,0 | 4 |
| 4 | 41,0 | 75 |

La cuenta espera menos de una mesa vacía en 100, 0,16, con un desvío del conteo de 0,4. Hubo 16. No es azar razonable. También se ve en el desvío por mesa: la cuenta da 0,8 personas y el registro, **1,5**. El cuadrado promedio del registro es (16 × 10,24 + 2 × 4,84 + 3 × 1,44 + 4 × 0,04 + 75 × 0,64) ÷ 100 = 2,26.

**Qué falla.** Una explicación razonable es que la gente de una mesa venga junta o falte junta: si se suspende el cumpleaños, no viene nadie. Eso rompería la independencia. También puede ser que no todas las mesas tengan la misma probabilidad, por ejemplo si las reservas de último momento fallan más. Con esta tabla no se puede saber cuál es, o si son las dos.

**Recomendación posible:** tener lista de espera, porque 16 de cada 100 mesas reservadas quedaron vacías, y usar ese registro en vez de la cuenta con 0,8. Si el sábado hay 20 mesas reservadas, se esperan unas 3 vacías, con más o menos según el día. Eso supone que el sábado se parece a las 100 anteriores.

También vale otra medida, como confirmar por teléfono el mismo día, si se apoya en las mesas vacías del registro.

**No puede faltar:** que el promedio igual no alcanza para dar por buena la tabla, la comparación entre 16 y lo que daba la cuenta, y un supuesto que falla. El desvío de 1,5 es una buena prueba más, pero no hace falta.

Si le diste la razón porque el promedio coincide, es el error que buscaba este caso.

> **Fuente:** los casos y las tandas son propios. Los rangos, los porcentajes de hojas y las tandas salen de programas propios; los porcentajes están redondeados al entero.
