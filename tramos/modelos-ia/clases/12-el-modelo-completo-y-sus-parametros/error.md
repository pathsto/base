# Notas sobre un modelo de colores

Caso ficticio. Un equipo armó un modelo con la misma forma que el de la práctica y otros números. Tiene 6 tokens, 4 lugares, vectores de 2 números y 3 unidades:

```python
vectores = {"rojo": [1, 0], "azul": [-1, 0], "verde": [2, 0], "gris": [0.5, 0], "color": [0, 1], "<fin>": [0, -1]}
posiciones = [[0, -1], [0, 1], [0, 0], [0, 2]]
consulta = [[0, 1], [1, 1]]
clave = [[0, 1], [1, 0]]
valor = [[3, 0], [0, 0]]
unidades = [[1, 1], [-1, 1], [0, 1]]
limites = [0, 0, 0.5]
salida = {"rojo": [1, 0, 0], "azul": [0, 1, 0], "verde": [1, 0, -1], "gris": [0, 0, 1], "color": [-1, -1, 0], "<fin>": [0, 0, 0]}
```

Siguió a `color`, que está al final de estas dos frases. La tabla muestra los pesos de la atención en el orden del texto, el primer número de la suma, que junta la atención con el vector de `color`, y dos de las probabilidades:

| Texto | Posición | Pesos | Suma | `rojo` | `azul` |
| --- | --- | --- | --- | --- | --- |
| `rojo azul color` | sí | 0.250, 0.250, 0.500 | 0.0 | 0.248 | 0.248 |
| `azul rojo color` | sí | 0.040, 0.640, 0.320 | 1.8 | 0.451 | 0.065 |
| `rojo azul color` | no | 0.444, 0.111, 0.444 | 1.0 | 0.381 | 0.095 |
| `azul rojo color` | no | 0.111, 0.444, 0.444 | 1.0 | 0.381 | 0.095 |

El cuaderno tiene **cuatro notas equivocadas**.

- **A.** Las tablas de consulta, clave y valor suman 12 parámetros. La mitad de esos números son 0, y se cuentan igual que los demás.
- **B.** Sin posición, las dos frases dan lo mismo porque la atención reparte el peso en partes iguales entre `rojo` y `azul`.
- **C.** Mientras sigue una frase de 3 tokens, el modelo tiene 62 parámetros: 59 en las tablas y 3 pesos de la atención.
- **D.** El modelo tiene la misma cantidad de parámetros con un texto de 2 tokens que con uno de 4, aunque con el más corto queden lugares sin usar.
- **E.** Con posición, la clave de `rojo` no es la misma en las dos frases. Su fila en la tabla de vectores sí es la misma.
- **F.** Si los vectores, las consultas, las claves y los valores pasan de 2 a 4 números, el total pasa de 59 a 118: el doble.
- **G.** Agregar un color al vocabulario suma 5 parámetros: 2 en la tabla de vectores y 3 en la de salida. Las demás tablas quedan como están.
- **H.** Con posición, el orden de las dos primeras palabras cambió el resultado. También lo cambia entre `azul color rojo` y `color azul rojo`.
- **I.** Con posición, la suma pasa de 0.0 a 1.8 al cambiar el orden, aunque los valores de `rojo` y `azul` son los mismos en las dos frases.

Anotá tu veredicto para cada nota antes de hacer cuentas. Después comprobá con calculadora, o pegá las tablas al final de `seguir.py` y usá `mostrar`. Para cada error, da la **evidencia que lo refuta**, la prueba más chica que lo muestra, y escribí la nota que sí firmarías. Para cada acierto, decí qué lo respalda. Guardá tu dictamen antes de abrir la solución.

El modelo y las notas son propios.
