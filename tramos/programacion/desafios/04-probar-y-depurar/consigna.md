**`comprobar.py` es para el final.** Compara tus pruebas y tu programa con el pedido, y adentro trae una solución. Cuando termines, bajalo desde «Archivos de trabajo» y seguí los pasos de «Comprobá tu trabajo».

Recibís un programa corto que no cumple su pedido. Escribís pruebas que descubran las fallas y lo arreglás.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hacé los objetivos 1 y 3;** el 2 usa las clases 14 y 15, para profundizar. Entregá las pruebas que hayas escrito y tu programa arreglado, y escribí «esencial» en `VERSION` al comprobar.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/controlflow.html). El asistente entra recién después de comprobar, si querés pistas.
- **Dónde se hace.** En [Python Tutor](https://pythontutor.com/visualize.html), con Python 3.11, gratis, sin cuenta y sin instalar nada. Si no abre, usá la consola de [python.org/shell](https://www.python.org/shell/) o seguí las llamadas con lápiz.

## El pedido

Caso ficticio. Un taller corta carteles de un rollo de papel y quiere saber cuántas veces va a tener que cambiar el rollo.

1. Empieza con un rollo nuevo de `largo` metros. Ponerlo no cuenta como cambio.
2. Hace los cortes en el orden de la lista. Cada corte usa sus metros del rollo que está puesto.
3. Si lo que queda alcanza, corta. Si alcanza justo, también.
4. Si no alcanza, cambia el rollo por uno nuevo de `largo` metros y hace ese corte del nuevo. Lo que quedaba del anterior se descarta.
5. Un corte de más metros que `largo` no se puede hacer. Se saltea: no usa papel y no hace cambiar el rollo.

`cambios(cortes, largo)` devuelve cuántas veces se cambió el rollo. Con la lista vacía devuelve 0. No muestra nada en la pantalla y no modifica la lista que recibe.

**Qué puede entrar.** `cortes` es una lista de números enteros de 1 en adelante, que puede estar vacía. `largo` es un entero de 1 en adelante.

## El programa que recibís

Quien lo escribió dice: «Lo probé tres veces y anda». Las tres pruebas coinciden, y el programa tiene más de una falla.

```python
def gasta(corte, largo):
    if corte > largo:
        return 0
    return corte
def cambios(cortes, largo):
    queda = largo
    veces = 0
    for corte in cortes:
        if corte >= queda:
            veces = veces + 1
            queda = largo
        else:
            queda = queda - gasta(corte, largo)
    return veces
print(cambios([3, 4], 10), 0)
print(cambios([8, 8], 10), 1)
print(cambios([4, 6, 5], 10), 1)
```

## Qué entregás

Un solo texto con dos partes:

- **Tus pruebas**, una por renglón, con la llamada y lo esperado: `print(cambios([3, 4], 10), 0)`. Poné las que hagan falta. Escribí lo esperado antes de correr.
- **Tu programa arreglado**, entero, sin los `print` que agregaste para mirar.

`cambios` tiene que conservar su nombre y sus dos parámetros. Lo demás lo podés escribir como quieras: sumar funciones, sacar `gasta` o empezar de cero.

Guardá también una copia del programa recibido. Tus pruebas tienen que servir para los dos.

## Comprobá tu trabajo

Bajá [`comprobar.py`](comprobar.py). Compara tus pruebas y tu programa con el pedido, en tu máquina, con Python 3.9 o posterior. No instala nada ni usa internet.

1. **Abrilo cuando hayas terminado** y mirá solo la parte de arriba. Más abajo trae una solución y las versiones falladas: hay un aviso donde empiezan.
2. **Completá** tus pruebas y tu programa. <!-- con-niveles Si hiciste solo los objetivos 1 y 3, escribí «esencial» entre las comillas de `VERSION`.--> Guardalo y corrélo.
3. **Leé el resultado por objetivo.** Cada caso muestra la entrada, lo esperado y lo que devolvió tu programa.
   - `NO COINCIDE`: hubo un resultado y es otro. Seguí ese caso en papel.
   - `ERROR`: el programa se detuvo o no terminó. No hubo resultado: arreglá eso primero.
   - `FALTA`: los números pueden coincidir, pero tu programa muestra algo en la pantalla o modifica la lista que recibe.
   - `SE ESCAPA`<!-- con-niveles , solo en la completa-->: ninguna prueba tuya nota esa versión fallada.
4. **Corregí y corrélo de nuevo.** Un arreglo puede romper lo que andaba.

El archivo muestra qué casos coinciden y no decide por vos si dominás el tema. Muchos casos que coinciden tampoco lo demuestran para cualquier lista.

**Si no tenés Python en tu máquina,** usá «Compará tu solución»: alcanza sola, con Python Tutor o con lápiz.

### Con tus palabras

**¿Por qué falla en el objetivo 3 el programa que recibiste?** Si el tuyo todavía no coincide en algún caso, contestá sobre el tuyo. Escribí dos o tres oraciones con una entrada, la vuelta en la que se aparta de las reglas y la causa. Después comparala con la parte 4 de «Compará tu solución».

### Si querés ayuda de un asistente

Es optativo. Te da pistas y te hace preguntas, y no decide si está bien. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo antes de abrir la solución.

- **Cuando te pida el trabajo,** pegá en un solo mensaje tus pruebas, tu programa y lo que mostró `comprobar.py`. Si no lo pudiste correr, decíselo.
- Si buscás una entrada y no te sale, decíselo: te la muestra y vos calculás lo esperado.
- **Si dice algo distinto de lo que ves,** calculá ese caso en papel, con las reglas del pedido, y corré la llamada. Vale lo que comprobaste.
- **Si inventa reglas, te da la solución o sigue confundido,** empezá un chat nuevo o seguí sin él.

## Si te trabás

- **Todas tus pruebas coinciden con el programa recibido.** Tomá las reglas de a una y preguntate: si el programa rompiera esta, ¿con qué lista se notaría? Volvé a la [lectura 2 de la clase 14](../../clases/14-pruebas-que-buscan-contraejemplos/lectura-2.md).
- **Descubrís las fallas del programa, pero se te escapa otra versión.** Tomá una lista tuya y cambiá una sola cosa: el orden, el `largo` o qué corte viene después de uno que no entra.
- **Una prueba falla y no sabés por qué.** Escribí qué tendría que valer `queda` al terminar cada vuelta y buscá la primera diferencia. Volvé a la [lectura 2 de la clase 15](../../clases/15-depurar-por-hipotesis/lectura-2.md).
- **Arreglaste algo y falla una prueba que antes pasaba.** Revisá lo esperado con el pedido antes de deshacer nada. Volvé a la [lectura 3 de la clase 15](../../clases/15-depurar-por-hipotesis/lectura-3.md).
- **Python se detiene con un error.** Leé la última línea y revisá los dos puntos y los espacios de la línea que marca.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte 1.

> **Fuente:** el caso, los programas y las preguntas son propios. Probar un juego de pruebas con versiones cambiadas del programa adapta la introducción de [Mutation testing](https://en.wikipedia.org/w/index.php?title=Mutation_testing&oldid=1392387244), de colaboradores de Wikipedia, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es).
