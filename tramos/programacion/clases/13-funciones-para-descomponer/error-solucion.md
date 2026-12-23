# Quién mostró y quién devolvió

Casos ficticios. Corregiría **J, K, M y P**. Las salidas son de Python 3.14.3, y con 3.11.11 fueron las mismas.

## Horno

| Llamada | `kilos > 2` | Se cumple | Devuelve |
| --- | --- | --- | --- |
| `minutos(2)` | `False` | línea 4 | 60 |
| `minutos(3)` | `True` | línea 3 | 90 |

**J es falsa.** Con 2 la condición da `False`, pero la línea 4 devuelve 60 y termina la llamada. La única salida es `60`. Firmaría: «`Listo` no sale con ningún peso, porque los dos caminos devuelven algo antes».

**K es falsa.** La línea 4 está fuera del `if`, pero con 3 la llamada ya terminó en la línea 3. Firmaría: «`minutos(3)` devuelve 90, porque `return` termina la llamada». En un programa sin `return`, una línea sin correr después de un `if` sí se cumple siempre. Acá no.

## Kermés

Salen dos líneas:

```text
12
10 None
```

**L es correcta.** El `12` sale durante la línea 7, mientras se cumple la llamada. El `print` de la línea 8 viene después.

**M es falsa.** La función mostró el 12, pero no lo devolvió. Sin `return`, la llamada devuelve `None`. Firmaría: «`resultado` se refiere a `None`; el 12 solo se vio en la pantalla».

**N es correcta.** Adentro, `total` va de 0 a 5, a 10 y a 12. Afuera sigue en 10. La última línea lo muestra.

**O es correcta.** Con `return`, la función no muestra nada y `resultado` se refiere al 12. Sale `10 12`.

## Marcador

| Línea | Adentro | `puntos` de afuera | Sale |
| --- | --- | --- | --- |
| 6 | | 10 | |
| 7 | `final` recibe 10 y llama a `bono` | 10 | |
| 2 | en `bono`, `puntos` pasa de 10 a 15 | 10 | |
| 3 | `bono` devuelve 15 | 10 | |
| 5 | `final` devuelve 30 | 10 | |
| 7 | | 10 | `30` |
| 8 | | 10 | `10` |

**P es falsa.** La línea 2 mueve el `puntos` de `bono`. El de afuera sigue en el 10. Firmaría: «La última salida es `10`. El 15 volvió por `return` y lo usó `final`».

**Q es correcta.** Al definir `final`, Python no cumple su cuerpo. `bono` se busca recién cuando se llama a `final`, en la línea 7, y para entonces las dos funciones existen. Salen `30` y `10`.

**R es correcta.** `final` llama a `bono`, así que hay una flecha de `final` a `bono`. No hay ninguna al revés: `bono` recibe un número y no le importa quién la llama. Q y R hablan de la misma flecha. La flecha dice qué tiene que existir para **cumplir** `final`, no para **definirla**.

## Qué mirar

Las cuatro se descubren con la misma pregunta: ¿en qué momento se cumple esta línea, y para quién existe este nombre? Que un número salga en la pantalla no quiere decir que el programa lo tenga.

Los programas, tablas y notas son propios.
