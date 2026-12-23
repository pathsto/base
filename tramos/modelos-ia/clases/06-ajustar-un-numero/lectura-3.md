# El programa y el tamaño del paso

## La sorpresa sin tabla

Python trae el **logaritmo en base 2**. `math.log2(x)` dice a qué número hay que elevar 2 para llegar a x: `math.log2(8)` da `3.0`, porque 2 × 2 × 2 = 8. Con números menores que 1 da negativo: `math.log2(0.25)` da `-2.0`, porque hay que partir 1 al medio dos veces. La sorpresa es ese número con el signo cambiado.

```python
import math

def sorpresa(p):
    return -math.log2(p)

print(sorpresa(0.5), sorpresa(0.25))
print(round(sorpresa(0.7), 3))
```

```text
1.0 2.0
0.515
```

Son los valores de la tabla. `import math` va una sola vez, arriba: trae las funciones de matemática que vienen con Python. `round(x, 3)` redondea a tres decimales. En el código, los decimales van con punto. Con 0 no hay resultado: `math.log2(0)` detiene el programa con un `ValueError`.

## El ajuste completo

```python
import math

def sorpresa(p):
    return -math.log2(p)

def promedio(p, frio, calor):
    total = frio * sorpresa(p) + calor * sorpresa(1 - p)
    return total / (frio + calor)

def ajustar(p, paso, frio, calor):
    movimientos = 0
    sigue = True
    while sigue:
        mejor = p
        for vecino in [round(p + paso, 4), round(p - paso, 4)]:
            if vecino > 0 and vecino < 1:
                if promedio(vecino, frio, calor) < promedio(mejor, frio, calor):
                    mejor = vecino
        if mejor == p:
            sigue = False
        else:
            p = mejor
            movimientos = movimientos + 1
    return [p, movimientos]

cuentas = {"hace": {"frío": 2, "calor": 1}}
fila = cuentas["hace"]
print(ajustar(0.5, 0.1, fila["frío"], fila["calor"]))
```

Sale `[0.7, 2]`: el lugar donde frenó y cuántos movimientos hizo, igual que a mano.

- `/` divide. `total / (frio + calor)` es la sorpresa promedio.
- El `if` de `vecino > 0 and vecino < 1` es la regla de no salirse.
- `<` y no `<=`: un empate no mueve a p.
- `round(…, 4)` limpia restos. En Python, `0.1 + 0.2` da `0.30000000000000004`. Alcanza para los pasos de esta clase; uno de 0,00001 se borraría al redondear.

**Por qué termina.** Cada movimiento baja la sorpresa promedio, así que p nunca vuelve a un lugar donde ya estuvo. Y los números entre 0 y 1 con cuatro decimales son muchos, pero se acaban.

## Paso grande, paso chico

La misma fila, desde 0,1, con tres pasos. La proporción contada es 0,667.

| Paso | Frena en | Movimientos | Sorpresa promedio | Distancia a 0,667 |
| --- | --- | --- | --- | --- |
| 0,4 | 0,5 | 1 | 1,000 | 0,167 |
| 0,1 | 0,7 | 6 | 0,922 | 0,033 |
| 0,01 | 0,67 | 57 | 0,918 | 0,003 |

El paso de 0,4 fue rápido y frenó lejos: desde 0,5, tanto 0,1 como 0,9 dan más. El de 0,01 quedó muy cerca y tardó 57 movimientos. Lo que asegura el paso chico es que, al frenar, el fondo está **a no más de un paso**. Uno grande puede caer cerca de casualidad, según de dónde salga.

## En un modelo grande

Un modelo grande ajusta muchísimos números a la vez, y probar los dos lados de cada uno costaría demasiado. En lugar de probar, **calcula para qué lado conviene mover cada número**, los mueve un poco, vuelve a medir y repite. El método más conocido se llama *gradient descent*. Ahí, además, cuánto se mueve depende de cuánto cambia el error en ese lugar, y un paso demasiado grande puede rebotar de un lado al otro. Acá frena, porque solo se aceptan mejoras.

## Para llevarte

- Un ajuste mide el error, prueba un empujoncito y se queda con lo que lo baja.
- Cada caso se mide con la probabilidad que tenía lo que siguió: p o 1 − p.
- Frenar quiere decir «con este paso no mejora». Acá, además, la proporción está a no más de un paso.
- Un paso grande hace menos movimientos y puede frenar lejos. Uno chico queda más cerca y tarda más.

`math.log2` se explica con palabras propias a partir de la [documentación de Python](https://docs.python.org/es/3.14/library/math.html#math.log2), de la Python Software Foundation, solo enlace. El tamaño del paso adapta [Hyperparameters](https://developers.google.com/machine-learning/crash-course/linear-regression/hyperparameters), parte *Learning rate*, y el ajuste, [Gradient descent](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent), de Google for Developers, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen, programa, tabla y ejemplo propios.
