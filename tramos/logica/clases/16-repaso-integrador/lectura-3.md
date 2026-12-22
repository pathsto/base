# Volver a firmar (7 min)

Caso ficticio. Un archivo declara cuatro nodos r,s,t,u y dos filas dirigidas r→s y s→t. Un informe afirma que desde r se alcanza t, que se alcanzan exactamente r,s,t y que la búsqueda completa mira dos flechas. Se agrega al final una fila r→t. Te piden aprobar el informe sin editarlo.

Usá la búsqueda de la 13. Marca al entrar, lee la lista de salidas en orden, baja de inmediato a cada vecino nuevo, fija su padre al descubrirlo y al volver sigue donde estaba. Corre hasta agotar las listas. Un nodo se alcanza a sí mismo en cero pasos.

Trabajá tres minutos sin mirar las lecturas anteriores. Dejá un veredicto fechado por frase y un documento que otra persona pueda verificar. Intercambiá después los papeles durante dos minutos. Como revisor, intentá invalidar cada firma sin modificar el archivo. Como autor, repará cualquier salto que hayas dejado. Si estás solo, doblá la hoja para que al revisar solo veas la evidencia.

> Sobre la búsqueda, adaptación de la idea del lema de Jeff Erickson, [Algorithms, §5.5](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Se fija el orden en profundidad y se cambia el grafo.

## Para llevarte

- Escribí qué tendría que pasar para que tu firma fuera falsa.
- Marcá dónde entra cada supuesto en la prueba.
- Al cambiar un dato, revisá por separado cada garantía.
