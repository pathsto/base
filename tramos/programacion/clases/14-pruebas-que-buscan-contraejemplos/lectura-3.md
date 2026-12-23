# Cuando no coincide y cuando coincide todo

## Si una prueba no coincide

Hay una diferencia entre lo esperado y lo que salió. Todavía no sabés de quién es el error. Las pruebas también las escribe alguien.

1. **Volvé al pedido.** Leelo otra vez y hacé la cuenta de nuevo, sin mirar el programa.
2. **Mirá la entrada.** ¿Corriste el caso que querías?
3. **Decidí** entre tres resultados:

| Qué encontraste | Qué anotás |
| --- | --- |
| El pedido confirma lo esperado | Contraejemplo: el programa no cumple |
| El pedido dice otra cosa | La prueba estaba mal. Corregís lo esperado y citás la frase del pedido |
| El pedido no lo aclara | Falta una decisión. Preguntás a quien hizo el pedido |

Caso ficticio. Un cine pide: «Los menores de 6 no pagan. El resto paga 400». Alguien espera que `precio(6)` dé 0, y da 400. Quien tiene 6 años no es menor de 6. La prueba estaba mal. Si «arreglás» la función para que la prueba pase, rompés un programa que cumplía.

Lo que no vale es cambiar lo esperado **porque** salió otra cosa. Se cambia porque lo dice el pedido.

## Encontrar no es arreglar

Un contraejemplo dice **que** hay una falla. No dice en qué línea está. En esta clase, el trabajo termina en un informe que otra persona pueda repetir: la entrada, lo esperado con la frase del pedido y lo que salió. Si la corrección es evidente, como un `>` que tenía que ser `>=`, hacela y **corré de nuevo todas las pruebas**, no solo la que falló.

## Si todo coincide

Escribí lo que probaste, no lo que te gustaría haber probado. Vuelve el museo, con la condición corregida:

> Con 5, 19, 20, 21 y 30 personas devuelve lo pedido. Elegí esos casos por el cambio de precio en 20. No probé las demás cantidades, ni entre esas ni de más de 30. Tampoco 0 personas: el pedido no dice qué hacer.

Comparalo con «cinco pruebas, todas bien: aprobado». El número de pruebas no dice qué se buscó. Diez pruebas de 1 a 10 personas pasan con las tres versiones equivocadas de la lectura anterior.

Para decir algo sobre **todos** los grupos hace falta otra cosa: leer el programa y dar una razón que valga para cualquiera, como el invariante de un bucle. Las pruebas y la razón se ayudan. Ninguna reemplaza a la otra. En la tarjeta A de la apertura, la razón es esta: después de cada comparación tenés el más alto de los números que ya miraste.

## Decidí antes de probar

Caso ficticio. Un juego pide: **«Sumá los puntos de cada ronda. Si en una ronda sale 0, se pierde lo juntado hasta ahí y se sigue jugando»**. Un asistente sugiere esta función.

```python
def puntaje(rondas):
    total = 0
    for puntos in rondas:
        if puntos == 0:
            return 0
        total = total + puntos
    return total
```

Y agrega: «Cuando sale un 0 devuelve 0, porque se perdió todo. La probé con `[5, 3]`, `[5, 0]` y `[0]`, y las tres dan bien».

¿Las tres pruebas son ciertas? ¿Qué programa equivocado sospechás y qué lista lo separa del correcto? Guardá tu decisión para el chequeo.

## Para llevarte

- Lo esperado se escribe antes de correr y sale del pedido.
- Un contraejemplo alcanza para decir que no cumple. Que las pruebas pasen no demuestra que cumpla siempre.
- Elegí un caso típico, el límite y cada lado, el vacío, los repetidos y uno que separe el programa correcto del equivocado probable.
- Si no coincide, primero releé el pedido. Si coincide, anotá qué quedó sin probar.

> **Fuente:** que las pruebas también tienen que ser correctas según la especificación y que conviene repetirlas después de cada cambio adapta [Reading 3: Testing](https://web.mit.edu/6.031/www/sp22/classes/03-testing/), del curso 6.031 del MIT, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, los tres resultados, el modelo de informe, programas y casos propios.
