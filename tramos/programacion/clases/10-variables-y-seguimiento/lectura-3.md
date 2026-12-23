# Lo que entra es un string

`5` es un número. `"5"` es un string que tiene una cifra. Con `print` los dos salen iguales, pero `+` los trata distinto:

- Entre dos números, suma. `5 + 3` da 8.
- Entre dos strings, los pega. `"5" + "3"` da `"53"`.
- Entre un string y un número, Python se detiene con un error.

## Pedir un dato

`input` muestra una pregunta, espera que alguien escriba y devuelve lo escrito. **Siempre lo devuelve como string**, aunque sean cifras. `int` arma un número entero a partir de un string.

Caso ficticio. Alguien escribe 4.

```python
texto = input("Pasajes: ")
pasajes = int(texto)
print(texto + texto)
print(pasajes + pasajes)
```

Salen `44` y `8`. La línea 2 no cambió `texto`: hizo un número y se lo dio a `pasajes`. También se puede escribir en una sola línea: `pasajes = int(input("Pasajes: "))`.

## Cuando Python se detiene

Empezá por la **última línea** del mensaje. Dice el tipo de error y qué pasó. Después mirá en qué línea del programa se detuvo.

| Línea del programa | Última línea del mensaje |
| --- | --- |
| `print(copa)`, si solo existe `copia` | `NameError: name 'copa' is not defined. Did you mean: 'copia'?` |
| `print("4" + 1)` | `TypeError: can only concatenate str (not "int") to str` |
| `print(int("4 kg"))` | `ValueError: invalid literal for int() with base 10: '4 kg'` |
| `print("Hola"` | `SyntaxError: '(' was never closed` |

`str` es el tipo de los strings e `int`, el de los números enteros.

- Con un `SyntaxError`, Python no pudo leer el programa. No se cumplió **ninguna** línea.
- Con los otros tres, las líneas de arriba ya se cumplieron. Lo que mostraron sigue en la pantalla.

La línea donde se detuvo es donde se notó el problema. La causa puede estar más arriba.

Estos mensajes son de Python 3.14.3, y 3.11 da los mismos. El texto cambia entre versiones: con 3.9.6, el paréntesis sin cerrar dice `unexpected EOF while parsing` y el `NameError` no sugiere otro nombre. Guiate por el tipo de error y por la línea.

## Decidí antes de probar

Caso ficticio. Alguien escribe 20.

```python
edad = input("Edad: ")
print("Este año:", edad)
print("En un año:", edad + 1)
```

Escribí qué sale, si el programa llega al final y qué cambiarías. Guardá tu decisión. En el chequeo vuelve este programa.

## Para llevarte

- En una asignación, primero se calcula la derecha. Después, el nombre de la izquierda pasa a referirse al resultado.
- Una línea ya cumplida no se vuelve a hacer. Si cambiás un nombre, los resultados anteriores quedan como estaban.
- Dos nombres pueden referirse al mismo objeto. Asignar mueve un solo nombre.
- `input` devuelve un string. Para hacer cuentas, convertí con `int`.

Las reglas de Python se explican con palabras propias a partir de [Funciones incorporadas](https://docs.python.org/es/3.14/library/functions.html) y [El tutorial de Python, capítulo 8](https://docs.python.org/es/3.14/tutorial/errors.html), de la Python Software Foundation. Solo enlace. Los mensajes de error salen de ejecutar esas líneas. Los programas y los ejemplos son propios.
