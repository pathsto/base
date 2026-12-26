# Desafío 2 · Entrenar un modelo y detectar qué memorizó

Cubre las clases 5 a 8 y se resuelve con lo visto hasta la 8.

**Usa clases para profundizar en todo el desafío:** la 5, la 6 y la 8. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases. Es para practicar y no frena nada.

Vas a entrenar un número con empujoncitos, medir dos modelos en pedidos que no vieron y escribir un pedido trampa: uno que delate al que memorizó. Lo validás con un agente o con la página para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las clases 1 a 8, una calculadora y la [tabla de sorpresas](../../clases/05-cuanto-se-equivoca/tabla-de-sorpresas.md) de la clase 5. El asistente entra recién para validar.
- **Dónde se hace.** En papel. La parte 2 se puede hacer también con el programa de más abajo, con Python 3 en tu máquina y sin instalar bibliotecas. Las dos maneras valen igual.
- **Cuánto lleva.** Cerca de una hora y cuarto con el programa y una hora y media a mano. Es una estimación: todavía no la medimos. Podés cortar entre una parte y otra, y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 9 o con otro tramo aunque no lo hayas terminado.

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

## Qué tenés que lograr

1. **El ajuste está bien seguido y bien leído.** Los lugares, las dos columnas, dónde frena y qué valor sirve para mesas nuevas.
2. **La medición es limpia.** Las notas que quedan, el vocabulario, las desconocidas, los cuatro promedios y una conclusión que sale de ellos.
3. **Tu pedido delata la memoria.** Cumple las dos condiciones y la explicación nombra las filas y sus cuentas.

## Qué entregás

Un solo texto con tres partes. Escribí las cuentas y no solo los resultados. Vale una diferencia de hasta 0,08 por haber usado la tabla de sorpresas.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá el tuyo, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con un dato concreto de tu trabajo. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar todo.

**El agente puede equivocarse**, también cuando suena seguro: puede hacer mal una cuenta, decir que corrió algo que no corrió o aprobar de más. No le creas sin mirar:

- Pedile la fila, la probabilidad y la sorpresa en la que se apoya. Hacelo también cuando diga «logrado».
- **Una probabilidad** la comprobás con las cuentas de su fila: (cuenta + 0,1) dividido por (total + 0,1 por la cantidad de tokens del vocabulario).
- **Una sorpresa** la comprobás con la tabla de la clase 5.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las cuentas y los pedidos trampa posibles. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **todos los objetivos quedan en «logrado»** y comprobaste un dato de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **No sabés en qué probabilidad buscar cada caso.** `efectivo` se busca en p y `tarjeta`, en 1 − p. Volvé a la [lectura 1 de la clase 6](../../clases/06-ajustar-un-numero/lectura-1.md).
- **No sabés qué notas sacar.** Preguntate cuáles ya contó el modelo. Volvé a la [lectura 1 de la clase 8](../../clases/08-memorizar-no-es-aprender/lectura-1.md).
- **Un contexto no tiene fila.** Todas sus cuentas son 0 y su total también. Volvé a la [lectura 2 de la clase 8](../../clases/08-memorizar-no-es-aprender/lectura-2.md).
- **No encontrás el pedido trampa.** Buscá un par de palabras frecuente y cambiá lo que había antes.
- **El programa da un error.** Revisá que las líneas conserven sus espacios. Si no se arregla, seguí a mano: la parte 2 sale igual.
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que estás.

> **Fuente:** los casos, los números y el programa son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
