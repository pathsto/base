# Qué se guarda y qué se calcula

Corregiría **B, C, F y H**. Las salidas son de Python 3.14.3.

**A es correcta.** Son tres tablas de 2 × 2. Los 6 ceros están guardados y se pueden ajustar como cualquier otro número.

**B es falsa.** El resultado es el mismo, pero la razón no. En la primera frase, `rojo` recibe 0.444 y `azul`, 0.111. **Prueba mínima:** leer la tercera fila de la tabla. Firmaría: «Sin posición, cada palabra lleva su peso y su valor adonde vaya, y la suma no depende del orden».

**C es falsa.** Los 3 pesos se calculan con cada texto y no se guardan. **Prueba mínima:** comparar los pesos de dos filas de la tabla. Cambian sin que nadie haya tocado el modelo. Firmaría: «El modelo tiene 59 parámetros». La cuenta es 12 + 8 + 12 + 9 + 18: vectores, posiciones, las tres tablas de la atención, unidades y salida.

**D es correcta.** Un texto más corto usa menos filas de la tabla de posiciones, pero las filas siguen ahí. C y D hablan de lo mismo: solo D separa el modelo del texto.

**E es correcta.** En el lugar 1, `rojo` entra como (1, −1) y su clave es (−1, 1). En el lugar 2 entra como (1, 1) y su clave es (1, 1). La fila guardada es (1, 0) en los dos casos.

**F es falsa.** No todas las tablas se duplican. **Prueba mínima:** contar las tres de la atención, que pasan de 12 a 3 × 4 × 4 = 48.

| Tabla | Con 2 | Con 4 |
| --- | --- | --- |
| Vectores | 12 | 24 |
| Posiciones | 8 | 16 |
| Consulta, clave y valor | 12 | 48 |
| Unidades | 3 × 2 + 3 = 9 | 3 × 4 + 3 = 15 |
| Salida | 18 | 18 |
| **Total** | **59** | **121** |

El total queda cerca del doble de casualidad: unas tablas crecen más y otras menos. Firmaría: «El total pasa a 121».

**G es correcta.** Una fila nueva en cada una de esas dos tablas: 2 números y 3 números.

**H es falsa.** Lo primero se ve en la tabla. Lo segundo no pasa, porque ahora el último token es `rojo` y hace otra consulta: (0, 1). Esa consulta multiplica por 0 el número de la clave donde entró el lugar. **Prueba mínima:** correr las dos frases.

```text
azul color rojo | con posición: True
  pesos [0.143, 0.286, 0.571] suma [2.286, 0.0] unidades [2.286, 0, 0]
    rojo 0.376
    azul 0.077
    verde 0.376
    gris 0.077
    color 0.016
    <fin> 0.077
color azul rojo | con posición: True
  pesos [0.286, 0.143, 0.571] suma [2.286, 0.0] unidades [2.286, 0, 0]
    rojo 0.376
    azul 0.077
    verde 0.376
    gris 0.077
    color 0.016
    <fin> 0.077
```

Los pesos van con cada palabra y las probabilidades son iguales. Firmaría: «Con posición, el orden puede cambiar el resultado. Depende de la consulta del último token».

**I es correcta.** El valor de `rojo` es (3, 0) y el de `azul`, (−3, 0), en cualquier lugar. Lo que cambió son los pesos: 3 × 0.25 − 3 × 0.25 = 0 y 3 × 0.64 − 3 × 0.04 = 1.8.

## Qué mirar

B acierta el resultado y falla en la causa. C junta lo que se guarda con lo que se calcula. F usa una regla de tablas que crecen por un solo lado. H pasa de un caso a otro sin mirar qué cambió.

El modelo y las notas son propios.
