# El ensayo del oral

**Ayuda permitida: sin ayuda.** No leas «El caso» hasta tener el reloj listo. Es ficticio.

Es un ensayo. Te muestra dónde te trabás antes de hacer un caso de la [evaluación del tramo](https://github.com/pathsto/base/blob/main/tramos/programacion/evaluacion/casos.md).

## Preparar (5 min)

Necesitás un reloj, papel y lápiz. Elegí cómo lo vas a hacer:

- **Con otra persona.** Abran esta página las dos personas. Vos no bajes hasta el final: ahí está el resultado del cambio. La otra persona mira el reloj, te lee ese resultado recién cuando ya dijiste tu predicción y te hace una de las repreguntas. No hace falta que sepa programar.
- **Sin otra persona.** Hablá igual en voz alta, como si le explicaras a alguien. No lo escribas antes. Al final, contestá en voz alta una repregunta.
- **Si no hablás o ahora no podés hacerlo en voz alta.** Elegí igual una de las dos anteriores y hacelo como te comunicás siempre: con señas, con una aplicación que lea en voz alta lo que escribís o escribiendo de corrido. Si tu vía lleva más tiempo, seguí hasta terminar y anotá cuánto usaste. No vuelvas atrás a corregir. Donde dice «decí», seguí por tu vía.

Este reparto es nuestro. Podés usar otro.

| Minutos | Qué hacés |
| --- | --- |
| 0 a 3 | Leés el pedido y decís cómo lo resolverías a mano |
| 3 a 9 | Trazás la función, línea por línea |
| 9 a 13 | Decidís si se puede usar y lo justificás |
| 13 a 16 | Escribís la variante |
| 16 a 20 | Predecís el efecto del cambio, mirás el resultado y contestás una repregunta |

## El caso (20 min)

Poné el reloj y recién ahí leé.

Una huerta anota quién riega cada día, una persona por día. Pide: **«Recibís los nombres en orden, desde el día 1. Cuando alguien vuelve a regar, contá cuántos días pasaron desde su turno anterior: del día 1 al día 3 pasaron 2. Devolvé la espera más corta de todas. Si nadie repite, devolvé 0»**.

```python
def descanso(turnos):
    ultimo = {}
    menor = 0
    dia = 0
    for p in turnos:
        dia = dia + 1
        if p in ultimo:
            espera = dia - ultimo[p]
            if menor == 0 or espera < menor:
                menor = espera
        ultimo[p] = dia
    return menor
```

1. Decí cómo lo resolverías con lápiz, sin mirar el código.
2. Trazá `descanso(["Eva", "Raúl", "Eva", "Eva"])`. En cada vuelta decí `dia`, qué guarda `ultimo` y cuánto vale `menor`.
3. La huerta quiere usarla mañana. Decí qué contestás y con qué lo respaldás. Incluí un caso que probarías y algo que no sabés.
4. Escribí una variante que devuelva la espera **más larga**. Si nadie repite, sigue siendo 0.
5. Alguien cambia la función: pone la línea 11 adentro de un `else:` del `if` de la línea 7. Así, `ultimo[p] = dia` se cumple solo la primera vez que aparece cada persona. Decí qué va a devolver con la misma lista del punto 2 y por qué. Decí también con qué listas estás seguro de que no cambia nada. Después mirá el resultado, al final de la página.

**Repreguntas, para elegir una:** «¿Por qué `menor` puede empezar en 0 sin confundirse con una espera?». «¿Cuántas vueltas da con 30 días? ¿Y con 60?». «Acertaste la predicción. ¿Qué demuestra eso?».

Si te trabás más de un minuto, anotá dónde y pasá a lo siguiente. A los 20 minutos, pará, salvo que tu vía lleve más tiempo. Lo que quedó afuera también es un resultado.

## Anotar y comparar (10 min)

1. Sin corregir nada, escribí en una línea lo que dijiste en cada punto, tu predicción y dónde te trabaste. Poné al lado tu confianza, de 1 a 5.
2. Pegá esas líneas en el sitio y recién después abrí la resolución. Copiá al lado de cada renglón de su lista la frase que dijiste. Si no hay frase, ese punto falta.

## El resultado del cambio

No lo leas antes de decir tu predicción. Con `["Eva", "Raúl", "Eva", "Eva"]`, la función cambiada devuelve 2.

El caso, la función y el reparto son propios. Lo que pide el oral sale del [plan del tramo](https://github.com/pathsto/base/blob/main/tramos/programacion/tramo.json).
