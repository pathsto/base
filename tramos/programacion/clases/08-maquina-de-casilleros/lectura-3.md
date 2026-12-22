# Tu tabla contra la máquina

El [simulador de LMC](https://wellingborough.github.io/LMC/LMC0.3.html) de Mark Gamble, de Wellingborough School, es gratuito y funciona en el navegador, sin cuenta. Está en inglés. Sirve para comprobar tu tabla, no para escribirla.

- **Cargar.** Abrí la página de nuevo antes de cada programa. En la fila 00 escribí el mnemónico en *Operator* y la dirección en *Operand*. Dejá *Label* vacío. Los `DAT` van en la fila de su casillero, con el valor en *Operand*. Apretá *Assemble*.
- **Avanzar.** Escribí tu fila completa y recién después apretá *Next*. Cumple una instrucción y tarda unos segundos. Con `INP` espera: escribí el número en *Input* y apretá *Enter*.
- **Comparar.** Mirá ACC, el casillero en MEMORY y *Output*. El PC ya muestra la dirección siguiente, porque la máquina le suma 1 al leer. Tiene que coincidir con la **próxima** fila de tu tabla.
- **Volver a empezar.** *Assemble* pone otra vez en su valor inicial el PC, el acumulador y los casilleros con `DAT`. En *Output* siguen las salidas viejas. Poné un `DAT` en cada casillero de datos: sin él, este simulador no lo borra, y sumar uno vacío muestra `NaN`, que quiere decir que no es un número.

Vas a ver 025 donde escribiste `DAT 25`, y 25 si lo guardó `STA`. Es el mismo número.

Si algo no coincide, pará en la **primera** fila distinta. Las siguientes heredan ese error, así que corregirlas una por una no dice qué entendiste mal.

## Las instrucciones también son números

Después de *Assemble*, en los casilleros del programa no hay palabras. `ADD 10` se guarda como 110: el 1 quiere decir sumar y el 10 es la dirección. `SUB 10` es 210, `STA 10` es 310 y `LDA 10` es 510. `INP` es 901, `OUT` es 902 y `HLT` es 000.

Un casillero no dice si guarda un dato o una instrucción. Si el PC llega, la máquina lee ese número como una instrucción. Si llega `ADD`, lo suma.

## Decidí antes de probar

Caso ficticio. Alguien escribió este programa para mostrar el doble de 25. Pide un número y lo guarda en un casillero que parecía libre.

```
00  INP
01  STA 03
02  LDA 10
03  ADD 10
04  OUT
05  HLT
10  DAT 25
```

Si entra 110, sale 50 y nadie nota nada. Hacé la tabla para cuando entra 902. Escribí qué sale y señalá la fila en la que leíste algo distinto de lo que dice el papel. Usá siempre entradas de tres cifras: con menos, este simulador no completa con ceros y la instrucción deja de tener la forma de las de arriba.

Guardá tu decisión. En el chequeo el programa vuelve con otra entrada.

## Para llevarte

- Una fila por instrucción: de dónde se lee, cuál es, cómo queda el acumulador, qué casillero cambia y qué entra o sale.
- El número que acompaña a la instrucción es una dirección. Lo que se suma, se resta o se copia es el contenido.
- Leer no vacía. Escribir borra lo que había. Antes de escribir, preguntate si es la última copia.
- Compará fila por fila y pará en la primera diferencia. Llegar a `HLT` no prueba que la salida sea la pedida.

La máquina, su ciclo y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). La idea de guardar una entrada sobre el propio programa también sale de ahí. Cambios: traducción, resumen, programa y ejemplo propios. Del simulador, con [código GPL-3.0](https://github.com/Wellingborough/LMC), solo se describe el uso.
