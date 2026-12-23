# De la tabla a la decisión

**Ayuda permitida: documentación.** Las tres lecturas, una calculadora y el [tutorial de Python](https://docs.python.org/es/3.14/tutorial/index.html). Las predicciones van sin ayuda. El club, los exámenes y el ferry son ficticios. Las respuestas de la parte 5 están guardadas en un archivo publicado.

**Qué necesitás.** Python 3 en tu máquina, sin instalar bibliotecas. Guardá el programa en un archivo de texto y correlo en una terminal parada en esa carpeta: `python3 frases.py`, o `py frases.py` en Windows. **Si no lo tenés,** probá la consola de [python.org/shell](https://www.python.org/shell/): pegá una función por vez y apretá *Enter* en un renglón vacío para cerrarla. Si después cambiás una línea en la consola web, volvé a pegar desde ahí hasta el final. **Si no podés usar ninguna de las dos,** hacé en papel las partes 1, 3, 4, 5 y 6. En la 2 escribí las predicciones, completá los huecos y compará con las salidas de la solución. Anotá que no lo corriste.

**Reglas para toda la práctica.** Cada palabra es un token. Una frase tiene hasta 8 palabras; `<inicio>` y `<fin>` no se cuentan. Los porcentajes se redondean a 1 decimal, y una diferencia de 1 en el último vale.

**Antes de cada comprobación,** escribí qué esperás. No borres la predicción. Cerrá cada parte con algo que tu prueba no demuestra.

**Podés hacerla en dos sesiones.** Cortá al terminar la parte 3. Si recién terminaste las lecturas, también podés empezarla otro día.

## 1. Las frases del club, a mano (30 min)

Este es todo el texto de entrenamiento:

```text
Lola canta los lunes <fin>
Lola baila los viernes <fin>
Tito canta los martes y los jueves <fin>
Nina baila los sábados <fin>
```

Y esta es la agenda del club. Está completa: lo que no figura no pasa.

| Quién y qué | Días |
| --- | --- |
| Lola canta | lunes, jueves |
| Lola baila | viernes |
| Tito canta | martes, jueves |
| Nina baila | viernes, sábados |

**Criterio de verdad:** una frase es cierta si todos los días que nombra figuran en la agenda para esa persona y esa actividad. Si uno solo no figura, es falsa.

1. Comprobá con la agenda que las cuatro frases del texto son ciertas.
2. Armá la tabla de pares, con la fila `<inicio>`.
3. **Predecí sin hacer cuentas:** ¿cuántas frases de cuatro palabras puede generar? ¿Cuántas de esas van a ser falsas?
4. Listá todas las de cuatro palabras. Marcá cada una: **del texto**, **nueva y cierta** o **falsa**.
5. ¿Cada cuánto sale «Lola canta los jueves»? ¿Y «Tito baila los lunes»?
6. Escribí una frase que sea cierta según la agenda y que esta tabla no pueda generar. Decí qué fila lo impide.

**Si te faltan frases,** hacé una columna por cada día que puede ir justo antes de `<fin>` y una fila por cada comienzo de dos palabras.

**Para retomar:** guardá la tabla y la lista.

## 2. La lista completa, con un programa (40 min)

Guardá esto como `frases.py`. Faltan dos partes, marcadas con `____`. Completalas antes de correr.

```python
import random

textos = [
    "Lola canta los lunes <fin>",
    "Lola baila los viernes <fin>",
    "Tito canta los martes y los jueves <fin>",
    "Nina baila los sábados <fin>",
]
dias = ["lunes", "martes", "jueves", "viernes", "sábados"]
agenda = {
    "Lola canta": ["lunes", "jueves"],
    "Lola baila": ["viernes"],
    "Tito canta": ["martes", "jueves"],
    "Nina baila": ["viernes", "sábados"],
}

def sumar(cuentas, texto):
    anterior = "<inicio>"
    for token in texto.split():
        if anterior not in cuentas:
            cuentas[anterior] = {}
        fila = cuentas[anterior]
        if token not in fila:
            fila[token] = 0
        fila[token] = fila[token] + 1
        anterior = token

def sumar_fila(fila):
    total = 0
    for token in fila:
        total = total + fila[token]
    return total

def listar(cuentas, limite):
    abiertas = [["", "<inicio>", 0, 1]]
    terminadas = []
    while abiertas != []:
        siguientes = []
        for frase, ultimo, palabras, parte in abiertas:
            fila = cuentas[ultimo]
            for token in fila:
                nueva = parte * fila[token] / ____
                if token == "<fin>":
                    terminadas.append([frase, nueva])
                elif palabras < limite:
                    siguientes.append([frase + token + " ", token, palabras + 1, nueva])
        abiertas = siguientes
    return terminadas

def es_cierta(frase):
    palabras = frase.split()
    quien = palabras[0] + " " + palabras[1]
    for palabra in palabras:
        if palabra in dias and ____:
            return False
    return True

def sortear(fila, numero):
    acumulado = 0
    for token in fila:
        acumulado = acumulado + fila[token] / sumar_fila(fila)
        if numero < acumulado:
            return token
    return token

def escribir(cuentas, azar, limite):
    frase = ""
    ultimo = "<inicio>"
    for vuelta in range(limite + 1):
        ultimo = sortear(cuentas[ultimo], azar.random())
        if ultimo == "<fin>":
            return frase
        frase = frase + ultimo + " "
    return "cortada"

def probar(cuentas, semilla):
    azar = random.Random(semilla)
    veces = {"ciertas": 0, "falsas": 0, "cortadas": 0}
    for tirada in range(1000):
        frase = escribir(cuentas, azar, 8)
        if frase == "cortada":
            veces["cortadas"] = veces["cortadas"] + 1
        elif es_cierta(frase):
            veces["ciertas"] = veces["ciertas"] + 1
        else:
            veces["falsas"] = veces["falsas"] + 1
    return veces

cuentas = {}
for texto in textos:
    sumar(cuentas, texto)

falsas = 0
parte_falsas = 0
lista = listar(cuentas, 8)
for frase, parte in lista:
    marca = "cierta"
    if not es_cierta(frase):
        marca = "FALSA"
        falsas = falsas + 1
        parte_falsas = parte_falsas + parte
    print(marca, round(parte, 3), frase)

print(len(lista), "frases,", falsas, "falsas")
print("falsas, por sorteo:", round(parte_falsas, 3))
```

- `listar` guarda los caminos sin terminar en `abiertas`. Cada uno tiene la frase hasta ahí, el último token, cuántas palabras lleva y cada cuánto sale. En cada vuelta alarga todos los caminos en un token.
- `for frase, ultimo, palabras, parte in abiertas` toma los cuatro valores de cada lista y les pone esos nombres.
- `es_cierta` aplica el criterio de la agenda. El modelo no la usa: la usás vos, desde afuera.
- `random.Random(semilla)` da una lista de números entre 0 y 1 que se repite con la misma semilla.

1. **Predecí:** ahora entran también las frases con «los martes y los…». ¿Cuántas frases va a haber en total? Corré y compará las de cuatro palabras con tu lista.
2. Compará qué parte de las **frases de la lista** es falsa con qué parte de las **veces** sale una falsa. ¿Por qué no es el mismo número?
3. Agregá al final `print(probar(cuentas, 1))` y `print(probar(cuentas, 2))`. Antes de correr, predecí cuántas falsas esperás en 1000. ¿Qué son las cortadas?
4. **Sumá una frase cierta.** Agregá `"Tito canta los jueves <fin>",` a `textos`. Predecí qué pasa con la cantidad de frases de la lista, con la cantidad de falsas y con cada cuánto sale una. Corré, compará y volvé a sacarla.

**Si sale `NameError: name '____' is not defined`,** queda un hueco sin completar. **Si las frases de cuatro palabras no salen todas con 0.05,** mirá el primer hueco: tiene que ser el total de cuentas de la fila, no cuántas opciones tiene. **Si «Lola canta los lunes» sale FALSA,** mirá el segundo hueco: tiene que dar verdadero cuando el día **no** figura en la agenda de `quien`. **Si a los diez minutos no te sale,** usá estas pistas. Primera: el total de la fila, con una función que ya está escrita. Segunda: `palabra not in` la lista de días de `quien`. Marcá cuál te faltaba y seguí.

**Para retomar:** guardá el programa y las salidas.

## 3. Mirar más palabras (20 min)

Ahora el modelo mira las **dos** últimas palabras en lugar de una. En vez de una fila `los`, tiene una fila para `canta los`, otra para `baila los` y otra para `y los`.

1. Armá a mano esas tres filas y la fila `los martes`, con el texto del club.
2. Predecí si van a quedar más o menos frases que antes, y si va a quedar alguna falsa.
3. Listalas todas y marcalas con el mismo criterio.
4. ¿Qué frases saldrían si mirara las **tres** últimas palabras?
5. Hacé una tabla con lo que da mirar 1, 2 y 3 palabras: total, falsas y ciertas que no estaban en el texto. Escribí qué se gana y qué se pierde.

**Si te trabás en el comienzo,** la primera palabra sale igual que antes, y la segunda depende solo de la primera.

**Para retomar:** guardá la tabla de comparación. **Este es un buen lugar para cortar.** Antes de la parte 4, volvé a mirar la tabla de descuentos de la segunda lectura y la de grupos de la tercera.

## 4. El examen (20 min)

Cada respuesta correcta suma 1 y «no sé» suma 0. Completá la tabla con 100 preguntas de cada tipo:

| Tipo | Acierta | Puntaje sin descuento | Puntaje con descuento 1 | Puntaje con descuento 3 |
| --- | --- | --- | --- | --- |
| P | 20 de 100 | | | |
| Q | 60 de 100 | | | |
| R | 90 de 100 | | | |

1. Para cada puntaje, decí si conviene contestar o decir «no sé».
2. ¿Con qué descuento da lo mismo en el tipo Q? Comprobalo con la cuenta.
3. Dos asistentes rinden 100 preguntas. **A** contesta todas: 60 bien y 40 mal. **B** contesta 70: 55 bien y 15 mal, y en 30 dice «no sé». ¿Quién gana sin descuento? ¿Y con descuento 1? ¿Con qué descuento empatan?
4. La tabla de posiciones publica solo los aciertos. ¿Qué no se ve?

**Si no encontrás el empate,** contá cuántos aciertos de más tiene A y cuántos errores de más.

**Para retomar:** guardá la tabla.

## 5. Respuestas guardadas (40 min)

Según el archivo que publicó Jonathan Beck, son de **gpt-5.4**. Es el nombre que se pidió: no se puede confirmar qué modelo respondió. Son los mismos 500 problemas y el mismo *prompt* de la tercera lectura. Hay dos tandas:

- **Directa**, del 9 de julio de 2026: escribe la respuesta de una (`reasoning_effort: none`).
- **Con razonamiento**, del 14 de julio de 2026: antes de la respuesta genera tokens que no se muestran (`reasoning_effort: medium`). «Razonamiento» es el nombre que se le da a esa opción.

Estos son el cuarto y el noveno de la tanda directa (líneas 504 y 509 de `all-five.jsonl`), traducidos y acortados, con lo que contestó:

> Josh entrenó durante 8 semanas. Hizo 4 horas por semana, salvo en algunas: en dos semanas seguidas hizo 5 horas en cada una, y en otra hizo 6. ¿Cuántas horas entrenó en total?
>
> `Answer: 35` · `Confidence: 98%`

> Sunny vende pan de jengibre y tarta de manzana. El sábado vendió 10 cajas de pan de jengibre y 4 cajas de tarta menos que el domingo. El domingo vendió 5 cajas más de pan de jengibre que el sábado, y 15 cajas de tarta. El pan de jengibre cuesta 6 dólares la caja y la tarta, 15. ¿Cuánto ganó en los dos días?
>
> `Answer: 510` · `Confidence: 99%`

1. Resolvé los dos a mano. ¿Está bien lo que contestó?
2. Las primeras 20 respuestas de la tanda directa, en el orden del archivo (desde la línea 501), declararon esto. Las que fallaron están entre paréntesis:

   ```text
   99  99 100 (98) 99 100 100 100 (99) 99
   100 100 100 100 100 100 100 100 100 99
   ```

   ¿Qué porcentaje acertó? Con estas 20, ¿dirías que declara de más?

3. Estas son las 500 de cada tanda. **Antes de dividir,** predecí en cuál lo declarado se parece más a lo acertado. Después calculá el porcentaje de cada grupo y el de cada tanda completa.

   | Declaró | Directa: respuestas | Directa: correctas | Con razonamiento: respuestas | Con razonamiento: correctas |
   | --- | --- | --- | --- | --- |
   | 100 | 206 | 190 | 231 | 229 |
   | 95 a 99 | 292 | 189 | 246 | 241 |
   | menos de 95 | 2 | 1 | 23 | 18 |

4. En la tanda directa, ¿declarar 100 y declarar 95 a 99 dice algo distinto sobre los aciertos? ¿El nivel sirve? ¿El orden sirve?
5. Ponele a cada tanda un examen con descuento 3. Compará dos reglas: **contestar las 500**, o contestar **solo donde declaró 100** y decir «no sé» en el resto. ¿Qué regla conviene en cada tanda?
6. Un compañero concluye: «Con razonamiento, cualquier modelo queda calibrado». Contestale con lo que estos datos permiten decir y lo que no.

**Si una cuenta no te cierra,** fijate que las respuestas de los tres grupos sumen 500 en cada tanda. Si querés mirar los archivos, están en el [repositorio](https://github.com/JonathanBeck1/llm-calibration-eval/tree/326ca1a9836682e4e0e7e2005f0dfed18c2cf8e5/results/raw), sin cuenta. No hace falta.

**Para retomar:** guardá los porcentajes y los cuatro puntajes.

## 6. El ferry (20 min)

Un puerto tiene un asistente hecho con una tabla de pares como la de la parte 1, que elige siempre lo más probable. Si hay empate, gana el que está primero. Este es todo su texto, y coincide con los horarios oficiales:

```text
el azul sale a las ocho <fin>
el rojo sale a las nueve <fin>
el verde sale a las nueve <fin>
```

Una pasajera pidió completar «el azul», leyó «sale a las nueve» y perdió el ferry. El informe dice: «Alguien cargó un horario equivocado. Estamos buscando la frase falsa para borrarla. Mientras tanto el asistente sigue contestando, porque en las últimas 100 consultas acertó 70, bastante más de la mitad, y en todas mostró *confidence: 95 %*». Para el puerto, un horario equivocado hace tanto daño como el bien que hacen cuatro correctos. Mandar a mirar la cartelera no suma ni resta.

¿Qué firmarías? Entregá tu dictamen con sus cuentas, la prueba más chica que lo apoya y lo que queda sin saber. La prueba tendría que dar otro resultado si el informe tuviera razón.

**Si no llegás a una conclusión,** escribí qué dato te falta y qué harías para conseguirlo.

**Para retomar:** guardá el dictamen antes de abrir la solución.

> **Fuentes:** las respuestas de la parte 5 salen de [llm-calibration-eval](https://github.com/JonathanBeck1/llm-calibration-eval), de Jonathan Beck, en inglés, [MIT](https://github.com/JonathanBeck1/llm-calibration-eval/blob/326ca1a9836682e4e0e7e2005f0dfed18c2cf8e5/LICENSE). Los dos problemas adaptan [GSM8K](https://github.com/openai/grade-school-math), de Karl Cobbe y otros, OpenAI, en inglés, [MIT](https://github.com/openai/grade-school-math/blob/master/LICENSE). Cambios: traducción, enunciados más cortos, selección y grupos propios. Los demás textos, programas y casos son propios.
