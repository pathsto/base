# Leer el texto desde un archivo

Hasta ahora los datos iban escritos adentro del programa. Un texto largo conviene guardarlo aparte, en un archivo, y que el programa lo lea. Es lo primero nuevo de Python en esta clase.

Caso ficticio. En una carpeta hay un archivo de texto, `texto.txt`, con un solo renglón: `hoy sopló y hoy llueve`. En la misma carpeta está `leer.py`:

```python
with open("texto.txt", encoding="utf-8") as archivo:
    texto = archivo.read()
tokens = texto.split()
tokens.append("<fin>")
print(tokens)
```

Se corre desde esa carpeta con `python3 leer.py` y sale:

```text
['hoy', 'sopló', 'y', 'hoy', 'llueve', '<fin>']
```

## Línea por línea

- **`open("texto.txt", encoding="utf-8")`** abre el archivo para leerlo. El nombre va entre comillas y se busca en la carpeta desde la que corrés el programa.
- **`with … as archivo:`** le pone el nombre `archivo` mientras se cumplen las líneas corridas. Al terminar esas líneas, Python lo cierra.
- **`archivo.read()`** devuelve todo el contenido en un solo string.
- **`texto.split()`** corta ese string en los espacios y en los saltos de línea, y devuelve la lista de pedazos. Varios espacios seguidos cuentan como un solo corte.
- **`append`** ya lo conocés: agrega el token de final a la lista.

Leer el archivo no lo cambia. `<fin>` queda en la lista, no en `texto.txt`.

## Para qué va encoding="utf-8"

Un archivo guarda números, no letras. La **codificación** (*encoding*) es la regla que dice qué letra es cada número. UTF-8 es la más usada hoy, y es la que conviene elegir al guardar.

Si no la indicás, en Python 3.14 la regla depende de la computadora. El mismo programa puede andar en la tuya y leer mal en otra. Leído con `encoding="cp1252"`, una regla que todavía usan algunas computadoras con Windows, el mismo archivo da:

```text
['hoy', 'soplÃ³', 'y', 'hoy', 'llueve', '<fin>']
```

No hubo ningún aviso. Para el programa, `soplÃ³` es un token como cualquier otro, y va a contar con él.

Otras veces sí hay un aviso. Si el archivo se guardó con otra regla y lo leés como UTF-8, Python puede detenerse con un `UnicodeDecodeError`. Se arregla guardando el archivo otra vez, en UTF-8. Si el nombre está mal o el archivo está en otra carpeta, el error es `FileNotFoundError`.

## Un token es lo que quedó entre dos espacios

`split` no sabe qué es una palabra. Con `Hoy llueve, y hoy sopla.` salen `Hoy`, `llueve,`, `y`, `hoy` y `sopla.`, con la coma y el punto pegados. Para la tabla, `Hoy` y `hoy` son dos tokens distintos y cada uno tiene su fila.

En esta clase, los textos vienen en minúsculas y sin signos, para no tener que decidir eso ahora.

## Completá la razón

Copiá en tu hoja y completá antes de seguir:

- Si `texto.txt` tiene 40 palabras separadas por espacios, `tokens` tiene ____ elementos, porque ____.
- Si aparto cada frase en un renglón distinto, la lista ____, porque ____.
- Si `texto.txt` está vacío, `tokens` es ____.

Guardá tus respuestas. La práctica las pone a prueba.

> **Fuentes.** Las reglas de Python se explican con palabras propias a partir de [El tutorial de Python, sección 7.2](https://docs.python.org/es/3.14/tutorial/inputoutput.html#reading-and-writing-files), y [Tipos integrados, `str.split`](https://docs.python.org/es/3.14/library/stdtypes.html#str.split), de la Python Software Foundation. Solo enlace. Los programas y los ejemplos son propios.
