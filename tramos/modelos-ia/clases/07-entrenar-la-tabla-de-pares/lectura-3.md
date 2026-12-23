# Entrenar la tabla sin contar

Contar los pares de un texto y dividir da una tabla de probabilidades. Ahora vas a llegar a una muy parecida sin contar cuántas veces sigue cada token: ajustando puntajes de a poco.

## Con qué se mide

La **sorpresa** (*surprise*) de lo que siguió es cuántas veces hay que partir 1 al medio para llegar a la probabilidad que el modelo le daba. Se mide en bits. Con 1/2 es 1 y con 1/4 es 2. Cuanto más probable era para el modelo lo que pasó, menos sorpresa. El promedio sobre todos los pares del texto es la medida del error. En otros textos aparece como *loss* o *cross-entropy*.

## Un empujón a mano

Una fila tiene dos opciones, `sol` y `mar`, las dos con puntaje 0. En el texto, a esa palabra le siguió `sol` dos veces y `mar` una. Los empujones son de 1 punto.

| Probabilidad | 4/5 | 2/3 | 1/2 | 1/3 | 1/5 |
| --- | --- | --- | --- | --- | --- |
| Sorpresa | 0.322 | 0.585 | 1.000 | 1.585 | 2.322 |

Primero se prueba el puntaje de `sol`:

| Puntajes (`sol`, `mar`) | Probabilidades | Sorpresa promedio |
| --- | --- | --- |
| como está: 0, 0 | 1/2, 1/2 | (1 + 1 + 1) / 3 = 1.000 |
| más: 1, 0 | 2/3, 1/3 | (0.585 + 0.585 + 1.585) / 3 = 0.918 |
| menos: −1, 0 | 1/3, 2/3 | (1.585 + 1.585 + 0.585) / 3 = 1.252 |

Gana «más», así que `sol` queda en 1. Después le toca a `mar`, con `sol` ya en 1:

| Puntajes (`sol`, `mar`) | Probabilidades | Sorpresa promedio |
| --- | --- | --- |
| como está: 1, 0 | 2/3, 1/3 | 0.918 |
| más: 1, 1 | 1/2, 1/2 | 1.000 |
| menos: 1, −1 | 4/5, 1/5 | (0.322 + 0.322 + 2.322) / 3 = 0.989 |

Ninguna baja la sorpresa: `mar` se queda en 0. La fila terminó en 2/3 y 1/3, lo mismo que contar. Acá salió justo porque la diferencia que hacía falta era de 1 punto. Con otras cuentas, un paso de 1 frena cerca y uno más chico se acerca más.

## Toda la tabla

El programa de la práctica hace eso con cada puntaje de cada fila. Una vuelta completa por la tabla es una **pasada** (*pass*). Esta es la parte central:

```python
original = puntajes[actual][siguiente]
ahora = sorpresa(puntajes, pares)
puntajes[actual][siguiente] = original + paso
mas = sorpresa(puntajes, pares)
puntajes[actual][siguiente] = original - paso
menos = sorpresa(puntajes, pares)
if mas < ahora:
    puntajes[actual][siguiente] = original + paso
elif menos < ahora:
    puntajes[actual][siguiente] = original - paso
else:
    puntajes[actual][siguiente] = original
```

`puntajes` es un diccionario de diccionarios. `puntajes["la"]` es la fila de `la`, y `puntajes["la"]["gata"]`, el puntaje de `gata` en esa fila. El programa no guarda en ningún lado cuántas veces apareció un par. Solo mira si la sorpresa baja.

## Dos casos que contar resuelve distinto

**Un par que nunca apareció.** Contando, su probabilidad es exactamente 0. Entrenando, bajar su puntaje deja más lugar para los que sí aparecieron, y la sorpresa baja un poco. En la pasada siguiente vuelve a pasar. En las cuentas exactas, el puntaje sigue bajando y la probabilidad se acerca a 0, pero no llega: ninguna potencia de 2 vale 0. Si redondeás, en la pantalla se ve `0.0`.

**Una fila sin ningún par.** Si un token nunca tiene otro detrás, como el que marca el final del texto, mover sus puntajes no cambia ninguna sorpresa. No se entrena y queda como empezó. Con todos los puntajes en 0, reparte en partes iguales. Eso no lo aprendió de ningún ejemplo.

## Decidí antes de probar

Dos personas entrenan con el mismo texto. Una empieza con todos los puntajes en 0 y la otra, con todos en 5. ¿Qué van a tener igual y qué no? Escribí qué mirarías para saber si aprendieron lo mismo. Guardá tu decisión para la práctica.

## Para llevarte

- Elevá 2 a cada puntaje y dividí por el total: siempre salen probabilidades positivas que suman 1.
- Solo importan las diferencias dentro de una fila. Compará probabilidades, no puntajes.
- Dividir los puntajes por la temperatura da lo mismo que elevar las proporciones y volver a dividir.
- Entrenar es repetir empujones que bajan la sorpresa. Lo nunca visto se acerca a 0, y una fila sin ejemplos no aprende.

> **Fuente:** la sorpresa en bits y su relación con *cross-entropy* se apoyan en [Dive into Deep Learning, §3.1.2.3](https://d2l.ai/chapter_linear-classification/softmax-regression.html), de Aston Zhang, Zachary C. Lipton, Mu Li y Alexander J. Smola, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El texto usa derivadas para saber hacia dónde mover cada puntaje; acá se prueba a los dos lados. El método, el programa y los ejemplos son propios.
