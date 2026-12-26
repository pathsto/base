# Desafío 3 · Trazar la máquina, predecir y modificar un programa

Cubre las clases 8 a 11 y se resuelve con lo visto hasta la 11.

**Si hiciste solo las clases esenciales, hay una versión más corta.** Las partes 1, 2 y 3, las de la máquina, usan las clases 8 y 9, para profundizar: podés saltearlas. Hacé la parte 4, la de Python, y validá con «esencial».

Recibís dos programas cortos, uno para Little Man Computer y otro en Python. Los dos andan en algunas pruebas y no cumplen su pedido. Los seguís a mano, predecís dónde fallan y los modificás. Después validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las clases 8 a 11, sus tablas de instrucciones y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/controlflow.html#if-statements). Las partes 1 y 2 van en papel, sin simulador. El asistente entra recién para validar.
- **Dónde se prueba.** Después de predecir, podés usar el [simulador de LMC](https://wellingborough.github.io/LMC/LMC0.3.html) y [Python Tutor](https://pythontutor.com/visualize.html). Los dos son gratuitos, sin cuenta y sin instalar nada. Si no abren, alcanza con papel.
- **Cuánto lleva.** Alrededor de una hora y media. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 12 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. Un teleférico tiene cabinas para 5 personas.

### El programa de la máquina

Entra cuántas personas hay, un entero de 0 a 999. Tiene que salir **un solo número: la menor cantidad de cabinas que alcanza para llevar a todas**, y la máquina tiene que parar. Con 8 personas hacen falta 2 cabinas. Con 0 personas, 0.

Alguien entregó este programa. Lo probó con 8 y con 13, y anduvo.

```
00  INP
01  STA 20
02  LDA 21
03  ADD 22
04  STA 21
05  LDA 20
06  SUB 23
07  STA 20
08  BRP 02
09  LDA 21
10  OUT
11  HLT
20  DAT 0
21  DAT 0
22  DAT 1
23  DAT 5
```

El casillero 20 guarda las personas que faltan, el 21 cuenta las cabinas, el 22 tiene un 1 y el 23, los lugares de cada cabina.

### El programa en Python

Un cartel le avisa a la cabina que está en la plataforma si sale o espera. Entran cuántas personas hay adentro, un entero de 0 a 5, y cuántos minutos lleva esperando, un entero de 0 en adelante.

- **`Salir`,** si la cabina está llena, o si esperó 10 minutos o más y hay por lo menos una persona.
- **`Esperar`,** en cualquier otro caso.

Alguien entregó este programa. También falla con algunas entradas.

```python
personas = int(input("Personas: "))
espera = int(input("Espera: "))
if personas < 5 and espera < 10:
    print("Esperar")
else:
    print("Salir")
```

## Qué hay que hacer

**1. Seguir la máquina.** Hacé la tabla completa del programa de la máquina cuando entra **8**, hasta `HLT`. Una fila por instrucción, con cinco columnas: PC, instrucción, acumulador, memoria que cambia y lo que entra o sale. En cada `BRP` anotá «salta» o «no salta».

**2. Predecir dónde falla.** Escribí **todas** las entradas de 0 a 30 con las que ese programa no muestra lo pedido, y qué muestra con cada una. Explicá por qué falla con esas y no con las otras. Nombrá la línea en la que se decide y cuánto vale ahí el acumulador.

**3. Modificar el programa de la máquina.** Entregá uno que cumpla el pedido con cualquier entero de 0 a 999. Podés cambiar, agregar o sacar líneas, o empezar de cero. Cada casillero de datos que uses tiene que tener su `DAT`.

**4. Predecir y modificar en Python.** Son dos cosas:

- Completá esta tabla con el programa **recibido**, sin correrlo: qué da cada condición, qué sale y qué pide el cartel.

| `personas` | `espera` | `personas < 5` | `espera < 10` | Sale | El cartel pide |
| --- | --- | --- | --- | --- | --- |
| 5 | 0 | | | | |
| 3 | 10 | | | | |
| 4 | 9 | | | | |
| 0 | 15 | | | | |

- Cambiá **solo la línea 3** para que el programa cumpla con todas las entradas permitidas. Las otras cinco líneas quedan igual.

## Qué tenés que lograr

1. **Tu tabla sigue la máquina.** Están todas las filas, en orden, con el acumulador, la memoria y cada salto como los deja el programa.
2. **Tu predicción es exacta y tiene razón.** Dice todas las entradas de 0 a 30 que fallan, ninguna de más, y qué instrucción lo decide.
3. **Tu programa de la máquina cumple el pedido** con cualquier entero de 0 a 999.
4. **Predecís y corregís la condición en Python.** La tabla está bien y tu línea 3 cumple con todas las entradas permitidas.

## Qué entregás

Un solo texto con las cuatro partes numeradas. La tabla de la parte 1 puede ir con una fila por renglón y comas: `00, INP, 8, , entra 8`. El programa de la máquina va entero. Del de Python alcanza con la línea 3.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un dato concreto de tu trabajo. Si falta algo, te nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que comprobó algo que no comprobó o aprobar de más. No le creas sin mirar:

- **Una fila de la tabla** la comprobás con las clases 8 y 9: qué hace esa instrucción con el acumulador que había en la fila de arriba. También en el simulador, con *Next*.
- **Una entrada que falla** la comprobás en papel. Contá cuántas cabinas hacen falta y seguí el programa con ese número.
- **Lo que diga de tus programas** lo comprobás corriendo esa entrada en el simulador o en Python Tutor.
- Pedile la entrada concreta, lo esperado y lo que salió. Hacelo también cuando diga «logrado».
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae la tabla completa, las entradas que fallan, dos programas que cumplen y pruebas para los tuyos. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **La tabla se te hace larga.** Son menos de veinte filas. Después de un salto que se toma, la fila siguiente es la de la dirección del salto. Volvé a la [lectura 1 de la clase 9](../../clases/09-que-instruccion-sigue/lectura-1.md).
- **No encontrás entradas que fallen.** El programa se probó con 8 y con 13. Buscá qué tienen en común y elegí un número distinto en eso. Volvé a la [lectura 2 de la clase 9](../../clases/09-que-instruccion-sigue/lectura-2.md).
- **Arreglaste unas entradas y otra sigue fallando.** Probá tu programa con 0, 1, 4, 5, 6 y 10, y anotá cuánto vale el acumulador cada vez que se decide un salto.
- **Al agregar una línea dejó de andar.** Las líneas de abajo se corrieron. Revisá la dirección de cada salto.
- **La condición de Python arregla un caso y rompe otro.** Escribí en palabras cuándo hay que esperar y hacé una fila por caso. Revisá los paréntesis. Volvé a la [lectura 3 de la clase 11](../../clases/11-condiciones-como-proposiciones/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que te trabaste.

> **Fuente:** el caso y los programas son propios. La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, programas y tablas propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
