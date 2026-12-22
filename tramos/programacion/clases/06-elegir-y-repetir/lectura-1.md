# Una pregunta, dos salidas

Caso ficticio. Un carrito sale de B3 mirando arriba. Si B2 está libre, tiene que terminar en B2. Si en B2 hay una caja, tiene que esquivarla y terminar en C3. Quien escribe la hoja no sabe qué va a encontrar el carrito. ¿Se puede escribir una sola?

## Lo que ya sabías y dos agregados

El tablero es el de la clase anterior: columnas A a E de izquierda a derecha, filas 1 a 5 de arriba abajo. **Avanzá** mueve una casilla hacia la punta. **Girá a tu derecha** y **girá a tu izquierda** son cuartos de vuelta en el lugar. Una orden imposible corta la prueba.

- **Cajas.** Una casilla con caja está ocupada. No se puede entrar en ella, igual que no se puede salir por el borde.
- **Preguntas.** El carrito puede contestar «¿podés avanzar?». La respuesta es **sí** cuando la casilla que tiene delante existe y está libre. Preguntar no mueve la ficha ni la gira.

## La hoja

```
1  Si podés avanzar:
2      Avanzá
3  Si no:
4      Girá a tu derecha
5      Avanzá
6  Fin
```

Esto es **pseudocódigo** (*pseudocode*): órdenes en palabras comunes, con una forma fija para que se lean de una sola manera. Los renglones corridos hacia la derecha dependen del renglón que tienen arriba. La línea 2 se cumple solo con un sí. Las líneas 4 y 5, solo con un no. Al terminar su parte, los dos casos siguen en la línea 6.

Mi predicción es B2 mirando arriba si no hay caja y C3 mirando a la derecha si la hay. Ahora sigo el papel. Anoto también cada respuesta.

| Línea | B2 libre | B2 con caja |
| --- | --- | --- |
| Salida | B3, arriba | B3, arriba |
| 1 | Sí | No |
| 2 | B2, arriba | No se lee |
| 4 | No se lee | B3, derecha |
| 5 | No se lee | C3, derecha |
| 6 | Fin | Fin |

La hoja sirve para los dos tableros. En cada viaje se cumple **una sola** de las dos partes. Después de avanzar a B2 no bajo a la línea 4 «porque sigue en el papel»: esa parte es de la otra respuesta.

## El mismo plan, dibujado

En un **diagrama de flujo** (*flowchart*) el óvalo marca el comienzo o el final, el rectángulo una orden y el rombo una pregunta. Del rombo salen dos flechas, una por respuesta. Los números son los de las líneas de la hoja: la 3, «Si no:», no tiene caja porque es la flecha del no.

```mermaid
flowchart TD
  accTitle: Diagrama de la hoja con una pregunta
  accDescr: De Salida se pasa a la pregunta ¿Podés avanzar? Con sí se avanza y se llega a Fin. Con no se gira a la derecha, se avanza y se llega al mismo Fin.
  ini([Salida]) --> p{"1. ¿Podés avanzar?"}
  p -- sí --> a["2. Avanzá"]
  p -- no --> g["4. Girá a tu derecha"]
  g --> b["5. Avanzá"]
  a --> fin([6. Fin])
  b --> fin
```

Hasta la clase anterior tus tiras eran una **secuencia**: una orden detrás de otra, siempre las mismas. Con «Si… Si no…» agregaste una **decisión**, que también se llama selección: el papel es el mismo y el recorrido depende de la respuesta. En muchos lenguajes de programación, «Si» se escribe `if` y «Si no», `else`.

Traducción y adaptación de [Kidbots, pasos 2 a 5 y 8 a 9](https://www.csunplugged.org/en/at-home/kidbots/), Computer Science Education Research Group, University of Canterbury. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Tablero reducido, ficha individual, cajas, preguntas, hojas y pruebas propias.

Los nombres secuencia y selección, y las formas del diagrama, son una adaptación de colaboradores de Wikipedia, [Programación estructurada](https://es.wikipedia.org/w/index.php?title=Programaci%C3%B3n_estructurada&oldid=174866044), «Estructuras de control», y [Diagrama de flujo](https://es.wikipedia.org/w/index.php?title=Diagrama_de_flujo&oldid=176593217), «Formas comunes». [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: resumen, tres formas de todas las que hay y ejemplo propio.
