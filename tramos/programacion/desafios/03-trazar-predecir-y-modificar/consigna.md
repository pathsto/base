Recibís dos programas cortos, uno para Little Man Computer y otro en Python. Los dos andan en algunas pruebas y no cumplen su pedido. Los seguís a mano, predecís dónde fallan y los modificás.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** Las partes 1, 2 y 3, las de la máquina, usan las clases 8 y 9, para profundizar: podés saltearlas. Hacé la parte 4, la de Python, que es el objetivo 4. En esta página se la llama «esencial», y a la otra, «completa».
-->

- **Ayuda permitida: documentación.** Valen las clases 8 a 11, sus tablas de instrucciones y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/controlflow.html#if-statements). Las partes 1 y 2 van en papel, sin simulador. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se prueba.** Después de predecir, podés usar el [simulador de LMC](https://wellingborough.github.io/LMC/LMC0.3.html) y [Python Tutor](https://pythontutor.com/visualize.html). Los dos son gratuitos, sin cuenta y sin instalar nada. Si no abren, alcanza con papel.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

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

## Qué entregás

Un solo texto con las cuatro partes numeradas<!-- con-niveles , o solo la 4 si hiciste la esencial-->. La tabla de la parte 1 puede ir con una fila por renglón y comas: `00, INP, 8, , entra 8`. El programa de la máquina va entero. Del de Python alcanza con la línea 3.

## Comprobá tu trabajo

Cuando termines, abrí «Compará tu solución», más abajo en esta página. Trae la tabla completa, las entradas que fallan, dos programas que cumplen y pruebas para los tuyos. No hace falta un asistente. Si querés que uno revise tu trabajo, hacelo antes de abrirla: está al final de esta sección.

1. **Compará una parte por vez.** Cada una dice cuándo su objetivo queda en «logrado».
2. **Buscá en tu trabajo el dato que lo muestra** y comprobalo. Una fila de la tabla la comprobás con las clases 8 y 9: qué hace esa instrucción con el acumulador que había en la fila de arriba. También en el simulador, con *Next*.
3. **Corregí lo que falte** y volvé a comparar.

<!-- con-niveles **Está cumplido cuando los objetivos de tu versión quedan en «logrado» y comprobaste un caso de cada uno.** Son los cuatro en la completa, y el 4 en la esencial.--><!-- sin-niveles -->**Está cumplido cuando los cuatro objetivos quedan en «logrado» y comprobaste un caso de cada uno.**<!-- /sin-niveles --> Lo decidís vos. No se promedia: si uno queda en «todavía no», corregí esa parte.

### Si querés ayuda de un asistente

Es optativo. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles - **Completá la línea «Versión que hice»,** cerca del comienzo del texto, antes de mandarlo.-->
- **Cuando te pida el trabajo,** pegá en un solo mensaje tus cuatro partes<!-- con-niveles , o solo la parte 4 si hiciste la esencial-->.
- **Por cada objetivo contesta** «logrado» o <!-- con-niveles «todavía no» (o «no corresponde», si hiciste la esencial),--><!-- sin-niveles -->«todavía no»,<!-- /sin-niveles --> con un dato concreto de tu trabajo. Si falta algo, te nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que comprobó algo que no comprobó o dar por bueno algo que no lo está. No le creas sin mirar:

- **Una entrada que falla** la comprobás en papel. Contá cuántas cabinas hacen falta y seguí el programa con ese número.
- **Lo que diga de tus programas** lo comprobás corriendo esa entrada en el simulador o en Python Tutor.
- Pedile la entrada concreta, lo esperado y lo que salió. Hacelo también cuando diga «logrado».
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **La tabla se te hace larga.** Son menos de veinte filas. Después de un salto que se toma, la fila siguiente es la de la dirección del salto. Volvé a la [lectura 1 de la clase 9](../../clases/09-que-instruccion-sigue/lectura-1.md).
- **No encontrás entradas que fallen.** El programa se probó con 8 y con 13. Buscá qué tienen en común y elegí un número distinto en eso. Volvé a la [lectura 2 de la clase 9](../../clases/09-que-instruccion-sigue/lectura-2.md).
- **Arreglaste unas entradas y otra sigue fallando.** Probá tu programa con 0, 1, 4, 5, 6 y 10, y anotá cuánto vale el acumulador cada vez que se decide un salto.
- **Al agregar una línea dejó de andar.** Las líneas de abajo se corrieron. Revisá la dirección de cada salto.
- **La condición de Python arregla un caso y rompe otro.** Escribí en palabras cuándo hay que esperar y hacé una fila por caso. Revisá los paréntesis. Volvé a la [lectura 3 de la clase 11](../../clases/11-condiciones-como-proposiciones/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso y los programas son propios. La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, programas y tablas propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
