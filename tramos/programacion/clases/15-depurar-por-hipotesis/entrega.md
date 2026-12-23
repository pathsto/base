# Tu informe de depuración

## Volvé a la fila de ocho personas (7 min)

Copiá tu respuesta previa antes de tocarla. Escribí qué papel pedirías ahora, qué número esperás y qué descarta cada respuesta. Después compará con el final de esta página.

- Al principio pedía el papel… Ahora pediría…
- Si coincidía, creía que… Ahora diría que…
- Sobre sumar 160 al final, pensaba… La cuenta que lo decide es…
- La prueba que cambió mi decisión fue… Si sostuve mi respuesta, cambió esta parte de mi justificación…

## Presentá un caso (10 min)

Usá tu registro del laberinto, de la parte 4, o el de la partida, de la parte 3.

- Escribí en una frase dónde se veía la falla y en otra dónde nacía.
- Mostrá una hipótesis que quedó descartada. ¿Qué valor la descartó? ¿Qué habrías visto si fuera cierta?
- ¿Por qué miraste primero donde miraste?
- Contá qué cambiaste y por qué esa razón vale para cualquier entrada del pedido.
- Pegá las pruebas repetidas después de corregir. Marcá cuáles fallaban antes y cuáles no.

Marcá cada afirmación como **descartada por un valor**, **comprobada en estos casos** o **sin probar**. Cerrá con lo que no podés asegurar.

## Informe de verificación (8 min)

- Hice por mi cuenta… Consulté…
- Lo corrí en… con la versión de Python… Si no lo corrí, comparé con…
- Esperaba ver… Vi… Entonces descarté… Corregí… Sigue sin quedar probado…
- Saqué los `print` que había agregado y volví a correr. Salió…
- Si recibí ayuda, pedí… Descarté esta sugerencia porque… Comprobé lo que acepté de esta manera… No incluyas conversaciones ni datos personales.

## Para comparar después de escribir la tuya

Con 100 de entrada:

| Persona | Cuenta | Tiene que entregar | Entregó |
| --- | --- | --- | --- |
| 1 | suma 20 | 120 | 120 |
| 2 | resta 40 | 80 | 80 |
| 3 | multiplica por 3 | 240 | 160 |
| 4 | suma 50 | 290 | 210 |
| 5 | multiplica por 2 | 580 | 420 |
| 6 | resta 100 | 480 | 320 |
| 7 | suma 70 | 550 | 390 |
| 8 | resta 50 | 500 | 340 |

Un recorrido posible: el papel de la persona 4 (se espera 290, dice 210), el de la 2 (80 y 80) y el de la 3 (240 y 160). Tres papeles. La persona 3 multiplicó por 2. Empezar por el papel de la 3 o por el de la 5 también parte bien el problema.

El 340 se ve en el papel de la persona 8, que hizo bien su cuenta.

Sumar 160 al final arregla solo ese pedido. Con 200 de entrada corresponde 1100. Con el mismo error, la fila entrega 740, y 740 + 160 = 900.

Plantilla, caso y criterios propios.
