# Qué hizo cada empujoncito

Casos ficticios. Las salidas son de ejecutar los programas con Python 3.14.3. Con 3.11.11 y 3.12.8 salió lo mismo. Las cuentas a mano usan la tabla de tres decimales, y 1 de diferencia en el último vale.

## 1. Cinco movimientos a mano

La fila es `{"frío": 5, "calor": 1}`. La proporción contada es 5 de 6: 0,833.

p sube: hay cinco casos de «frío» y uno solo de «calor».

| Movimiento | p | Más abajo | Donde está | Más arriba | Decisión |
| --- | --- | --- | --- | --- | --- |
| 1 | 0,50 | 0,45 da 1,104 | 1,000 | 0,55 da 0,910 | ir a 0,55 |
| 2 | 0,55 | 0,50, ya medido | 0,910 | 0,60 da 0,835 | ir a 0,60 |
| 3 | 0,60 | 0,55, ya medido | 0,835 | 0,65 da 0,770 | ir a 0,65 |
| 4 | 0,65 | 0,60, ya medido | 0,770 | 0,70 da 0,719 | ir a 0,70 |
| 5 | 0,70 | 0,65, ya medido | 0,719 | 0,75 da 0,679 | ir a 0,75 |

Por ejemplo, en 0,55: (5 × 0,862 + 1 × 1,152) ÷ 6 = 5,462 ÷ 6 = 0,910. En 0,60, la suma es 5,007 y dividida por 6 da 0,8345: anotar 0,834 también vale.

**La sorpresa bajó** 0,090 en el primer movimiento y 0,040 en el quinto. Cada movimiento mejora menos que el anterior: p se acerca al fondo del valle.

**No frenó.** Falta medir 0,80: (5 × 0,322 + 2,322) ÷ 6 = 0,655. Es menos que 0,679, así que hay un sexto movimiento.

**La distancia** a la proporción es 0,833 − 0,75 = 0,083.

No demuestra: que en otro texto «frío» siga a «hace» cinco de cada seis veces. Son seis casos.

## 2. Del papel al programa

Los huecos, en orden: `-math.log2(p)`, `1 - p`, `vecino > 0 and vecino < 1` y `False`. En el tercero también vale `0 < vecino and vecino < 1`.

`round(sorpresa(0.5), 3)`, `round(sorpresa(0.25), 3)` y `round(sorpresa(0.85), 3)` dan `1.0`, `2.0` y `0.234`, como la tabla.

Con paso 0,05 desde 0,50 sale:

```text
1 0.55 0.911
2 0.6 0.834
3 0.65 0.77
4 0.7 0.718
5 0.75 0.679
6 0.8 0.655
7 0.85 0.652
[0.85, 7]
```

A mano daba 0,910, 0,835 y 0,719, y el programa muestra 0,911, 0,834 y 0,718. No es un error: la tabla ya venía redondeada y el programa redondea recién al final. Python escribe `0.77` porque no muestra el último cero.

**Por qué frena en 0,85.** Los vecinos dan 0,655 en 0,80 y 0,680 en 0,90, y los dos son más que 0,652. La proporción, 0,833, no está entre los números que se prueban: de a 0,05 se pasa de 0,80 a 0,85. Quedó a 0,017.

Si predijiste 0,80, tu cuenta era razonable: 0,655 y 0,652 están muy cerca, y había que medir uno más.

**Desde 0,95** da `[0.85, 2]`. Un programa que solo prueba hacia arriba se queda en 0,95, y desde 0,50 no se nota.

## 3. Cuatro pasos distintos

| Paso | Frena en | Movimientos | Distancia a 0,833 |
| --- | --- | --- | --- |
| 0,4 | 0,6 | 1 | 0,233 |
| 0,3 | 0,8 | 2 | 0,033 |
| 0,05 | 0,85 | 13 | 0,017 |
| 0,01 | 0,83 | 63 | 0,003 |

**Con 0,4,** p pasa de 0,2 a 0,6. Desde ahí, el vecino de arriba es 1 y no se prueba. El de abajo es 0,2, de donde venía, y da más. Frena.

**La fila de 0,3** frena más cerca que la de 0,4, con dos movimientos. Pasó por 0,5 y cayó en 0,8, que está cerca de la proporción. Una frase para firmar: «Un paso grande **puede** frenar lejos. Que caiga cerca depende de desde dónde sale y de la proporción, que antes de contar no se conoce». Lo que sí se sabe en las cuatro filas es que la distancia no pasa de un paso.

**Ninguna da la proporción exacta** porque 5 de 6 es 0,8333… y no se termina de escribir. Con estos pasos se prueban números de hasta dos decimales.

No demuestra: que 0,01 sea siempre el paso que conviene. Costó 50 movimientos más que 0,05 para acercarse poco más de 0,01.

## 4. Empezar con pasos largos y terminar con cortos

Se toca lo que pasa cuando `mejor == p`. Antes frenaba siempre. Ahora frena solo si el paso ya es chico.

```python
import math

def sorpresa(p):
    return -math.log2(p)

def promedio(p, frio, calor):
    total = frio * sorpresa(p) + calor * sorpresa(1 - p)
    return total / (frio + calor)

def ajustar_por_mitades(p, paso, frio, calor):
    movimientos = 0
    vueltas = 0
    sigue = True
    while sigue:
        vueltas = vueltas + 1
        mejor = p
        for vecino in [round(p + paso, 4), round(p - paso, 4)]:
            if vecino > 0 and vecino < 1:
                if promedio(vecino, frio, calor) < promedio(mejor, frio, calor):
                    mejor = vecino
        if mejor == p:
            if paso > 0.01:
                paso = paso / 2
            else:
                sigue = False
        else:
            p = mejor
            movimientos = movimientos + 1
        print(vueltas, p, paso)
    return [p, movimientos, vueltas]

cuentas = {"hace": {"frío": 5, "calor": 1}}
fila = cuentas["hace"]
print(ajustar_por_mitades(0.2, 0.4, fila["frío"], fila["calor"]))
```

```text
1 0.6 0.4
2 0.6 0.2
3 0.8 0.2
4 0.8 0.1
5 0.8 0.05
6 0.85 0.05
7 0.85 0.025
8 0.825 0.025
9 0.825 0.0125
10 0.8375 0.0125
11 0.8375 0.00625
12 0.8313 0.00625
13 0.8313 0.00625
[0.8313, 6, 13]
```

Los dos primeros lugares a los que se muda son 0,6 y 0,8. El `print` del final de cada vuelta es optativo y muestra el recorrido.

**La comparación.** El original con paso 0,01 hace 63 movimientos y 64 vueltas, porque la última comprueba que hay que frenar. El nuevo hace 13 vueltas. Quedó en 0,8313, a 0,002 de la proporción, y el original en 0,83, a 0,003. Acá gana en las dos cosas.

Si tu programa frena apenas el paso baja a 0,01 o menos, sin medir los vecinos con ese último paso, da `[0.8375, 5, 11]`: menos vueltas y un poco más lejos que el original. No es la regla de la consigna, pero vale si dijiste cuál usaste y lo comparaste así.

**Por qué termina.** Con cada paso, los movimientos se acaban, como en el original. Y el paso se parte pocas veces: de 0,4 llega a menos de 0,01 en seis mitades.

No demuestra: que partir el paso gane siempre. Con una fila de 1 y 1, desde 0,5 y con el mismo paso inicial de 0,4, pierde: hace 7 vueltas y el original con paso 0,01, una sola. Ya estaba en el fondo.

## 5. El informe de los dos pasos

No firmaría la conclusión. Compara dos pasos **en dos filas distintas**. La sorpresa promedio del final depende sobre todo de las cuentas de cada fila. En «muy» casi siempre siguió lo mismo. En «más», los casos están más repartidos y ningún número baja mucho de 0,918.

La prueba que falta es correr los dos pasos en la misma fila, desde el mismo lugar:

| Fila | Paso | Frena en | Movimientos | Sorpresa promedio |
| --- | --- | --- | --- | --- |
| «muy», 9 y 1 | 0,05 | 0,90 | 8 | 0,469 |
| «muy», 9 y 1 | 0,01 | 0,90 | 40 | 0,469 |
| «más», 2 y 1 | 0,05 | 0,65 | 3 | 0,919 |
| «más», 2 y 1 | 0,01 | 0,67 | 17 | 0,918 |

El paso chico no ajustó peor en ninguna. En «muy» dio lo mismo y en «más», un poco mejor. Lo que sí es cierto es que hizo más movimientos.

Se puede firmar cualquiera de estas, u otra que diga lo mismo:

- «Rechazado. La diferencia de sorpresa viene de las filas, no del paso».
- «Autorizado el paso de 0,05 porque cuesta menos movimientos y en estas dos filas pierde a lo sumo 0,001 de sorpresa. No porque ajuste mejor».
- «Pendiente hasta probar los dos pasos en las mismas filas».

Si aprobaste 0,05 mirando solo la tabla del informe, la decisión puede resultar buena, pero la razón que da el informe no la apoya.

También es cierto que dos filas son pocas para decidir «en toda la tabla». Es una objeción válida. Sola, no encuentra la falla de la comparación.

No demuestra: qué paso conviene en las filas que no se probaron.

Los casos, los datos y los programas son propios.
