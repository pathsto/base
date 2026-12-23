# Partir en funciones

Caso ficticio. Una imprenta arma cuadernillos. Quiere saber cuántos ganchos usa un pedido: 1 por cuadernillo, o 2 si tiene 40 páginas o más. Conoce las páginas de cada capítulo y la cantidad de copias.

Los capítulos llegan en una lista, como `[15, 20, 5]`, y se recorren con el `for` de la clase 12.

```python
def sumar(capitulos):
    paginas = 0
    for p in capitulos:
        paginas = paginas + p
    return paginas
def ganchos(paginas):
    if paginas >= 40:
        return 2
    return 1
def pedido(capitulos, copias):
    paginas = sumar(capitulos)
    return ganchos(paginas) * copias
print(pedido([15, 20, 5], 3))
```

Con `[15, 20, 5]`, `paginas` va de 0 a 15, a 35 y a 40. Son 2 ganchos por cuadernillo y sale `6`.

## Qué parte necesita a cuál

Dibujá un punto por función y una flecha de cada una a las que **llama**:

```text
pedido → sumar
pedido → ganchos
```

Eso es un **grafo de dependencias** (*dependency graph*). Acá la flecha quiere decir «llama a». En otro grafo puede querer decir «si falla, afecta a», y entonces va al revés. Antes de leer un grafo, fijate qué dice su flecha.

`sumar` y `ganchos` no necesitan a ninguna otra, así que se pueden probar primero. `pedido` va al final. Entre `sumar` y `ganchos` no hay flecha: `ganchos` recibe un número y no le importa quién lo calculó.

## Probar cada parte sola

| Llamada | Tiene que devolver |
| --- | --- |
| `sumar([15, 20, 5])` | 40 |
| `sumar([])`, la lista vacía | 0 |
| `ganchos(39)` | 1 |
| `ganchos(40)` | 2 |
| `pedido([15, 20, 5], 3)` | 6 |
| `pedido([15, 20], 3)` | 3 |

Para probar el borde de `ganchos` escribís 40 y listo. Si todo estuviera junto, tendrías que inventar capítulos que sumen 40. Y si algo da mal, sabés en qué función buscar primero.

Las dos filas de `pedido` hacen falta igual, porque las partes pueden estar bien y la unión, mal. Si `pedido` le pasara a `ganchos` las copias en lugar de las páginas, la primera daría 3 en lugar de 6. Si contara juntas las páginas de las tres copias, esa daría bien, pero con `[15, 20]` saldría 6 en lugar de 3.

## Cuándo una función está de más

Alguien quiere partir más y propone esto:

```python
def limite():
    return 40
def llega(paginas):
    return paginas >= limite()
def ganchos(paginas):
    if llega(paginas):
        return 2
    return 1
```

Hace lo mismo. Pero para entender una sola decisión hay que leer tres funciones, y `limite` no recibe nada ni decide nada. Para separar una parte, buscá una razón:

- Podés decir en una frase qué recibe y qué devuelve, y no es repetir su única línea.
- Podés probarla sola con un caso hecho a mano.
- Se usa más de una vez, o le saca un problema de encima a quien la llama.

No hace falta que se cumplan todas, y puede haber varias divisiones buenas.

## Recorrer dos veces

Si una función suma la lista y otra cuenta sus valores, la lista se recorre dos veces: con 3 capítulos son 6 visitas y con 1000, 2000. Es el doble de visitas, no el cuadrado, y a cambio cada función se prueba sola.

## Decidí antes de probar

Caso ficticio. Un cine abre otra sala si las entradas vendidas en el día llegan a 200. Ya hay una función `sumar(ventas)`. Para decidir, alguien escribe `conviene(ventas)`, que llama a `sumar`. Otra persona escribe `conviene(total)`, que recibe la suma ya hecha. Dibujá las flechas de cada versión. ¿Cuál se puede probar si `sumar` todavía no está escrita? Guardá tu decisión para el chequeo.

## Para llevarte

- Definir guarda; llamar hace trabajar. El argumento entra por el parámetro.
- `return` devuelve un valor y termina la llamada. `print` solo muestra. Sin `return`, vuelve `None`.
- Los nombres creados adentro no existen afuera.
- Probá cada parte sola, empezando por las que no necesitan a otras. Después probá la unión.

El grafo de dependencias y las razones para partir son una adaptación de colaboradores de Wikipedia, [Dependency graph](https://en.wikipedia.org/w/index.php?title=Dependency_graph&oldid=1384855970) y [Function (computer programming)](https://en.wikipedia.org/w/index.php?title=Function_(computer_programming)&oldid=1392708025), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: resumen, criterios para no partir de más, programas, tabla y ejemplos propios.
