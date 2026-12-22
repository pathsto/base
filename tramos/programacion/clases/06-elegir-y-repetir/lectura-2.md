# Volver a preguntar

Caso ficticio. Un carrito mira a la derecha en la fila 3, sin cajas. Tiene que llegar hasta el borde y quedar mirando abajo. Puede salir de cualquier columna. Contar los avances de antemano no sirve: desde A3 son cuatro y desde D3 es uno.

```
1  Mientras puedas avanzar:
2      Avanzá
3  Girá a tu derecha
4  Fin
```

**Mientras** pregunta **antes** de cada vuelta. Con un sí se cumplen los renglones corridos y se vuelve a la línea 1 a preguntar otra vez. Con un no se saltean y se sigue abajo, en la línea 3. Eso es una **repetición**, que también se llama iteración o bucle (*loop*). En muchos lenguajes, «Mientras» se escribe `while`.

Salgo de C3 mirando a la derecha. Predigo dos avances y E3 mirando abajo.

| Línea | Respuesta u orden | Casilla | Punta |
| --- | --- | --- | --- |
| Salida | | C3 | Derecha |
| 1 | Sí | C3 | Derecha |
| 2 | Avanzá | D3 | Derecha |
| 1 | Sí | D3 | Derecha |
| 2 | Avanzá | E3 | Derecha |
| 1 | No | E3 | Derecha |
| 3 | Girá a tu derecha | E3 | Abajo |
| 4 | Fin | E3 | Abajo |

Hubo dos avances y tres preguntas. La última pregunta es la que abre la salida.

```mermaid
flowchart TD
  accTitle: Diagrama de la hoja con una repetición
  accDescr: De Salida se pasa a la pregunta ¿Podés avanzar? Con sí se avanza y una flecha vuelve a la misma pregunta. Con no se gira a la derecha y se llega a Fin.
  a["2. Avanzá una casilla"]
  p{"1. ¿Podés avanzar?"}
  ini([Salida]) --> p
  p -- sí --> a
  a --> p
  p -- no --> g["3. Girá a tu derecha"]
  g --> fin([4. Fin])
```

Empezá en el óvalo **Salida** y seguí las flechas: lo primero que encontrás es la pregunta, antes de cualquier avance. La diferencia con «Si» está en una flecha. Después de avanzar, «Si» sigue de largo; «Mientras» vuelve al rombo.

## Completá la razón

Ahora el carrito sale de E3 mirando a la derecha. Ya está contra el borde. Hacé la hoja de prueba desde el principio y terminá esta frase en papel: «La hoja también sirve desde E3 porque la primera respuesta es ____ y entonces la línea 2 ____».

Después cambiá la primera palabra: en la línea 1 escribí «Si podés avanzar». Predecí desde C3 y desde D3. Anotá en cuál de las dos salidas no notarías el cambio y por qué esa prueba sola te engañaría.

## Cuando la cantidad se conoce

Si el pedido fija la cantidad, podés escribir «Repetí 2 veces:» y correr hacia la derecha lo que se repite. No hace preguntas: cumple dos vueltas y sigue. Si en una vuelta no se puede avanzar, la prueba se corta como con cualquier orden imposible.

Traducción y adaptación de [Kidbots, pasos 2 a 5 y 8 a 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Tablero reducido, ficha individual, cajas, preguntas, hojas y pruebas propias.

El nombre iteración es una adaptación de colaboradores de Wikipedia, [Programación estructurada](https://es.wikipedia.org/w/index.php?title=Programaci%C3%B3n_estructurada&oldid=174866044), «Estructuras de control». [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: resumen y ejemplo propio.
