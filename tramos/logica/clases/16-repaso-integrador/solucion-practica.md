# Revisá tu evidencia

## A

En [Levin §4.5, ejemplo 4.5.3](https://discrete.openmathbooks.org/dmoi4/sec_seq-induction.html), distinguí *assume P(k)* de *prove P(k+1)*. La base es P(0). Se supone para un k arbitrario que 5 divide a 6ᵏ−1. El entero j es el cociente, que pasa de 0 a 1 entre k=0 y k=1. Sin el supuesto se pierde la garantía de un j entero al escribir 6ᵏ=5j+1. La meta es divisibilidad para k+1. Otra comprobación propia usa 6 ≡ 1 módulo 5, así que cualquier potencia natural conserva resto 1. Si tu supuesto ya mencionaba el resultado siguiente, intentá justificar la sustitución sin darlo por hecho.

## B

Listas s:[a,b], a:[c], c:[a,d], b:[d], d:[], z:[]. Entrá a s, seguí s→a y a→c. Mirá c→a y saltala. Seguí c→d. Volvé de d, c y a. Seguí s→b, mirá b→d y volvé de b y s. Las cuatro flechas seguidas fijan los padres. Cada salto de la secuencia propuesta respeta una flecha, pero la secuencia repite a y c, así que es recorrido y no camino. Los padres dan s,a,c,d. La ruta s,b,d usa dos saltos y no hay s→d. Un camino válido puede ser más largo que el mínimo.

Con d→s insertá una consulta al s marcado justo antes del retorno de d. En ambas versiones hay cinco llamadas y se miran 2+1+2+1+0=6 entradas o 7 con la nueva. En general cada llamada marca un nodo nuevo y consume una lista finita una vez. A lo sumo n llamadas y m consultas, trabajo O(n+m) incluyendo inicializar marcas. Si faltara un alcanzable, en una ruta desde el origen el primero que falta tendría un predecesor marcado cuya lista se agotó. Al examinar esa flecha lo habría encontrado marcado o lo habría marcado. Ambas posibilidades contradicen la falta. Para z ver F.

## C

En orden pago, vale, entrada, seguido por regla y recíproca, 1 significa verdadero. Cada discrepancia muestra una frase falsa. En 110 ambas formas de pago se cumplen y solo falla la primera regla. En 001 se entra sin ninguna y falla la segunda.

~~~
000 11
001 10
010 01
011 11
100 01
101 11
110 01
111 11
~~~

El marcador empieza en 1=1+6·0. Si para k≥0 vale la fórmula módulo 12, el siguiente valor es congruente con 3(1+6k)+4=7+18k. Supera a 1+6(k+1) en 12k. Esto cierra el paso para todo k. Por otro camino, 1→7→1 módulo 12 y sumar 6 también alterna esos dos restos. Comparar valores exactos en vez de restos falla ya en la segunda vuelta, 25 frente a 13.

Unión U, intersección {2}, A menos B {1,4}, B menos A {3}. Falta la inversa de (4,3). Al agregarla hay simetría, pero 3 tiene dos imágenes y se pierde la función que antes daba exactamente una por fila. En ambos casos 1→2→1 exige (1,1), ausente. Buscar solo pares inversos no prueba transitividad.

## D

Desde 1 nunca llegás a 0. El inicio fija la paridad y cada suma y reducción por 8 la conserva. Desde cualquier i alcanzás exactamente su clase de paridad porque sumar 2 cero, una, dos y tres veces da cuatro salas distintas de esa clase. Al segundo paso desde 0, +2,+4 y +4,+2 confluyen en 6. Solo aparecen 4,6,0. Hay 2ⁿ listas de elecciones. Para n=0 hay una lista vacía y cada lista admite dos extensiones distintas que recuperan su lista original al borrar el último incremento. Si contaste salas, probá además n=4 y compará 16 con el tamaño del edificio.

## E

1. En orden 00,01,10,11 da 1111. Si se cumple la conjunción ya se cumple q. Con la disyunción da 1101, pues 10 activa la condición sin q. La negación es «hay una caja sin ningún sello». Exigir que todas estén vacías sería demasiado.
2. Cada fila tiene una imagen y aparecen 5 y 6. Compartir 5 no molesta. Ahora w tiene dos imágenes, se pierde la función aunque siguen apareciendo ambos valores.
3. En cero vale 1. Si 7ᵏ ≡ 1 módulo 6, multiplicar por 7 da 7 ≡ 1. Módulo 8 falla en n=1. El salto preservaba el resto por una propiedad específica del módulo.

Tarjetas. Cada tren omite al menos una parada, por ejemplo tren A solo en x y tren B solo en y con dos paradas. Falta la entrada j, agregá (j,4). La última cifra es 3 porque 10n aporta resto cero módulo 10. Para otro tramo, cotejá después con la referencia de esa práctica y explicá qué resultado incompatible te haría retirar la decisión.

## Rúbrica del ensayo

Puntuá cada fila con 2 si está completa, 1 si solo hiciste la primera parte y 0 si falta la primera o la evidencia la contradice. Anotá la frase o cuenta que sostiene cada nota. Repetí cada fila menor que 2 en unos días sorteando entre los otros dos casos. Una predicción equivocada puede recibir el puntaje completo si la justificaste antes de calcular y después la cotejaste correctamente. La suma sobre 10 orienta el repaso y no certifica aprobación. Para aprobar el tramo hacen falta todos sus desafíos, el proyecto, el examen escrito de demostraciones y el oral. Un desafío es un problema sin pasos ni pistas, que muestra si dominás una unidad. El plan prevé tres y no hay ninguno publicado, así que hoy nadie puede aprobar todavía el tramo.

- Resultado inicial correcto y justificación que cubre todos los casos pedidos.
- Decisión explícita y respuesta a una objeción con evidencia.
- Predicción registrada antes de calcular y razón del pronóstico.
- Comprobación correcta del cambio y comparación con la predicción, incluso si falló.
- Una repregunta resuelta con evidencia y la otra también.

## F

Desde s llegás a s sin moverte, a los nodos a y b directamente, al nodo c por a y al nodo d por b. Ninguna salida de esos cinco sale del conjunto. Por inducción en los pasos, todo recorrido desde s se queda adentro, así que z queda afuera. En general, el primer marcado tiene el camino de cero pasos. Suponé que para cada posición anterior a k el camino de padres es válido y solo usa nodos marcados hasta esa posición. El padre del k-ésimo está en alguna de ellas. A su camino agregá la flecha de descubrimiento. El nuevo nodo no estaba en el prefijo. Así cierra la inducción fuerte sin exigir que el padre sea el último marcado. En C con +2 se obtiene 5 en la primera vuelta frente al 7 previsto. El nuevo paso ya no conserva la fórmula. Que la base siga bien no lo salva.
