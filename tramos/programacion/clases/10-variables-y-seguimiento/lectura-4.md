# Dibujá y achicá antes de escribir

Hasta acá el problema venía resuelto en un programa. Cuando el programa lo escribís vos, hay dos cosas que conviene hacer antes, en papel.

## Dibujar lo que la pregunta necesita

Caso ficticio. Eva llegó 10 minutos antes que Raúl. Raúl llegó 4 minutos después que Inés. ¿Quién llegó primero?

Pongo a Raúl en el 0 de una línea y ubico a las otras dos contra él:

```text
Eva            Inés     Raúl
-10             -4       0
```

Primero llegó Eva, y 6 minutos después, Inés. El dibujo guarda el orden y los minutos entre llegadas. No guarda la hora: con estos datos no se puede saber.

Antes de dibujar, preguntate qué tiene que poder contestar el dibujo. Lo que haga falta va escrito. Lo que no anotaste no se puede leer después: si hago la línea sin los números, sigo teniendo el orden, pero ya no sé cuánto pasó entre dos llegadas.

## Resolver primero uno más chico

Caso ficticio. Un cantero mide 60 metros. Va una maceta cada 5 metros, desde una punta hasta la otra, con una maceta en cada punta. ¿Cuántas macetas hacen falta?

60 ÷ 5 da 12. Antes de creerle, achico el cantero y dejo igual la regla:

| Largo | Dibujo | Tramos | Macetas |
| --- | --- | --- | --- |
| 5 m | `M---M` | 1 | 2 |
| 10 m | `M---M---M` | 2 | 3 |
| 15 m | `M---M---M---M` | 3 | 4 |

La división cuenta **tramos**. Las macetas son una más. **¿Por qué?** Cada tramo termina en una maceta, y la primera no tiene ningún tramo antes. Eso vale para cualquier largo que se divida justo en tramos de 5. Con 60 metros hay 12 tramos y **13** macetas.

Los pasos son estos:

1. Achicá la cantidad y no toques la regla.
2. Resolvé a mano dos o tres tamaños. Uno solo admite muchas reglas.
3. Buscá en el dibujo la razón. Que coincida en tres tamaños todavía no la da.
4. Volvé al tamaño que te pidieron.

El «más uno» es de este problema, no de todos. Si una de las puntas no llevara maceta, el dibujo daría otra cuenta.

## Para llevarte

- El dibujo guarda lo que la pregunta necesita. Lo que no guarda, no lo contesta.
- Un caso más chico tiene la misma regla y menos cantidad.
- La razón sale del dibujo. Los casos chicos ayudan a encontrarla.

Los casos, los dibujos y la tabla son propios.
