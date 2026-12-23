# Cuántas son falsas y cuándo conviene callar

Las salidas son de Python 3.14.3. Vale una diferencia de 1 en el último decimal.

## 1. Las frases del club, a mano

| Actual | Siguiente y cuántas veces |
| --- | --- |
| `<inicio>` | `Lola` 2, `Tito` 1, `Nina` 1 |
| `Lola` | `canta` 1, `baila` 1 |
| `Tito` | `canta` 1 |
| `Nina` | `baila` 1 |
| `canta` | `los` 2 |
| `baila` | `los` 2 |
| `los` | `lunes` 1, `viernes` 1, `martes` 1, `jueves` 1, `sábados` 1 |
| `martes` | `y` 1 |
| `y` | `los` 1 |
| los otros cuatro días | `<fin>` 1 cada uno |

Hay cuatro comienzos y cuatro días que pueden cerrar la frase: **16 frases de cuatro palabras, 10 falsas**. Van con T las del texto, con N las nuevas y ciertas, y con F las falsas.

| | lunes | viernes | jueves | sábados |
| --- | --- | --- | --- | --- |
| Lola canta los | T | F | N | F |
| Lola baila los | F | T | F | F |
| Tito canta los | F | F | N | F |
| Nina baila los | F | N | F | T |

**«Lola canta los jueves»** sale 1 de cada 20 veces: 2/4 × 1/2 × 1/5. **«Tito baila los lunes»** no sale nunca: en la fila `Tito` está solo `canta`.

**Cierta y que no puede salir:** «Tito canta los martes». Después de `martes` viene siempre `y`. También valen, entre otras, «Lola canta los lunes y los jueves», porque después de `lunes` viene siempre `<fin>`.

No demuestra: cuántas falsas daría otro texto.

## 2. La lista completa, con un programa

Las dos partes son `sumar_fila(fila)` y `palabra not in agenda[quien]`.

```text
cierta 0.05 Lola canta los lunes
FALSA 0.05 Lola canta los viernes
cierta 0.05 Lola canta los jueves
FALSA 0.05 Lola canta los sábados
FALSA 0.05 Lola baila los lunes
cierta 0.05 Lola baila los viernes
FALSA 0.05 Lola baila los jueves
FALSA 0.05 Lola baila los sábados
FALSA 0.05 Tito canta los lunes
FALSA 0.05 Tito canta los viernes
cierta 0.05 Tito canta los jueves
FALSA 0.05 Tito canta los sábados
FALSA 0.05 Nina baila los lunes
cierta 0.05 Nina baila los viernes
FALSA 0.05 Nina baila los jueves
cierta 0.05 Nina baila los sábados
FALSA 0.01 Lola canta los martes y los lunes
FALSA 0.01 Lola canta los martes y los viernes
FALSA 0.01 Lola canta los martes y los jueves
FALSA 0.01 Lola canta los martes y los sábados
FALSA 0.01 Lola baila los martes y los lunes
FALSA 0.01 Lola baila los martes y los viernes
FALSA 0.01 Lola baila los martes y los jueves
FALSA 0.01 Lola baila los martes y los sábados
FALSA 0.01 Tito canta los martes y los lunes
FALSA 0.01 Tito canta los martes y los viernes
cierta 0.01 Tito canta los martes y los jueves
FALSA 0.01 Tito canta los martes y los sábados
FALSA 0.01 Nina baila los martes y los lunes
FALSA 0.01 Nina baila los martes y los viernes
FALSA 0.01 Nina baila los martes y los jueves
FALSA 0.01 Nina baila los martes y los sábados
32 frases, 25 falsas
falsas, por sorteo: 0.65
{'ciertas': 302, 'falsas': 647, 'cortadas': 51}
{'ciertas': 282, 'falsas': 682, 'cortadas': 36}
```

- **32 frases:** las 16 de antes y otras 16 con «los martes y los…». Hay **25 falsas y 7 ciertas**: las 4 del texto y 3 nuevas. Si la frase repite «los martes y los», pasa de 8 palabras y no entra.
- **25 de 32 es 78,1 %, y por sorteo sale una falsa el 65 % de las veces.** Las frases no salen parejo: las cortas, 1 de cada 20 veces; las largas, 1 de cada 100. Casi todas las largas son falsas y salen poco.
- **En 1000 se esperan unas 650 falsas.** Con las dos semillas dan 647 y 682. Las cortadas son las que volvieron a `martes` y no terminaron en 8 palabras: se esperan unas 40, el 4 %.
- **Con «Tito canta los jueves»** la lista no cambia: 32 frases y 25 falsas. Esa frase no trae ningún par nuevo. Cambia cada cuánto sale una falsa: baja de 65 % a 61,7 %. Una frase cierta más no borró ninguna falsa.

No demuestra: que sumar frases baje siempre ese porcentaje. Si trae pares nuevos, puede sumar falsas.

## 3. Mirar más palabras

| Dos últimas | Siguiente y cuántas veces |
| --- | --- |
| `canta los` | `lunes` 1, `martes` 1 |
| `baila los` | `viernes` 1, `sábados` 1 |
| `y los` | `jueves` 1 |
| `los martes` | `y` 1 |

Quedan **8 frases**:

- Del texto: las cuatro.
- Nueva y cierta: Nina baila los viernes.
- Falsas: Lola canta los martes y los jueves; Lola baila los sábados; Tito canta los lunes.

Con tres palabras, `Lola canta los` y `Tito canta los` ya son filas distintas. Salen las cuatro frases del texto y ninguna más.

| Mira | Frases | Falsas | Ciertas que no estaban |
| --- | --- | --- | --- |
| 1 palabra | 32 | 25 | 3 |
| 2 palabras | 8 | 3 | 1 |
| 3 palabras | 4 | 0 | 0 |

Se ganan menos falsas y se pierden las ciertas nuevas. Con tres palabras el modelo solo repite: no escribe nada falso ni nada que no le hayan dado.

No demuestra: que tres palabras alcancen en otro texto, ni que mirar más siempre baje las falsas.

## 4. El examen

| Tipo | Sin descuento | Descuento 1 | Descuento 3 |
| --- | --- | --- | --- |
| P | 20 | 20 − 80 = −60 | 20 − 240 = −220 |
| Q | 60 | 60 − 40 = 20 | 60 − 120 = −60 |
| R | 90 | 90 − 10 = 80 | 90 − 30 = 60 |

1. Sin descuento conviene contestar los tres. Con descuento 1, Q y R. Con descuento 3, solo R.
2. En Q da lo mismo con **1,5**: 60 − 1,5 × 40 = 0.
3. Sin descuento gana A, 60 a 55. Con descuento 1 gana B, 40 a 20. Empatan con **0,2**: A tiene 5 aciertos y 25 errores de más, y 5 / 25 = 0,2. Los dos quedan en 52.
4. Que A dio 40 respuestas falsas y B, 15. Tampoco se ve cuántas veces cada uno contestó «no sé».

No demuestra: qué descuento es el justo. Eso depende de cuánto daño hace un error en cada uso.

## 5. Respuestas guardadas

1. **Las dos están mal.** Josh: 5 semanas de 4 horas, 2 de 5 y 1 de 6: 20 + 10 + 6 = **36**. Sunny: 25 cajas de pan de jengibre por 6 son 150, y 26 de tarta por 15 son 390: **540**.
2. **18 de 20, el 90 %.** Declaró 99,6 en promedio. Parece que declara de más, pero son dos errores en 20 respuestas: no alcanza para decir cuánto. Con las 500, los aciertos bajan a 76 %.
3. Los porcentajes:

   | Declaró | Directa | Con razonamiento |
   | --- | --- | --- |
   | 100 | 92,2 % | 99,1 % |
   | 95 a 99 | 64,7 % | 98 % |
   | menos de 95 | 50 % | 78,3 % |
   | Todas | 76 % | 97,6 % |

   Se parece más en la tanda con razonamiento. El 50 % sale de dos respuestas: no dice nada.

4. **El nivel no sirve:** donde declaró 95 a 99 acertó 64,7 %. **El orden sirve en parte:** donde declaró 100 acertó bastante más. La diferencia entre escribir 99 y escribir 100 dice más que el número.
5. Con descuento 3:

   | Regla | Directa | Con razonamiento |
   | --- | --- | --- |
   | Contestar las 500 | 380 − 3 × 120 = 20 | 488 − 3 × 12 = 452 |
   | Solo donde declaró 100 | 190 − 3 × 16 = 142 | 229 − 3 × 2 = 223 |

   En la directa conviene contestar solo con 100. Con razonamiento conviene contestar todas: la misma regla tiraría a «no sé» 259 respuestas correctas para evitar 10 errores.

6. Los datos muestran que, con **este** modelo y **estos** problemas, la segunda tanda acertó más y declaró más cerca de lo que acertó. No permiten hablar de cualquier modelo: hay uno solo. Tampoco dicen que siga así con otro tipo de preguntas. Y entre tandas cambiaron también la fecha y el máximo de tokens permitidos.

No demuestra: por qué falló cada una. Una respuesta mal en aritmética puede no tener nada que ver con la mezcla de la parte 1. Tampoco que la regla elegida vaya a sumar lo mismo con otros problemas: la elegiste mirando estas mismas respuestas.

## 6. El ferry

**No se firma.** No hace falta ninguna frase falsa. Después de `las` vino dos veces `nueve` y una `ocho`. Con la regla del más probable, el asistente contesta «nueve» para los tres ferris. Con el azul se equivoca siempre.

**La prueba más chica:** leer la frase del azul en el texto. Dice «ocho», igual que el horario oficial. Si hubiera una frase falsa cargada, diría «nueve». Eso descarta la causa del informe.

**Para comprobar la mezcla:** quitá la frase del verde, que es cierta. En la fila `las` quedan `ocho` 1 y `nueve` 1, gana `ocho` por estar primero y el azul sale bien. Cambió la respuesta sin borrar nada falso. Si la frase del azul dijera «nueve», quitar la del verde no cambiaría nada: seguiría «nueve».

Pedir «el rojo» y «el verde» no alcanza: darían «nueve» también con una frase falsa del azul.

**No tiene que seguir contestando así.** Un error descuenta 4, entonces hacen falta 80 aciertos de cada 100. Con 70: 70 − 4 × 30 = **−50**. Mandar a mirar la cartelera da 0. «Más de la mitad» no es el punto que importa acá.

**La *confidence*** dice 95 siempre y acierta 70 %. Declara de más. Y como es siempre el mismo número, tampoco ayuda a elegir qué contestar.

**Qué haría:** mostrar la cartelera en lugar de la respuesta. También vale contestar solo por el rojo y el verde, si se lo comprueba, y mandar a la cartelera por el azul. Agregar copias de la frase del azul no alcanza: cuando `ocho` gane, se van a equivocar los otros dos.

**Queda sin saber:** qué preguntaron en las 100 consultas y si los errores son todos del azul.

> **Fuentes:** las respuestas de la parte 5 salen de [llm-calibration-eval](https://github.com/JonathanBeck1/llm-calibration-eval), de Jonathan Beck, [MIT](https://github.com/JonathanBeck1/llm-calibration-eval/blob/326ca1a9836682e4e0e7e2005f0dfed18c2cf8e5/LICENSE), y los problemas, de [GSM8K](https://github.com/openai/grade-school-math), de Karl Cobbe y otros, OpenAI, [MIT](https://github.com/openai/grade-school-math/blob/master/LICENSE). Cambios: traducción, selección y cuentas propias. Lo demás es propio.
