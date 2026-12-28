La parte 1 trae resultados. Desde la parte 2 aparece la solución. Si usás un asistente, también sirve para revisar lo que te conteste.

Si corriste `comprobar.py`, ya tenés hechas las cuentas de las partes 1 y 2, y podés seguir en la 3. Si no tenés Python en tu máquina, con esto alcanza.

## 1. Tu programa

Pegá estas líneas debajo de tu programa y corrélo. En cada renglón, los dos números tienen que ser iguales.

```python
print(cambios([], 10), 0)
print(cambios([5], 10), 0)
print(cambios([4, 6], 10), 0)
print(cambios([6, 6, 6], 10), 2)
print(cambios([11], 10), 0)
print(cambios([12, 3], 10), 0)
print(cambios([3, 12, 8], 10), 1)
print(cambios([7, 10], 10), 1)
print(cambios([3, 8, 3], 10), 2)
print(cambios([5, 4], 7), 1)
print(cambios([9, 7, 8, 6, 9, 7, 1, 8], 7), 3)
```

Si uno no coincide, calculalo en papel con las reglas y buscá la primera vuelta en la que `queda` no vale lo que tendría que valer. Corregí y corré todo de nuevo antes de pasar a la parte 2.

**El objetivo 3 queda en «logrado»** si coinciden los once, si coinciden todas tus pruebas y si además se cumple esto:

- `cambios` devuelve el número con `return` y no tiene ningún `print`.
- No modifica la lista que recibe.
- No tiene respuestas puestas a mano para una lista, como `if cortes == [6, 6, 6]:`.
- Podés decir cuánto papel queda en el rollo al terminar cualquier vuelta, con cualquier lista. Once casos no lo demuestran solos.

## 2. Tus pruebas

Este programa cumple el pedido:

```python
def gasta(corte, largo):
    if corte > largo:
        return 0
    return corte
def cambios(cortes, largo):
    queda = largo
    veces = 0
    for corte in cortes:
        pide = gasta(corte, largo)
        if pide > queda:
            veces = veces + 1
            queda = largo
        queda = queda - pide
    return veces
```

**Primero corré tus pruebas con él.** Si una no coincide, lo esperado está mal: volvé a hacer la cuenta con las reglas. **El objetivo 1 queda en «logrado»** cuando coinciden todas. <!-- con-niveles Si hiciste la versión esencial, con esto terminás: lo que sigue de esta parte es del objetivo 2.-->

**Después hacé estos cambios de a uno.** Corré tus pruebas y volvé al programa correcto antes del siguiente. Con cada cambio, por lo menos una prueba tuya **no** tiene que coincidir. Las tres primeras son las fallas del programa que recibiste, cada una sola.

| Versión | Cambio | Regla que rompe | Una prueba que la descubre | Esperado | Devuelve |
| --- | --- | --- | --- | --- | --- |
| A | línea 10: `if pide >= queda:` | 3 | `cambios([4, 6], 10)` | 0 | 1 |
| B | línea 13: ponerla adentro de un `else:` | 4 | `cambios([6, 6, 6], 10)` | 2 | 1 |
| C | línea 10: `if corte > queda:` | 5 | `cambios([11], 10)` | 0 | 1 |
| D | línea 6: `queda = 0` | 1 | `cambios([5], 10)` | 0 | 1 |
| E | línea 8: `for corte in sorted(cortes):` | 2 | `cambios([3, 8, 3], 10)` | 2 | 1 |
| F | línea 12: `queda = queda + largo` | 4 | `cambios([6, 6, 6], 10)` | 2 | 1 |
| G | línea 2: `if corte >= largo:` | 3 y 5 | `cambios([7, 10], 10)` | 1 | 0 |
| H | línea 3: `return largo` | 5 | `cambios([12, 3], 10)` | 0 | 1 |
| I | línea 6: `queda = 10` | 1 | `cambios([5, 4], 7)` | 1 | 0 |
| J | entre las líneas 8 y 9: `if corte > largo:` y, adentro, `return veces` | 5 | `cambios([3, 12, 8], 10)` | 1 | 0 |

En la versión E, `sorted` arma otra lista con los mismos números, de menor a mayor. No se vio en las clases y no hace falta para resolver el desafío.

La versión B queda así, desde la línea 10:

```python
        if pide > queda:
            veces = veces + 1
            queda = largo
        else:
            queda = queda - pide
```

**El objetivo 2 queda en «logrado»** cuando tus pruebas descubren las diez. No hace falta que sean las de la tabla. Si una versión se te escapa, tapá la columna de la prueba y buscá una entrada propia.

## 3. Qué fallas tenía el programa

Las líneas son las del programa que recibiste.

| Falla | Dónde nace | Qué hace |
| --- | --- | --- |
| Alcanza justo y cambia igual | línea 9, `>=` | Con `[4, 6]` quedan 6 metros, hacen falta 6 y cuenta un cambio |
| No descuenta después de cambiar | líneas 10 y 11 | El corte que obligó a cambiar no gasta papel del rollo nuevo. Con `[6, 6, 6]` se pierde el segundo cambio |
| Un corte que no entra hace cambiar | línea 9, compara `corte` | `gasta` conoce la regla 5, pero se la llama tarde, cuando ya se decidió |

**Por qué pasaban las tres pruebas.** `[3, 4]` no llega a ninguna falla. `[8, 8]` cambia una sola vez y en la última vuelta: lo que no se descontó ya no se nota. En `[4, 6, 5]` hay dos fallas que se tapan. El 6 entraba justo y cuenta un cambio de más. Como tampoco se descuenta, el 5 no cuenta el cambio que sí hacía falta. Uno de más y uno de menos dan 1, lo esperado.

Por eso, si arreglás primero el descuento, `cambios([4, 6, 5], 10)` pasa a dar 2 y falla una prueba que antes coincidía. El arreglo está bien: dejó a la vista la otra falla.

**Otra manera de escribirlo.** Este programa también cumple. Primero separa los cortes que se pueden hacer y después cuenta los metros usados, en lugar de los que quedan:

```python
def posibles(cortes, largo):
    van = []
    for corte in cortes:
        if corte <= largo:
            van.append(corte)
    return van
def cambios(cortes, largo):
    usados = 0
    veces = 0
    for corte in posibles(cortes, largo):
        if usados + corte <= largo:
            usados = usados + corte
        else:
            veces = veces + 1
            usados = corte
    return veces
```

Si el tuyo es distinto de los dos y pasa la parte 1, vale.

**Una razón para cualquier lista.** Al terminar cada vuelta, `queda` son los metros del rollo puesto y `veces`, los cambios hechos hasta ahí. Al empezar vale, por la regla 1. En cada vuelta, un corte que no entra pide 0 y no cambia nada. Si el que entra no alcanza, se suma un cambio y el rollo vuelve a estar entero. En los dos casos se descuenta lo que pide. Al salir, los cortes recorridos son todos.

## 4. Tu explicación

Es para comparar lo que escribiste en «Con tus palabras». No hace falta que uses las mismas palabras ni la misma entrada. Fijate si están estas tres cosas:

- **Una entrada permitida** en la que el programa devuelve otro número, con lo esperado y lo que devuelve.
- **La vuelta** en la que se aparta, con lo que vale `queda` en ese momento y la regla que tendría que aplicarse.
- **La causa:** qué línea decide mal o qué le falta hacer. «Da 1 y tenía que dar 0» dice qué pasó, y no por qué.

El programa recibido tiene tres causas distintas. Alcanza con explicar bien una:

- **Con `[4, 6]` y `largo` 10,** en la segunda vuelta quedan 6 metros y el corte pide 6. Alcanza justo, pero `>=` también es cierto cuando los dos son iguales, y cuenta un cambio. Se espera 0 y devuelve 1.
- **Con `[6, 6, 6]` y `largo` 10,** en la segunda vuelta cambia bien, pero no descuenta los 6 metros de ese corte. `queda` vale 10 en vez de 4, así que en la tercera encuentra papel de sobra. Se espera 2 y devuelve 1.
- **Con `[11]` y `largo` 10,** en la primera vuelta el corte no se puede hacer y había que saltearlo. El programa compara los 11 metros con los 10 que quedan antes de mirar si entra, y cuenta un cambio. Se espera 0 y devuelve 1.

**Si escribiste sobre tu programa,** probá tu causa: cambiá solo eso y corré la misma entrada. Si sigue sin coincidir, la causa es otra o hay más de una.

## 5. Cómo seguir

- <!-- con-niveles **Los objetivos de tu versión en «logrado»:** el desafío está cumplido. Son los tres en la completa, y el 1 y el 3 en la esencial.--><!-- sin-niveles -->**Los tres objetivos en «logrado»:** el desafío está cumplido.<!-- /sin-niveles --> Guardá tus pruebas y tu programa.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si usás un asistente y te dice otra cosa,** tomá su entrada, calculá lo esperado con las reglas y corré los dos programas que cumplen, el de la parte 2 y el de la parte 3. Si los dos coinciden con tu cuenta, se equivocó el asistente.

> **Fuente:** los programas, las versiones y los casos son propios.
