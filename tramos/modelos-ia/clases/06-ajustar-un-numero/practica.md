# Cinco movimientos a mano y muchos con un programa

**Ayuda permitida: documentación.** Las tres lecturas y la página de Python sobre [`math.log2`](https://docs.python.org/es/3.14/library/math.html#math.log2). Podés usar calculadora para sumar y dividir. Las predicciones van sin ayuda. Todos los casos son ficticios.

**Redondeo.** Trabajá con tres decimales. Una diferencia de 1 en el último decimal vale: depende de cuándo redondeaste. Si un vecino empata con el lugar donde estás, no te muevas.

**Dónde se corre.** Con Python 3 instalado, guardá el programa como `ajustar.py`, abrí una terminal en esa carpeta y corré `python3 ajustar.py` (en Windows, `py ajustar.py`). Si no lo tenés, usá la consola de [python.org/shell](https://www.python.org/shell/), gratis y sin cuenta. Escribí el programa ahí, no lo pegues: la consola corre sola los renglones y la tecla de borrar vuelve cuatro espacios. Después de cada función, apretá *Enter* en un renglón vacío. **Si no podés usar ninguna**, hacé las predicciones en papel y compará con la solución, que trae las salidas. Anotá que no lo corriste.

**Si algo falla:**

- `ValueError`: a `math.log2` le llegó un 0 o un número negativo. Revisá la condición que evita salirse.
- `IndentationError` o `SyntaxError`: contá los espacios y buscá los dos puntos en la línea que marca y en la de arriba.
- No termina: cortalo con Ctrl+C y fijate si `sigue` llega a ser `False`.

**Podés hacerla en dos sesiones.** Cortá al terminar la parte 2.

## 1. Cinco movimientos a mano (35 min)

Después de «hace» vinieron, en orden: frío, frío, calor, frío, frío, frío. p es la probabilidad de «frío».

| Probabilidad | 0,10 | 0,15 | 0,20 | 0,25 | 0,30 | 0,35 | 0,40 | 0,45 | 0,50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sorpresa | 3,322 | 2,737 | 2,322 | 2,000 | 1,737 | 1,515 | 1,322 | 1,152 | 1,000 |

| Probabilidad | 0,55 | 0,60 | 0,65 | 0,70 | 0,75 | 0,80 | 0,85 | 0,90 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sorpresa | 0,862 | 0,737 | 0,621 | 0,515 | 0,415 | 0,322 | 0,234 | 0,152 |

- Escribí la fila de `cuentas["hace"]` y guardá la proporción contada en un papel doblado. No la uses hasta la última pregunta.
- Predecí para qué lado va a ir p desde 0,50 y por qué.
- Hacé cinco movimientos desde 0,50 con paso 0,05. Copiá la tabla y completala. En el primer movimiento medí los dos vecinos.

| Movimiento | p | Más abajo | Donde está | Más arriba | Decisión |
| --- | --- | --- | --- | --- | --- |
| 1 | 0,50 | ____ | ____ | ____ | ____ |

- ¿Cuánto bajó la sorpresa promedio en el primer movimiento? ¿Y en el quinto? ¿Qué te dice eso?
- Después de cinco movimientos, ¿frenó? Escribí qué cuenta falta para saberlo.
- Abrí el papel. ¿A qué distancia quedó p de la proporción contada?

**Para retomar:** guardá la tabla. Es la referencia para tu programa.

## 2. Del papel al programa (40 min)

Completá los cuatro huecos sin volver a la lectura. Después compará.

```python
import math

def sorpresa(p):
    return ____

def promedio(p, frio, calor):
    total = frio * sorpresa(p) + calor * sorpresa(____)
    return total / (frio + calor)

def ajustar(p, paso, frio, calor):
    movimientos = 0
    sigue = True
    while sigue:
        mejor = p
        for vecino in [round(p + paso, 4), round(p - paso, 4)]:
            if ____:
                if promedio(vecino, frio, calor) < promedio(mejor, frio, calor):
                    mejor = vecino
        if mejor == p:
            sigue = ____
        else:
            p = mejor
            movimientos = movimientos + 1
            print(movimientos, p, round(promedio(p, frio, calor), 3))
    return [p, movimientos]

cuentas = {"hace": {"frío": 5, "calor": 1}}
fila = cuentas["hace"]
```

- Antes de ajustar nada, mostrá `sorpresa` de 0.5, 0.25 y 0.85, redondeada a tres decimales. ¿Qué esperás? Compará con la tabla.
- Predecí en qué número va a frenar desde 0,50 con paso 0,05 y con cuántos movimientos. Apoyate en tu tabla.
- Agregá al final `print(ajustar(0.5, 0.05, fila["frío"], fila["calor"]))` y corré. Compará los cinco primeros renglones con tu tabla. Pará en la primera diferencia y buscá la causa.
- ¿Por qué frena ahí y no en la proporción contada? Usá la sorpresa promedio de los dos vecinos.
- Predecí y corré también desde 0,95, con el mismo paso. ¿Qué falla descubre esta salida que la de 0,50 no?

**Para retomar:** guardá el programa y su salida. Si cortás acá, seguí otro día con la parte 3.

## 3. Cuatro pasos distintos (25 min)

La misma fila, ahora desde 0,20. Poné un `#` adelante del `print` que está adentro de `ajustar`: Python saltea lo que sigue a un `#`.

| Paso | Predicción | Frena en | Movimientos | Distancia a la proporción |
| --- | --- | --- | --- | --- |
| 0,4 | | | | |
| 0,3 | | | | |
| 0,05 | | | | |
| 0,01 | | | | |

- Predecí la fila de 0,4 a mano. ¿Qué pasa con el vecino de arriba después del primer movimiento?
- Corré los cuatro y completá la tabla.
- Alguien mira las filas de 0,4 y 0,3 y dice: «Los pasos grandes frenan lejos». ¿Qué muestra la fila de 0,3? Escribí una frase sobre los pasos grandes que sí firmarías.
- ¿Por qué ninguna fila da la proporción exacta?

**Para retomar:** guardá la tabla.

## 4. Empezar con pasos largos y terminar con cortos (30 min)

Cambiá el programa: cuando ningún vecino mejora, en lugar de frenar, que **parta el paso a la mitad** y siga. Recién frena si el paso ya era de 0,01 o menos.

- Escribí primero el cambio en palabras. ¿Qué parte de `ajustar` se toca?
- Agregá un contador de **vueltas** del `while`, y que la función devuelva también ese número. Una vuelta que no mueve a p también cuesta: hay que medir los vecinos.
- Predecí los dos primeros lugares a los que se muda p saliendo de 0,20 con paso 0,4. Corré y compará.
- Medí las vueltas del programa original con paso 0,01, desde 0,20. ¿Cuál de los dos dio menos vueltas? ¿Cuál quedó más cerca?
- Explicá por qué tu versión también termina.

**Para retomar:** guardá las dos versiones. Usá una hoja limpia para la última parte.

## 5. El informe de los dos pasos (20 min)

En un equipo ajustaron dos filas de la misma tabla. Este es el informe:

| Fila | Cuentas | Desde | Paso | Frenó en | Movimientos | Sorpresa promedio |
| --- | --- | --- | --- | --- | --- | --- |
| «muy» | «bien» 9, «mal» 1 | 0,5 | 0,05 | 0,90 | 8 | 0,469 |
| «más» | «tarde» 2, «lejos» 1 | 0,5 | 0,01 | 0,67 | 17 | 0,918 |

«El paso de 0,01 hizo más del doble de movimientos y terminó con casi el doble de sorpresa. Queda demostrado que el paso chico ajusta peor. Usemos 0,05 en toda la tabla».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con la prueba que lo apoya y lo que esa prueba no demuestra.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

Los casos, los datos y los programas son propios.
