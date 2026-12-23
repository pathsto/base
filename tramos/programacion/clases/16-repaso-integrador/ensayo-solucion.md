# Una respuesta para el ensayo

No hace falta que hayas usado estas palabras. Buscá si dijiste la idea.

**1. El plan.** Escribiría los días en fila y, al lado de cada nombre, el último día en que regó. Cada vez que un nombre vuelve a aparecer, resto y me quedo con la espera más corta.

**2. La traza.**

| Vuelta | `p` | `dia` | `espera` | `menor` | `ultimo` al terminar |
| --- | --- | --- | --- | --- | --- |
| 1 | Eva | 1 | — | 0 | Eva: 1 |
| 2 | Raúl | 2 | — | 0 | Eva: 1, Raúl: 2 |
| 3 | Eva | 3 | 2 | 2 | Eva: 3, Raúl: 2 |
| 4 | Eva | 4 | 1 | 1 | Eva: 4, Raúl: 2 |

Devuelve 1.

**3. La decisión.** Se puede usar. Al empezar cada vuelta, `ultimo` tiene el último día de cada persona que ya regó. Por eso cada turno se compara con el anterior de la misma persona, y `menor` se queda con la espera más corta. Una traza sola no alcanza para decirlo; la razón, sí. Probaría la lista vacía y una en la que nadie repite: las dos dan 0. No sé si la huerta anota los días en que no regó nadie, ni si hay dos personas con el mismo nombre. En los dos casos la función contestaría mal lo que la huerta quiere saber.

Si contestaste «depende» y nombraste una de esas dos cosas como condición, también vale.

**4. La variante.** Cambian el nombre y una condición:

```python
def descanso_largo(turnos):
    ultimo = {}
    mayor = 0
    dia = 0
    for p in turnos:
        dia = dia + 1
        if p in ultimo:
            espera = dia - ultimo[p]
            if espera > mayor:
                mayor = espera
        ultimo[p] = dia
    return mayor
print(descanso_largo(["Eva", "Raúl", "Noé", "Eva", "Raúl", "Raúl"]), 3)
```

Sale `3 3`. Con esa lista, la espera más corta es 1. No hace falta `mayor == 0 or`: cualquier espera es mayor que 0. Si lo dejaste, también cumple.

**5. El cambio.** Predicción: 2. `ultimo` se queda con el **primer** día de Eva. En la vuelta 3 la espera sigue siendo 2. En la 4 calcula 4 − 1 = 3, que no es menor. Seguro que no cambia nada si nadie aparece más de dos veces: con dos turnos, el primero y el anterior son el mismo.

**Repreguntas.**

- Una espera vale 1 o más, porque hay una persona por día. El 0 queda libre para decir «todavía ninguna».
- 30 y 60: una vuelta por día.
- Que tu explicación encaja con esa lista. No demuestra que valga para todas.

## Lista para comparar

| Qué | ¿Lo dijiste? Copiá la frase |
| --- | --- |
| Un plan sin código, con qué hay que recordar | |
| La traza completa, con `ultimo` en cada vuelta | |
| Una decisión, con una razón que no sea solo la traza | |
| Un caso que probarías y algo que no sabés | |
| Una variante que cumple, y cómo lo comprobarías | |
| La predicción con un número y su motivo, **antes** de mirar | |
| Con qué listas el cambio no se nota | |
| La respuesta a una repregunta, con su razón | |

Los renglones vacíos te dicen qué volver a ensayar. Para eso hace falta un caso que no conozcas: pedile a alguien que te arme uno. Una lista completa tampoco reemplaza el oral, porque a vos nadie te repreguntó lo que no se te ocurrió.

Todo el material es propio.
