# Qué camino tomó cada uno

Casos ficticios. Los resultados salen de ejecutar cada programa, instrucción por instrucción, en el simulador de Wellingborough School.

## 1. El mayor de dos

Con 35 y 12:

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 35 | | entra 35 |
| 01 | `STA 20` | 35 | 20: 35 | |
| 02 | `INP` | 12 | | entra 12 |
| 03 | `STA 21` | 12 | 21: 12 | |
| 04 | `SUB 20` | −23 | | |
| 05 | `BRP 08`, no salta | −23 | | |
| 06 | `LDA 20` | 35 | | |
| 07 | `BRA 09`, salta | 35 | | |
| 09 | `OUT` | 35 | | sale 35 |
| 10 | `HLT` | 35 | | |

Con 12 y 35:

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 12 | | entra 12 |
| 01 | `STA 20` | 12 | 20: 12 | |
| 02 | `INP` | 35 | | entra 35 |
| 03 | `STA 21` | 35 | 21: 35 | |
| 04 | `SUB 20` | 23 | | |
| 05 | `BRP 08`, salta | 23 | | |
| 08 | `LDA 21` | 35 | | |
| 09 | `OUT` | 35 | | sale 35 |
| 10 | `HLT` | 35 | | |

**Líneas que no se leen:** la 08 con 35 y 12; la 06 y la 07 con 12 y 35. Los caminos se separan en la fila 05 y se ve en el PC que sigue.

**Con 7 y 7** la resta da 0 y `BRP` salta a la 08. Sale 7. La salida no dice qué camino tomó, porque los dos casilleros guardan 7. Lo dice el PC después de la fila 05: muestra 08.

**La frase corregida:** «`SUB 20` resta los dos números y `BRP 08` mira solo el resultado, que está en el acumulador». El salto no lee ningún casillero de datos.

Las pruebas no demuestran que valga para todos los pares: dos o tres no los cubren. Lo que los cubre es la razón: si el segundo es mayor o igual, la resta da 0 o más y se carga el segundo; si no, se carga el primero.

## 2. Tres hojas para un boleto

| Entra | Celeste | Ocre | Lila |
| --- | --- | --- | --- |
| 45 | salta, sale 1 | no salta, sale 0 | salta, sale 1 |
| 30 | salta, sale 1 | salta, sale 1 | salta, sale 1 |
| 10 | no salta, sale 0 | no salta, sale 0 | salta, sale 1 |

**La celeste cumple.** Si lo pagado es 30 o más, la resta da 0 o más y sale 1. Si es menos, da negativo y sale 0.

**La ocre no cumple.** Solo acepta el pago justo. Lo prueba 45: el acumulador es 15, `BRZ` no salta y sale 0. Con 30 y con 10 no se nota.

**La lila no cumple.** Siempre sale 1. Lo prueba 10:

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 10 | | entra 10 |
| 01 | `SUB 20` | −20 | | |
| 02 | `LDA 21` | 1 | | |
| 03 | `BRP 05`, salta | 1 | | |
| 05 | `OUT` | 1 | | sale 1 |
| 06 | `HLT` | 1 | | |

La 01 calcula bien, pero la 02 borra el −20 antes de que alguien pregunte. En este simulador, `BRP` mira el número que hay en el acumulador **cuando se cumple**, no el resultado de la última resta. Con 45 y con 30 no se nota.

No demuestra: qué haría otra versión de LMC con la hoja lila. La descripción dice que una resta negativa prende una señal y que `BRP` depende de esa señal. No aclara si `LDA` la apaga. Preguntar justo después de la resta evita la duda.

## 3. La cuenta que espera un cero

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 12 | | entra 12 |
| 01 | `BRZ 05`, no salta | 12 | | |
| 02 | `ADD 20` | 12 | | |
| 03 | `STA 20` | 12 | 20: 12 | |
| 04 | `BRA 00`, salta | 12 | | |
| 00 | `INP` | 5 | | entra 5 |
| 01 | `BRZ 05`, no salta | 5 | | |
| 02 | `ADD 20` | 17 | | |
| 03 | `STA 20` | 17 | 20: 17 | |
| 04 | `BRA 00`, salta | 17 | | |
| 00 | `INP` | 0 | | entra 0 |
| 01 | `BRZ 05`, salta | 0 | | |
| 05 | `LDA 20` | 17 | | |
| 06 | `OUT` | 17 | | sale 17 |
| 07 | `HLT` | 17 | | |

**`BRZ` se cumple tres veces y se suman dos ventas.** La tercera pregunta es la que abre la salida. El 0 es una señal y no se suma.

**Con 0 primero** sale 0. **Con 12, −4 y 0** sale 8. El −4 no abre la salida: `BRZ` no salta con negativos en este simulador. Se suma como cualquier otra entrada.

**Con 5, 5 y 0** no es la misma situación. La primera vez, el casillero 20 guarda 0 y faltan un 5 y un 0. La segunda, guarda 5 y falta solo el 0. El programa para y sale 10.

**Que pare depende de quien escribe.** El robot tenía todas sus órdenes en la tira. Acá nada del programa acerca a la salida: la abre una entrada. Si nadie escribe 0, sigue pidiendo números y no llega a `HLT`. Cuando está detenido en `INP`, espera; no paró.

No demuestra: que el total sea correcto con ventas que sumen más de 999. Este simulador las muestra, pero el modelo define casilleros de hasta tres cifras.

## 4. ¿Cuál para?

| Hoja | Qué abre la salida | Qué acerca | ¿Se la puede pasar de largo? |
| --- | --- | --- | --- |
| 1 | un 0 exacto | baja de a 7 | sí, si la entrada no es múltiplo de 7 |
| 2 | cualquier negativo | baja de a 7 | no |
| 3 | un 0 exacto | nada: la resta no se cumple nunca | ni siquiera se acerca |

| Entra | Hoja 1 | Hoja 2 | Hoja 3 |
| --- | --- | --- | --- |
| 14 | cumple: 14, 7, 0 | cumple: 14, 7, 0 | no para: 14, 14, 14… |
| 10 | no para: 10, 3, −4, −11… | cumple: 10, 3 | no para: 10, 10, 10… |
| 0 | cumple: 0 | cumple: 0 | cumple: 0 |

**Hoja 1 con 10:** la salida es inalcanzable. No se repite ninguna situación, porque cada número es nuevo. La razón: 10 no es múltiplo de 7, y restar 7 no cambia eso. Como 0 sí es múltiplo de 7, el número nunca vale 0. La primera fila que la condena es la que muestra −4: el pedido decía mostrar solo números de 0 o más. Que no para lo asegura la razón, no esa fila.

**Hoja 3 con 14:** se repite la situación. Alcanza con comparar la primera y la última de estas filas:

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 01 | `OUT` | 14 | | sale 14 |
| 02 | `BRZ 05`, no salta | 14 | | |
| 03 | `BRA 01`, salta | 14 | | |
| 01 | `OUT` | 14 | | sale 14 |

El PC y el acumulador son los mismos, ningún casillero cambió y el programa no espera más entradas. La línea 04 está escrita, pero ningún camino llega a ella.

**Con 0 solo**, las tres hojas muestran 0 y paran. Quien probó así habría firmado las tres.

**Mis firmas:** la hoja 2, para cualquier entero de 0 a 999: baja de a 7, así que en algún momento es negativo, y el primer negativo abre la salida. La hoja 1, solo para los múltiplos de 7, incluido el 0. La hoja 3, solo para el 0.

No demuestra: qué haría la hoja 1 con un número que no es múltiplo de 7 en otra versión de LMC, donde el resultado de una resta negativa puede no estar definido. La hoja 3 no depende de eso, porque nunca resta.

## 5. El puntaje

No firmaría el informe como está. Con 60 el salto se toma:

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 60 | | entra 60 |
| 01 | `SUB 10` | 0 | | |
| 02 | `BRP 05`, salta | 0 | | |
| 05 | `LDA 11` | 1 | | |
| 06 | `OUT` | 1 | | sale 1 |
| 07 | `HLT` | 1 | | |

Con 40 no se toma:

| PC | Instrucción | Acumulador | Memoria que cambia | Entra o sale |
| --- | --- | --- | --- | --- |
| 00 | `INP` | 40 | | entra 40 |
| 01 | `SUB 10` | −20 | | |
| 02 | `BRP 05`, no salta | −20 | | |
| 03 | `LDA 12` | 0 | | |
| 04 | `OUT` | 0 | | sale 0 |
| 05 | `LDA 11` | 1 | | |
| 06 | `OUT` | 1 | | sale 1 |
| 07 | `HLT` | 1 | | |

Salen dos números, 0 y 1, y el pedido era uno solo. Haber mostrado el resultado no detiene a la máquina: después de la 04 sigue la 05.

**Qué tenían en común:** en las tres pruebas el salto se tomó. El 60 es un buen límite, pero está del mismo lado que 80 y 95. Faltaba el 59.

Se puede firmar cualquiera de estas tres, u otra que diga lo mismo:

- «Rechazado. Con 40 salen 0 y 1».
- «Autorizado solo para puntajes de 60 a 100. Con menos de 60 salen dos números». Lo sostiene la razón: con 60 o más la resta da 0 o más y el salto siempre se toma.
- «Autorizado cuando la línea 04 diga `BRA 06` y se vuelva a probar con 59 y con 60». Con ese salto, el 0 llega a `OUT` por la 06 y no se lee la 05: sale un solo número. El programa entregado sigue sin autorización.

No se sostiene autorizarlo para todos porque «el primer número que sale es correcto»: el pedido decía uno solo. Tampoco rechazarlo diciendo que falla en el límite: con 60 anda bien.

No demuestra: qué pasa con entradas fuera de 0 a 100.

La máquina y sus instrucciones son una adaptación de colaboradores de Wikipedia, [Little man computer](https://es.wikipedia.org/w/index.php?title=Little_man_computer&oldid=173327704), y [Little Man Computer](https://en.wikipedia.org/w/index.php?title=Little_Man_Computer&oldid=1390085751), en inglés. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). De ahí sale también qué se define y qué no después de una resta negativa. Cambios: programas, tablas y dictámenes propios.
