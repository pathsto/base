# Un poco más, un poco menos

Caso ficticio. Un programa leyó un texto corto y anotó qué palabra vino después de «hace». Acá cada palabra es un token, el pedazo de texto con el que trabaja un modelo. Es una simplificación: los modelos grandes usan también pedazos de palabra.

```python
cuentas = {"hace": {"frío": 2, "calor": 1}}
```

Es un diccionario adentro de otro. La clave de afuera es la palabra actual y la de adentro, la que siguió. `cuentas["hace"]["frío"]` vale 2.

Contando y dividiendo, la proporción de «frío» es 2 de 3: 0,667 con tres decimales. Hoy vas a llegar cerca de ese número **sin calcular la proporción**, corrigiendo un número cualquiera según cuánto se equivoca. En una tabla tan chica no hace falta. En un modelo grande no hay una cuenta que dé cada número, y se los ajusta de a poco.

## Un número y su error

El modelo de hoy tiene un solo número, **p**: la probabilidad que le da a «frío» después de «hace». A «calor» le toca lo que falta para 1, o sea **1 − p**.

El error se mide con la **sorpresa** (*surprise*): cuántas veces hay que partir 1 al medio para llegar a la probabilidad que el modelo le daba a lo que de verdad siguió. A 1/2 le toca 1 y a 1/4 le toca 2. Se mide en **bits**. En el medio hay valores con decimales, que se buscan en una tabla. Este es el pedazo que hace falta, con tres decimales:

| Probabilidad | 0,1 | 0,2 | 0,3 | 0,4 | 0,5 | 0,6 | 0,7 | 0,8 | 0,9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sorpresa | 3,322 | 2,322 | 1,737 | 1,322 | 1,000 | 0,737 | 0,515 | 0,322 | 0,152 |

En otros textos, la medida que se busca bajar al entrenar se llama *loss*, y esta en particular, *cross-entropy*.

## La sorpresa promedio de una fila

Con p = 0,6, los dos casos de «frío» dan 0,737 cada uno. El de «calor» se busca en 1 − 0,6 = 0,4 y da 1,322. Se suman los tres casos y se divide por 3:

(2 × 0,737 + 1 × 1,322) ÷ 3 = 2,796 ÷ 3 = **0,932**

El error más común es buscar los tres casos en 0,6. Cada caso se busca en la probabilidad que tenía **lo que siguió**.

## El empujoncito

El **paso** (*step*) es cuánto se mueve p cada vez. Se mide la sorpresa promedio en p y en sus dos vecinos, p − paso y p + paso. Si un vecino da menos, p se muda ahí. Eso es un **movimiento**. Empecemos en 0,5 con paso 0,1:

| Movimiento | p | Más abajo | Donde está | Más arriba | Decisión |
| --- | --- | --- | --- | --- | --- |
| 1 | 0,5 | 0,4 da 1,127 | 1,000 | 0,6 da 0,932 | ir a 0,6 |
| 2 | 0,6 | 0,5 da 1,000 | 0,932 | 0,7 da 0,922 | ir a 0,7 |
| — | 0,7 | 0,6 da 0,932 | 0,922 | 0,8 da 0,989 | quedarse |

En dos movimientos p llegó a 0,7. Nadie le dijo que la proporción era 0,667.

**Un ahorro.** Desde el segundo movimiento, el vecino de atrás es el lugar del que venís. Ya lo mediste y sabés que da más. Alcanza con medir el de adelante.

## Por qué no sigue subiendo

Subir p mejora los dos casos de «frío» y empeora el de «calor». Al principio ganan los dos primeros. De 0,7 a 0,8, cada «frío» baja de 0,515 a 0,322, pero «calor» sube de 1,737 a 2,322. Lo que se gana en dos casos, 0,386, es menos que lo que se pierde en uno, 0,585. Los casos tiran cada uno para su lado y p se queda donde se equilibran.

Los pasos se explican con palabras propias a partir de [Gradient descent](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent), de Google for Developers, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: un solo número, probar a cada lado en lugar de calcular la dirección, otra medida del error, ejemplo y tablas propios.
