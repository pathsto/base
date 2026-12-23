# De puntajes a probabilidades

Un modelo de pares guarda números para decir qué token puede seguir a otro. En toda esta clase, cada palabra es un token. Es una simplificación: los modelos que usás todos los días parten el texto en pedazos.

Si guarda probabilidades, ajustarlas es incómodo. Ninguna puede bajar de 0, y las de una fila tienen que sumar 1. Si subís una, hay que retocar las demás. Por eso conviene guardar **puntajes** (*scores*), que pueden ser cualquier número, y calcular las probabilidades recién cuando hacen falta.

## Dos pasos

Una fila tiene tres opciones, con puntajes 0, 1 y 2.

1. **Elevá 2 a cada puntaje.** Salen 1, 2 y 4.
2. **Dividí cada resultado por el total.** El total es 7, así que quedan 1/7, 2/7 y 4/7.

| Opción | Puntaje | Potencia | Probabilidad |
| --- | --- | --- | --- |
| pan | 0 | 1 | 1/7 = 0.143 |
| leche | 1 | 2 | 2/7 = 0.286 |
| té | 2 | 4 | 4/7 = 0.571 |

Las tres son positivas y suman 1. Un punto más es el doble de probable, y dos puntos más, cuatro veces.

En esta clase se redondea a 3 decimales. Si el último te da uno más o uno menos, está bien.

## Si el puntaje es negativo o tiene decimales

En Python, `2 ** x` es 2 elevado a `x`. Con enteros positivos, multiplicás: `2 ** 3` es 2 × 2 × 2 = 8. Cada vez que `x` baja un punto, el resultado se parte al medio. Si seguís bajando, aparecen los otros casos:

| `x` | 3 | 2 | 1 | 0 | −1 | −2 |
| --- | --- | --- | --- | --- | --- | --- |
| `2 ** x` | 8 | 4 | 2 | 1 | 0.5 | 0.25 |

Un puntaje negativo no da una probabilidad negativa. Da una potencia menor que 1, siempre mayor que 0.

¿Y medio punto? Dos subidas de medio punto tienen que dar lo mismo que una de un punto, o sea, multiplicar por 2. Entonces `2 ** 0.5` es el número que multiplicado por sí mismo da 2: cerca de 1.414. Con `2 ** 1.5` hacés un punto y después medio: 2 × 1.414 = 2.828. Python calcula cualquiera de estas potencias.

## La función

Una fila es un diccionario: la clave es el token que puede seguir y el valor, su puntaje. `for token in fila` recorre las claves, y `/` divide.

```python
def probabilidades(fila):
    potencias = {}
    total = 0
    for token in fila:
        potencias[token] = 2 ** fila[token]
        total = total + potencias[token]
    resultado = {}
    for token in potencias:
        resultado[token] = potencias[token] / total
    return resultado
print(probabilidades({"pan": 0, "leche": 1, "té": 2}))
```

Sale esto:

```text
{'pan': 0.14285714285714285, 'leche': 0.2857142857142857, 'té': 0.5714285714285714}
```

Hacen falta dos recorridos. En el primero, el total todavía no está completo.

## Sumar lo mismo a todos no cambia nada

Con los puntajes 5, 6 y 7, las potencias son 32, 64 y 128. El total es 224 y las probabilidades vuelven a ser 1/7, 2/7 y 4/7. Sumar 5 a toda la fila multiplica cada potencia por 32, y también el total. Al dividir, el 32 se va.

Un puntaje suelto, entonces, no dice nada: importa la **diferencia** con los otros de su fila. Para comparar dos modelos, compará sus probabilidades.

## Cómo se llama en otros textos

Los puntajes aparecen como *logits* y los dos pasos juntos, como **softmax**. Suele usar potencias de *e*, un número cercano a 2.718, en lugar de potencias de 2. Cambiar la base solo cambia la escala: con los puntajes multiplicados por un número fijo se llega a las mismas probabilidades.

> **Fuente:** los dos pasos y el efecto de sumar lo mismo adaptan [Dive into Deep Learning, §3.1.1.3](https://d2l.ai/chapter_linear-classification/softmax-regression.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El cambio de base sale de [Softmax function](https://en.wikipedia.org/w/index.php?title=Softmax_function&oldid=1384926698), de colaboradores de Wikipedia, en inglés, CC BY-SA 4.0. Cambios: resumen, base 2, programa y ejemplos propios. `2 ** x` se explica con palabras propias a partir de [La referencia de Python, sección 6.5](https://docs.python.org/es/3.14/reference/expressions.html#the-power-operator). Solo enlace.
