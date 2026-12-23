# Qué alcanza y qué no

Las salidas son de Python 3.14.3; con 3.9.6 salió lo mismo.

## 1. Diez respuestas a mano

- **Aciertos:** A, 4 (casos 1, 3, 4 y 6). B, 2 (casos 3 y 6). Siempre 4: ninguno.
- **Los dos:** 2 (3 y 6). **Solo A:** 2 (1 y 4). **Solo B:** 0. **Ninguno:** 6.
- **Por grupo:** hasta 3 pasos son cinco casos (0, 1, 3, 4 y 6): A acierta 4 y B, 2. Con 4 pasos o más son otros cinco (2, 5, 7, 8 y 9): ninguno acierta.

Elegir A o no elegir valen las dos, si anotaste cuánto confiás. La diferencia sale de dos casos.

## 2. Sesenta con un programa

Los dos espacios son la respuesta correcta, `caso[0]`, y la respuesta fija, `"4"`, entre comillas:

```python
    if caso[columna] == caso[0]:
        if caso[0] == "4":
```

```text
los primeros 10 | casos: 10 | A: 4 | B: 2 | siempre 4: 0
todos | casos: 60 | A: 20 | B: 18 | siempre 4: 0
cortos | casos: 36 | A: 18 | B: 14 | siempre 4: 0
largos | casos: 24 | A: 2 | B: 4 | siempre 4: 0
```

A acierta 20 de 60 (33 %) y B, 18 de 60 (30 %). Hasta 3 pasos: 18 de 36 (50 %) contra 14 de 36 (39 %). Con 4 o más: 2 de 24 (8 %) contra 4 de 24 (17 %). **No gana el mismo:** A va adelante en los cortos y B, en los largos, aunque ahí son 2 casos contra 4.

**«Siempre 8» no va.** Se eligió mirando las respuestas de la prueba. La respuesta fija sale del entrenamiento. En estos 60 la de «siempre 4» da 0 y está bien informarlo así: en los 1319 acierta 35.

Si escribiste `4` sin comillas, el programa corre y también da 0, pero por otra razón: un texto nunca es igual a un número. Por eso conviene la prueba con 8: con `"8"` da 3 en los 60, y con `8` sin comillas sigue en 0.

## 3. Lo que ya estaba en el entrenamiento

Tres de las que se ven a ojo: `siempre en el club tito riega tomates`, `hoy en el club leo lee diarios` y `Hoy en la plaza ana toma mate.` Casi igual: `siempre en el club ana riega plantas`, que en el entrenamiento empieza con `hoy`. Otras también valen: compará con la salida.

Se beneficia más **Tres**. Si vio la frase entera, sus tres palabras de contexto lo llevan justo a ese final. **Pares** junta todo lo que vino después de `riega` y contesta lo más repetido.

```python
    return frase.lower().replace(".", "").split()
    if parecido(frase) < 6:
```

```text
iguales letra por letra: 5
todas | casos: 20 | pares: 10 | tres: 11 | siempre mate: 2
7 siempre en el club tito riega tomates | pares: plantas | tres: tomates
5 siempre en la escuela ana riega plantas | pares: plantas | tres: nada
6 siempre en el club ana riega plantas | pares: plantas | tres: plantas
7 Siempre en la escuela tito toma café. | pares: mate | tres: café
5 hoy en la plaza tito cocina fideos | pares: fideos | tres: nada
7 hoy en el club leo lee diarios | pares: cuentos | tres: diarios
6 hoy en la plaza tito lee cuentos | pares: cuentos | tres: cuentos
5 hoy en la escuela marta toma mate | pares: mate | tres: nada
7 Siempre en la escuela marta lee poemas. | pares: cuentos | tres: poemas
5 hoy en la plaza marta riega tomates | pares: plantas | tres: nada
7 hoy en la plaza marta cocina arroz | pares: fideos | tres: arroz
5 siempre en la plaza tito toca guitarra | pares: guitarra | tres: nada
7 siempre en la plaza ana toca piano | pares: guitarra | tres: piano
6 hoy en la escuela leo cocina fideos | pares: fideos | tres: fideos
5 hoy en la escuela ana toma jugo | pares: mate | tres: nada
7 Hoy en la plaza ana toma mate. | pares: mate | tres: mate
5 hoy en el club ana lee cuentos | pares: cuentos | tres: nada
7 siempre en la escuela ana barre papeles | pares: hojas | tres: papeles
5 siempre en el club leo barre hojas | pares: hojas | tres: nada
5 siempre en el club marta cocina sopa | pares: fideos | tres: nada
sin copias | casos: 12 | pares: 9 | tres: 3 | siempre mate: 1
sin copias ni casi copias | casos: 9 | pares: 6 | tres: 0 | siempre mate: 1
```

1. Letra por letra, 5. Con racha de 7, 8. Las tres que se escaparon empiezan con mayúscula y terminan en punto.
2. Esta es la cuenta:

| | Casos | Pares | Tres | Siempre `mate` |
| --- | --- | --- | --- | --- |
| Todas | 20 | 10 | **11** | 2 |
| Sin copias | 12 | **9** | 3 | 1 |
| Sin copias ni casi copias | 9 | **6** | 0 | 1 |

3. Contestó `nada` en las 9. Todos sus aciertos eran frases que ya había visto, enteras o casi. Con frases nuevas de este tipo no sirve.
4. No. Con las palabras de esa frase la racha más larga es corta. El programa encuentra textos iguales, no frases que dicen lo mismo.

La referencia es siempre `mate` porque es el final más repetido del entrenamiento: 4 de 25.

Decir «Tres gana por uno, 11 a 10» es una cuenta bien hecha sobre una prueba mal armada.

## 4. Sortear los mismos casos

- **Sorteo 1:** A acierta con 3, 3, 6 y 3: 4. B, con los mismos: 4. Empatan.
- **Sorteo 2:** A acierta con 4, 1, 6, 4 y 3: 5. B, con 6 y 3: 2. Gana A.
- **B no puede ganar nunca.** En los diez no hay ningún caso donde acierte solo B. Lo mejor que le puede pasar es empatar, cuando no salen ni el 1 ni el 4.

```python
            puesto = int(azar.random() * len(pares))
            diferencia = diferencia + par[0] - par[1]
```

También vale `diferencia + (par[0] - par[1])`. En el primer espacio va el largo de la lista, no `10`: con `10` solo salen los diez primeros casos. Los números de los 60 darían «A no gana: 0» y la regla mandaría elegir A, al revés de lo que corresponde.

```text
gana A: 0 | empate: 342 | gana B: 658 | A no gana: 1000
gana A: 889 | empate: 111 | gana B: 0 | A no gana: 111
gana A: 664 | empate: 99 | gana B: 237 | A no gana: 336
gana A: 639 | empate: 75 | gana B: 286 | A no gana: 361
```

- **El control** da 0, 342 y 658. A no puede ganar, porque ningún caso lo acertó solo A. Hay empate cuando el caso de B no sale en los 20 sorteos.
- **Van de a pares** porque los dos contestaron el mismo caso. Si sortearas los aciertos de cada uno por separado, compararías a A con unos problemas y a B con otros.
- **Con 60 no alcanza.** A deja de ganar en 336 de 1000, y la regla pedía 25 o menos. La conclusión es «con estos 60 no alcanza para preferir uno», no «son iguales».
- **Diez no son mejor prueba.** A deja de ganar 111 veces y no 336 porque a los diez les falta un tipo de caso: los que acierta solo B. En los 60 hay 7. El sorteo no puede mostrar lo que no está en la bolsa. Igual, 111 tampoco cumple la regla.
- **Con otra semilla** da 361. Cambia el número y no la decisión.

## 5. Los 1319

```text
gana A: 999 | empate: 0 | gana B: 1 | A no gana: 1
gana A: 1000 | empate: 0 | gana B: 0 | A no gana: 0
gana A: 383 | empate: 32 | gana B: 585 | A no gana: 617
```

| Problemas | A | B | A no gana | ¿Cumple la regla? |
| --- | --- | --- | --- | --- |
| Todos | 515 (39 %) | 458 (35 %) | 1 | sí |
| Hasta 3 pasos | 381 (55 %) | 321 (46 %) | 0 | sí |
| 4 pasos o más | 134 (22 %) | 137 (22 %) | 617 | no |

En la última fila el que va adelante es B, por 3. B gana en 585 sorteos, así que deja de ganar en 415: tampoco cumple.

Una decisión que se sostiene: «Para problemas como estos, con hasta 3 pasos, prefiero A: 381 contra 321 en 697, y no dejó de ganar en ninguno de 1000 sorteos. Con 4 pasos o más, 134 contra 137 no alcanza para preferir ninguno. No puedo decir nada de problemas en español, de otras materias ni de los modelos de hoy».

También vale elegir A para el total, si aclarás que la ventaja viene de los cortos y que depende de la mezcla: en una prueba con casi todos los problemas largos podría desaparecer.

Que en 1000 sorteos haya 0 no quiere decir que sea imposible. Y si en la parte 4 dijiste «no alcanza», no te equivocaste: con 60 casos no alcanzaba.

## 6. La ficha de un modelo

Una tabla posible. La fecha es la misma en todas: modelo del 25 de agosto de 2026, ficha leída el 23 de diciembre de 2026.

| Qué afirma | Con qué prueba | Qué no dice |
| --- | --- | --- |
| El razonamiento incorporado mejora de manera significativa la matemática y la programación | No trae: la tabla no compara el mismo modelo con y sin razonamiento | Cuánto mejora y en qué prueba |
| Se probó en doce idiomas, entre ellos el español | Un número global en una prueba en varios idiomas, MMLU-ProX lite: 61,06. No trae resultados por idioma | Cuánto cambia de un idioma a otro. Avisa que puede variar |
| Contexto de 128K, con extensión a 512K | RULER con 64K y con 128K: 80,99 y 71,41 | Un resultado con más de 128K |
| 86,67 en AIME25 | La fila de la tabla y el programa con que se corrió | Cuántas preguntas, cuántas veces se corrió y cuánto acierta una referencia simple |

1. Faltan las respuestas de los dos modelos, caso por caso, o al menos cuántos casos acertó cada uno solo, cuántos los dos y cuántos ninguno. Con 79,33 y 77,17 no se puede sortear.
2. Nada. Se anota «el recorte no lo dice». No se puede concluir ni que haya repetidos ni que no.
3. Respaldada: «La ficha nombra el español entre los idiomas probados y avisa que el rendimiento puede variar respecto del inglés». Sin respaldo: «En español acierta 74 de cada 100 en MMLU-Pro», porque la tabla no dice en qué idioma se midió.

Tus frases pueden ser otras. Alcanza con que cada prueba esté en el recorte.

> **Fuentes:** [GSM8K](https://github.com/openai/grade-school-math), OpenAI, 2021, [licencia MIT](https://github.com/openai/grade-school-math/blob/master/LICENSE), y la ficha de [Granite-4.2-8B](https://huggingface.co/ibm-granite/granite-4.2-8b), IBM, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Las cuentas son propias.
