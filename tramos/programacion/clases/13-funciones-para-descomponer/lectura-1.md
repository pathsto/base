# Definir no es llamar

Caso ficticio. Un local alquila bicicletas a 400 por hora, más 1000 fijos por el casco.

```python
def costo(horas):
    total = horas * 400
    return total + 1000
print("Inicio")
pago = costo(3)
print("A pagar:", pago)
```

## Dos momentos

- **Definir.** La línea 1 empieza con `def` y termina con dos puntos. Hace que el nombre `costo` se refiera a una **función** (*function*): unas líneas guardadas para usarlas después. Esas líneas van corridas y forman el **cuerpo** (*body*). Al definir, Python no cumple el cuerpo.
- **Llamar** (*call*). `costo(3)`, con el nombre y los paréntesis, le pide a la función que trabaje. Python deja la línea 5 en espera, cumple el cuerpo y vuelve a la línea 5.

## Lo que entra y lo que vuelve

- `horas` es el **parámetro** (*parameter*): el nombre que figura en la definición.
- 3 es el **argumento** (*argument*): el valor que se pasa al llamar. Cuando empieza la llamada, `horas` se refiere a ese 3.
- `return` termina la llamada y **devuelve** (*return*) un valor. En la línea 5, `costo(3)` pasa a valer 2200.

Si hay una cuenta entre los paréntesis, Python la hace primero y pasa el resultado. Si hay dos parámetros, el primer argumento va al primero y el segundo, al segundo. Si falta uno, el programa se detiene con un `TypeError`.

## El orden en que pasa

| Paso | Línea | Adentro de `costo` | Afuera | Sale |
| --- | --- | --- | --- | --- |
| 1 | 1 | — | existe `costo` | |
| 2 | 4 | — | | `Inicio` |
| 3 | 5 | empieza la llamada: `horas` es 3 | la línea 5 espera | |
| 4 | 2 | `total` es 1200 | | |
| 5 | 3 | devuelve 2200 | | |
| 6 | 5 | la llamada terminó | `pago` es 2200 | |
| 7 | 6 | — | | `A pagar: 2200` |

Las líneas 2 y 3 están escritas arriba, pero se cumplen después de la 4.

## Adentro y afuera

`horas` y `total` se crean en la llamada y solo se pueden usar en el cuerpo. Si agregás `print(total)` al final, Python se detiene con un `NameError`: afuera no existe ningún `total`. Otra llamada empieza con nombres nuevos.

¿Y si afuera hay un nombre que se escribe igual? Es otro nombre. En los programas de esta clase, si adentro le asignás algo a un nombre, se mueve ese nombre y el de afuera queda donde estaba.

Lo único que vuelve por sí solo es el valor de `return`. Una línea que dice solamente `costo(3)` hace la cuenta y pierde el 2200, porque nadie lo guarda ni lo usa.

Con una lista puede pasar algo más: si la función la cambia por dentro, se ve desde afuera aunque no haya `return`. Lo vas a investigar en la práctica.

Las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, sección 4.8](https://docs.python.org/es/3.14/tutorial/controlflow.html#defining-functions), y [Preguntas frecuentes de programación](https://docs.python.org/es/3.14/faq/programming.html#what-is-the-difference-between-arguments-and-parameters), de la Python Software Foundation. Solo enlace. Que quien llama se detiene y después retoma sale de colaboradores de Wikipedia, [Subrutina](https://es.wikipedia.org/w/index.php?title=Subrutina&oldid=176135466). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Cambios: resumen, programa, tabla y ejemplos propios.
