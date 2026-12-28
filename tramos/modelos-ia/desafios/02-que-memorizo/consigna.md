Entrenás un número con empujoncitos, medís dos modelos en pedidos que no vieron y escribís un pedido trampa: uno que delate al que memorizó.

<!-- con-niveles
**Usa clases para profundizar en todo el desafío:** la 6 y la 8. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases.
-->

- **Ayuda permitida: documentación.** Valen las clases 1 a 8, una calculadora y la [tabla de sorpresas](../../clases/05-cuanto-se-equivoca/tabla-de-sorpresas.md) de la clase 5. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel. La parte 2 se puede hacer también con el programa de más abajo, con Python 3 en tu máquina y sin instalar bibliotecas. Las dos maneras valen igual; a mano lleva un poco más.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## Parte 1. Un número que se entrena

Caso ficticio. La caja de un restaurante anota cómo paga cada mesa. Un modelo tiene un solo número, **p**: la probabilidad de `efectivo` después de `paga`. A `tarjeta` le toca 1 − p.

| Después de `paga` | `efectivo` | `tarjeta` |
| --- | --- | --- |
| Entrenamiento | 7 | 1 |
| No visto | 3 | 2 |

p empieza en 0,5 y el paso es 0,1. Las reglas son las de la clase 6: se mide la sorpresa promedio **en el entrenamiento**, p se muda al vecino que la baja y frena cuando ninguno la baja. Un vecino que valga 0 o 1 no se prueba.

1. Hacé el ajuste hasta que frene.
2. En cada lugar por el que pasó p, incluido el 0,5, anotá las dos sorpresas promedio: la del entrenamiento y la de lo no visto.
3. Decí dónde frenó, desde qué movimiento ajustar de más empeora lo no visto y qué valor de p usarías con mesas nuevas.

## Parte 2. Dos modelos de la cocina

El mismo restaurante tiene notas de pedidos. Estas se usaron para entrenar:

| Nota | Veces |
| --- | --- |
| `barra pide sopa` | 4 |
| `patio pide flan` | 4 |
| `salón pide arroz` | 2 |
| `patio repite flan` | 1 |

Dos modelos cuentan, como en la clase 8. **Uno** mira una palabra de contexto. **Dos** mira dos. Alguien apartó estas cinco notas para medirlos:

```text
salón repite arroz
barra pide sopa
patio pide guiso
salón pide arroz
barra repite sopa
```

Lo que ya está decidido:

- El vocabulario sale **solo del entrenamiento**, más `<fin>` y `<desconocido>`.
- El extra es 0,1 y se suma a la cuenta de cada token del vocabulario.
- Antes de la primera palabra se ponen los `<fin>` que hagan falta. Al final de cada nota va un `<fin>`, que también se predice. Cada nota tiene 4 predicciones.

1. Decidí qué notas de las cinco sirven para medir lo no visto y por qué.
2. Escribí cuántos tokens tiene el vocabulario, cuántas predicciones se miden en lo no visto y cuántas son `<desconocido>`.
3. Calculá los cuatro promedios: cada modelo, en el entrenamiento (11 notas, con sus repeticiones) y en lo no visto.
4. De **una** nota no vista, mostrá las 4 probabilidades con cada modelo, con su cuenta. Vale aunque uses el programa.
5. Decí qué modelo usarías con pedidos nuevos y cuál memorizó más, con los números.

A mano no hace falta calcular 44 predicciones: las notas repetidas dan lo mismo. Calculá cada nota distinta una vez y multiplicá por sus veces.

```python
import math

ENTRENAMIENTO = ["barra pide sopa"] * 4 + ["patio pide flan"] * 4
ENTRENAMIENTO = ENTRENAMIENTO + ["salón pide arroz"] * 2 + ["patio repite flan"]
VOCABULARIO = ["<fin>", "<desconocido>"]
for nota in ENTRENAMIENTO:
    for palabra in nota.split():
        if palabra not in VOCABULARIO:
            VOCABULARIO.append(palabra)

def preparar(nota):
    tokens = ["<fin>", "<fin>"]
    for palabra in nota.split():
        if palabra not in VOCABULARIO:
            palabra = "<desconocido>"
        tokens.append(palabra)
    return tokens + ["<fin>"]

def contar(largo):
    cuentas = {}
    for nota in ENTRENAMIENTO:
        tokens = preparar(nota)
        for i in range(2, len(tokens)):
            contexto = " ".join(tokens[i - largo:i])
            if contexto not in cuentas:
                cuentas[contexto] = {}
            fila = cuentas[contexto]
            fila[tokens[i]] = fila.get(tokens[i], 0) + 1
    return cuentas

def medir(notas, largo, detalle):
    cuentas = contar(largo)
    suma = 0
    medidas = 0
    for nota in notas:
        tokens = preparar(nota)
        for i in range(2, len(tokens)):
            contexto = " ".join(tokens[i - largo:i])
            fila = cuentas.get(contexto, {})
            p = (fila.get(tokens[i], 0) + 0.1) / (sum(fila.values()) + 0.1 * len(VOCABULARIO))
            if detalle:
                print("  ", contexto, "->", tokens[i], round(p, 3), round(-math.log2(p), 2))
            suma = suma - math.log2(p)
            medidas = medidas + 1
    return round(suma / medidas, 2)

for largo in [1, 2]:
    print("contexto", largo, "entrenamiento", medir(ENTRENAMIENTO, largo, False))
```

`["a"] * 4` arma una lista con cuatro `"a"`. Para medir otras notas, agregá al final `print(medir(["patio repite sopa"], 1, True))`: el segundo dato es el contexto y `True` muestra cada predicción.

## Parte 3. El pedido trampa

Escribí una nota de **tres palabras**, todas del vocabulario y que no esté en el entrenamiento, que cumpla las dos cosas:

- para el modelo **uno** es un pedido normal: su sorpresa promedio es de **1,50 o menos**;
- para el modelo **dos** es raro: su sorpresa promedio es por lo menos **0,50 más alta** que la del uno.

Mostrá los dos promedios. Después señalá la predicción donde más se separan los modelos y explicala con las filas de cada uno: qué contexto mira, qué cuentas tiene y por qué eso muestra memoria.

## Qué entregás

Un solo texto con tres partes. Escribí las cuentas y no solo los resultados. Vale una diferencia de hasta 0,08 por haber usado la tabla de sorpresas.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola: trae las cuentas, los pedidos trampa posibles y qué hace falta para que cada objetivo quede en «logrado».

1. **Abrila con tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.**
3. **Buscá en tu trabajo el dato que muestra cada objetivo** y comprobalo.
4. **Si uno queda en «todavía no»,** corregí y volvé a comparar. No se promedia.

Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste un dato de cada uno. Lo decidís vos.

**Para comprobar un dato:**

- **Una probabilidad:** usá las cuentas de su fila. Es (cuenta + 0,1) dividido por (total + 0,1 por la cantidad de tokens del vocabulario).
- **Una sorpresa:** buscala en la tabla de la clase 5.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus tres partes en un solo mensaje. Si escribiste en papel, pasalas a texto.
- **Por cada objetivo contesta** «logrado» o «todavía no», con un dato concreto de tu trabajo. Si falta algo, nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que corrió algo que no corrió o dar por logrado algo que no lo está. No le creas sin mirar:

- Pedile la fila, la probabilidad y la sorpresa en la que se apoya. Hacelo también cuando diga «logrado».
- Comprobá lo que diga con la lista de arriba. Si no coincide, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés en qué probabilidad buscar cada caso.** `efectivo` se busca en p y `tarjeta`, en 1 − p. Volvé a la [lectura 1 de la clase 6](../../clases/06-ajustar-un-numero/lectura-1.md).
- **No sabés qué notas sacar.** Preguntate cuáles ya contó el modelo. Volvé a la [lectura 1 de la clase 8](../../clases/08-memorizar-no-es-aprender/lectura-1.md).
- **Un contexto no tiene fila.** Todas sus cuentas son 0 y su total también. Volvé a la [lectura 2 de la clase 8](../../clases/08-memorizar-no-es-aprender/lectura-2.md).
- **No encontrás el pedido trampa.** Buscá un par de palabras frecuente y cambiá lo que había antes.
- **El programa da un error.** Revisá que las líneas conserven sus espacios. Si no se arregla, seguí a mano: la parte 2 sale igual.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** los casos, los números y el programa son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
