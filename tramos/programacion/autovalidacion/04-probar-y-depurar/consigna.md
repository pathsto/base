# Desafío 4 · Probar y depurar bucles y funciones

Cubre las clases 12 a 15 y se resuelve con lo visto hasta la 15.

**Si hiciste solo las clases esenciales, hay una versión más corta.** Que tus pruebas descubran cada falla usa las clases 14 y 15, para profundizar: podés saltearlo. Entregá las pruebas que hayas escrito y tu programa arreglado, y validá con «esencial».

Recibís un programa corto que no cumple su pedido. Escribís pruebas que descubran las fallas, lo arreglás y validás tu trabajo con un agente o con los casos para comparar. No hay parte escrita y no hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/controlflow.html). El asistente entra recién para validar.
- **Dónde se hace.** En [Python Tutor](https://pythontutor.com/visualize.html), con Python 3.11, gratis, sin cuenta y sin instalar nada. Si no abre, usá la consola de [python.org/shell](https://www.python.org/shell/) o seguí las llamadas con lápiz.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar cuando quieras y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 16 o con otro tramo aunque no lo hayas terminado.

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

## Qué tenés que lograr

1. **Lo esperado sale del pedido.** En todas tus pruebas, el segundo número es el que corresponde según las cinco reglas.
2. **Tus pruebas descubren las fallas.** Por cada falla del programa hay una prueba que la descubre aunque las otras ya estén arregladas. Y si un programa rompe una de las cinco reglas, alguna de tus pruebas no coincide.
3. **Tu programa cumple el pedido.** Devuelve lo que corresponde con cualquier entrada permitida, no solo con las que probaste.

## Qué entregás

Un solo texto con dos partes:

- **Tus pruebas**, una por renglón, con la llamada y lo esperado: `print(cambios([3, 4], 10), 0)`. Poné las que hagan falta. Escribí lo esperado antes de correr.
- **Tu programa arreglado**, entero, sin los `print` que agregaste para mirar.

`cambios` tiene que conservar su nombre y sus dos parámetros. Lo demás lo podés escribir como quieras: sumar funciones, sacar `gasta` o empezar de cero.

Guardá también una copia del programa recibido. Tus pruebas tienen que servir para los dos.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*, que conserva los espacios del código. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá tus pruebas y tu programa, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un caso concreto. Si falta algo, te da una pista y no la solución. Corregí, corré todas tus pruebas de nuevo y volvé a pegar tu trabajo.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que corrió algo que no corrió o aprobar de más. No le creas sin mirar:

- Pedile la entrada concreta, lo esperado y lo que devolvió tu programa. Hacelo también cuando diga «logrado».
- **Lo esperado** lo comprobás con las reglas del pedido, en papel.
- **Lo que devuelve tu programa** lo comprobás corriendo esa llamada en Python Tutor, paso a paso.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae entradas con su resultado para tu programa y versiones falladas para tus pruebas. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

### Tres preguntas más, si querés

[`autoevaluacion.json`](autoevaluacion.json) trae tres preguntas de opción múltiple sobre otros casos. Son optativas. Por ahora el sitio no las muestra: en el archivo, `correcta` es la posición de la respuesta, contando desde 0, y `explicacion` dice qué pasa con cada opción.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los tres objetivos quedan en «logrado»** y tenés, para cada uno, el caso concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **Todas tus pruebas coinciden con el programa recibido.** Tomá las reglas de a una y preguntate: si el programa rompiera esta, ¿con qué lista se notaría? Volvé a la [lectura 2 de la clase 14](../../clases/14-pruebas-que-buscan-contraejemplos/lectura-2.md).
- **Descubrís las fallas del programa, pero se te escapa otra versión.** Tomá una lista tuya y cambiá una sola cosa: el orden, el `largo` o qué corte viene después de uno que no entra.
- **Una prueba falla y no sabés por qué.** Escribí qué tendría que valer `queda` al terminar cada vuelta y buscá la primera diferencia. Volvé a la [lectura 2 de la clase 15](../../clases/15-depurar-por-hipotesis/lectura-2.md).
- **Arreglaste algo y falla una prueba que antes pasaba.** Revisá lo esperado con el pedido antes de deshacer nada. Volvé a la [lectura 3 de la clase 15](../../clases/15-depurar-por-hipotesis/lectura-3.md).
- **Python se detiene con un error.** Leé la última línea y revisá los dos puntos y los espacios de la línea que marca.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, los programas y las preguntas son propios. Probar un juego de pruebas con versiones cambiadas del programa adapta la introducción de [Mutation testing](https://en.wikipedia.org/w/index.php?title=Mutation_testing&oldid=1392387244), de colaboradores de Wikipedia, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
