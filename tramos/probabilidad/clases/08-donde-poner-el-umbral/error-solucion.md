# Dos frases para corregir

**La 4.** Los 3 errores contra 5 están bien contados. Lo que no se sigue es que el 6 sea mejor «sin mirar los costos». Sumar errores ya supone un costo: el mismo para los dos. Acá un error que se escapa cuesta 15 minutos y un control de más, 2. En estas doce compras, el 3 cuesta 5 × 2 = 10 y el 6, 2 × 2 + 1 × 15 = 19. Corrección: «El 6 tiene menos errores en total que el 3, pero cuál conviene depende de lo que cuesta cada error».

**La 7.** Es verdad que con esa tasa base conviene el 9. El «así que» está mal. Con el 9 se escapan 3 de las 4 compras con error; con el 6, una, y con el 3, ninguna. El 9 es el que **más** deja escapar. Conviene porque evita los controles de más. Cada 1000 compras:

| Umbral | Falsos positivos | Falsos negativos | Costo en minutos |
|---|---|---|---|
| 3 | 5 × 120 = 600 | 0 | 1200 |
| 6 | 2 × 120 = 240 | 1 × 10 = 10 | 480 + 150 = 630 |
| 9 | 0 | 3 × 10 = 30 | 30 × 15 = **450** |

Corrección: «Con esa tasa base conviene el 9, aunque deja escapar más errores de cobro, porque no controla ninguna compra de más». El 9 también gana entre todos los umbrales.

## Por qué las otras están bien

- **La 1** aplica bien la regla del empate. Avisan 6, 7 y 9, con error, y 6 y 8, sin error: cinco.
- **La 2** cuenta los que quedan por debajo de 6 entre los que tienen error. Es uno, el de 3.
- **La 3** describe el cambio y no dice cuál umbral es mejor. Ahí se diferencia de la 4.
- **La 5** también elige un umbral, pero lo hace con los costos y se limita a las doce compras: 5 × 2 = 10, 2 × 2 + 15 = 19 y 3 × 15 = 45.
- **La 6** reparte 40 compras con error entre 4, y 960 sin error entre 8. Supone que los puntajes se reparten en el supermercado como en la prueba.
- **La 8** no dice que el umbral esté mal: dice qué falta para confiar en él.

Si aceptaste la 7 porque su primera mitad es correcta, leé cada «así que» como una frase aparte: ¿sale de lo anterior? «Conviene» habla del costo total, no de detectar más.
