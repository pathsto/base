# Qué hizo cada vuelta

Casos ficticios. Corregiría **K, N, P y R**. Las salidas son de Python 3.14.3, y con 3.11.11 fueron las mismas.

## Lluvia

| Vuelta | `milimetros` | `total` | `secos` |
| --- | --- | --- | --- |
| antes del bucle | — | 0 | 0 |
| 1 | 12 | 12 | 0 |
| 2 | 0 | 12 | 1 |
| 3 | 5 | 17 | 1 |
| 4 | 0 | 17 | 2 |

Sale `2 17`.

**J es correcta.** Vale en las cinco filas. Antes de empezar no se recorrió nada y la suma es 0. Después, cada vuelta agrega justo el elemento nuevo.

**K es falsa.** Con ese cambio sale `2 0`. `total` vuelve a 0 en cada vuelta, no solo al principio, y queda con los milímetros del último día. Firmaría: «La salida pasa a ser `2 0`, porque cada vuelta borra la suma anterior».

**L es correcta.** Sin elementos no hay vueltas. Los dos ceros son la respuesta correcta: no hubo días secos ni lluvia anotada. K y L hablan de lo mismo, dónde empieza cada variable, y solo una lo usa bien.

## Tanque

| Vuelta | `litros` | Sale |
| --- | --- | --- |
| antes del bucle | 7 | |
| 1 | 4 | `4` |
| 2 | 1 | `1` |

Después sale `Fin`.

**M es correcta.** La condición se mira antes de cada vuelta, no después de cada línea. En la segunda, `litros` valía 4 y se cumplió el cuerpo completo: bajó a 1 y lo mostró. Recién entonces Python volvió a preguntar.

**N es falsa.** Con 8, `litros` pasa por 5, 2 y −1. No vale 1 nunca y el bucle no termina. Bajar no alcanza si el bucle se detiene en un solo número y se lo puede saltear. Con 7 sí termina, y por eso una prueba con el original no lo muestra. Firmaría: «Termina con 4, 7, 10 y los que siguen de a tres. Con `litros > 1` termina con cualquiera».

**O es correcta.** El cuerpo queda con una sola línea, la que resta. El `print` se cumple una vez, al salir, cuando `litros` ya vale 1.

## Mascotas

| Vuelta | `mascota` | ¿Está? | Línea que se cumple | `cuenta` |
| --- | --- | --- | --- | --- |
| antes del bucle | — | | | `{}` |
| 1 | `"gato"` | no | 7 | `{'gato': 1}` |
| 2 | `"perro"` | no | 7 | `{'gato': 1, 'perro': 1}` |
| 3 | `"gato"` | sí | 5 | `{'gato': 2, 'perro': 1}` |

Sale `{'gato': 2, 'perro': 1}`.

**P es falsa.** En la primera vuelta `"gato"` no está, así que se cumple la línea 7. Una clave que no está no empieza en nada: no existe. Si se cumpliera la 5, el programa se detendría con `KeyError: 'gato'`. Firmaría: «La primera vuelta cumple la línea 7, que crea la clave con 1».

**Q es correcta.** La línea 9 ya se cumplió cuando aparece el problema. El mensaje es `KeyError: 'loro'`.

**R es falsa.** `resumen` y `cuenta` se refieren al mismo diccionario. El cambio lo hace por dentro y se ve por los dos nombres: sale `{'gato': 2, 'perro': 1, 'loro': 1}`. Firmaría: «La última línea muestra también el loro». Sería distinto si se agregara `cuenta = {}`: eso mueve el nombre `cuenta`, y `resumen` sigue con el diccionario de antes.

## Qué mirar

K y N dan una razón que tiene una parte cierta: `total` empieza en 0 y `litros` baja siempre. Lo que falta es mirar **todas** las vueltas, no la primera. P y R confunden qué existe: una clave que nadie creó y una copia que nadie hizo.

Los programas, tablas y notas son propios.
