# De la sospecha al informe

**Ayuda permitida: documentación.** Las tres lecturas y la [sección 4 del tutorial de Python](https://docs.python.org/es/3.14/tutorial/controlflow.html). Lo esperado y las predicciones van sin ayuda. No hace falta ningún asistente: el código «sugerido» ya está escrito acá. Todos los casos son ficticios. Numerá las líneas de cada programa en tu hoja, desde el 1.

**Dónde se corre.** En [Python Tutor](https://pythontutor.com/visualize.html), gratis, sin cuenta y sin instalar nada. Está en inglés.

1. Dejá Python 3.11 y escribí o pegá el programa. Si lo escribís, la tecla de borrar en un renglón vacío vuelve cuatro espacios. Al final agregá una línea por prueba, con la llamada y lo esperado: `print(total(20), 800)`.
2. Apretá *Visualize Execution* y después *Last*, para ir directo a la salida. Si la salida no entra en su recuadro, agrandalo desde la esquina.
3. Compará los dos números de cada renglón. Para cambiar algo, apretá *Edit this code*.

Tu programa se envía a su servidor, así que no escribas datos personales. Si aparece un aviso que pide donaciones, cerralo y seguí.

**Si no abre**, usá la consola de [python.org/shell](https://www.python.org/shell/). Escribí una función por vez y apretá *Enter* en un renglón vacío para cerrarla. Después escribí las pruebas, de a una. **Si no podés usar ninguna**, seguí cada llamada con lápiz y compará con la solución, que trae las salidas. Anotá que no lo corriste.

**Si Python se detiene con un error**, leé la última línea. Un `SyntaxError` o un `IndentationError` avisan que falta un signo o que los espacios no coinciden: revisá la línea que marca y la de arriba. Un `NameError` suele ser un nombre mal escrito. Si copiaste bien y el error sigue, ese también es un resultado: anotalo.

**Antes de correr** completá dos columnas: lo **esperado**, que sale del pedido, y tu **predicción**, que sale de leer el código. No las borres después. Cerrá cada parte con algo que tus pruebas no demuestran.

**Podés hacer la clase en varias sesiones.** Los mejores lugares para cortar son tres: antes de empezar esta práctica, al terminar la parte 2 y al terminar la parte 5, antes del error plantado.

## 1. El límite y a cada lado (25 min)

Un correo pide: **«Los paquetes se pesan en kilos enteros, de 1 en adelante. Hasta 2 kilos cuestan 300. De 3 a 10 kilos cuestan 500. Más de 10 no se aceptan: devolvé `None`»**. Alguien manda esta función con sus tres pruebas.

```python
def envio(kilos):
    if kilos <= 2:
        return 300
    if kilos < 10:
        return 500
    return None
print(envio(1), 300)
print(envio(5), 500)
print(envio(12), None)
```

Copiá la tabla y completala con seis casos: los valores donde el pedido cambia de regla y los que están pegados.

| Kilos | Frase del pedido que decide | Esperado | Predicción | Devuelve |
| --- | --- | --- | --- | --- |
| ____ | ____ | ____ | ____ | ____ |

- Corré las tres pruebas del mensaje y tus seis casos. ¿Cuál es el contraejemplo?
- La corrección es de una línea. Hacela y volvé a correr todo.
- Con la función corregida, hacé estos cambios de a uno. Antes de correr, decí qué único caso de tu tabla lo descubre. Volvé a la función corregida entre uno y otro.
  - La línea 2 dice `kilos < 2`.
  - La línea 2 dice `kilos <= 3`.
  - La línea 4 dice `kilos <= 11`.
- ¿Cuántos de esos tres cambios descubren las pruebas del mensaje original?

**Para retomar:** guardá la tabla con sus dos columnas de antes de correr.

## 2. ¿Cuál de las cuatro? (35 min)

Un vivero pide: **«Recibís la temperatura de cada día, en orden. Devolvé el número del primer día con menos de 10 grados. El primer día es el 1. Si no hubo ninguno, devolvé 0»**. Llegaron cuatro versiones.

```python
def frio_a(grados):
    dia = 0
    frio = 0
    for g in grados:
        dia = dia + 1
        if g < 10:
            frio = dia
    return frio
def frio_b(grados):
    dia = 0
    for g in grados:
        dia = dia + 1
        if g < 10:
            return dia
    return 0
def frio_c(grados):
    dia = 0
    for g in grados:
        dia = dia + 1
        if g < 10:
            return dia
    return dia
def frio_d(grados):
    dia = 0
    for g in grados:
        dia = dia + 1
        if g <= 10:
            return dia
    return 0
g = [15, 8, 12]
print(frio_a(g), frio_b(g), frio_c(g), frio_d(g))
```

- Escribí lo esperado para `[15, 8, 12]`, `[8, 15, 7]`, `[15, 12]`, `[10, 9]` y `[]`.
- Armá una tabla con una fila por lista y una columna por versión. Llenala con tus predicciones. Después corré, cambiando la penúltima línea, y marcá lo que no coincide con el pedido.
- ¿Qué lista descubre a cada versión equivocada? ¿Qué listas no descubren a ninguna?
- Una lista puede descubrir a dos versiones a la vez. Buscá una. ¿Con cuántas listas, como mínimo, descubrís las tres versiones equivocadas? Explicá por qué no se puede con menos.
- Una versión pasó todo. Escribí qué podés afirmar con tus pruebas. Después buscá una razón que valga para cualquier lista: ¿qué se sabe de los días ya recorridos cada vez que el bucle está por dar otra vuelta?

**Para retomar:** guardá la tabla y tu razón. Si cortás acá, la próxima sesión empieza con el código sugerido de la parte 3.

## 3. Dos sugerencias con explicación (30 min)

**Primera.** Un barrio pide: **«Se vota entre la plaza y el río. Devolvé el lugar con más votos. Si tienen la misma cantidad, también si nadie votó, devolvé `"empate"`»**. Un asistente contestó:

```python
def ganador(votos):
    cuenta = {"plaza": 0, "río": 0}
    for voto in votos:
        cuenta[voto] = cuenta[voto] + 1
    if cuenta["plaza"] >= cuenta["río"]:
        return "plaza"
    return "río"
```

«Cuenta los votos en un diccionario y compara. La probé con `["plaza", "plaza", "río"]`, con `["río"]` y con `["plaza", "río", "río"]`. Funciona en todos los casos».

- Comprobá sus tres pruebas. ¿Son ciertas?
- ¿Cuál es el límite acá? Escribí tres listas: una justo en el límite y una a cada lado. Corré y anotá.
- Buscá el contraejemplo más corto que exista.
- ¿Qué pasa con un voto para `"museo"`? ¿Es un contraejemplo?
- Escribí el informe en tres renglones. No arregles la función.

**Segunda.** Un taller pide: **«Las primeras 8 horas no llevan recargo. Cada hora después de la octava suma 100»**. El asistente mandó la función y también las pruebas:

```python
def recargo(horas):
    if horas <= 8:
        return 0
    return (horas - 8) * 100
print(recargo(7), 0)
print(recargo(8), 100)
print(recargo(10), 200)
```

- Predecí y corré. Una prueba no coincide. ¿Quién tiene razón? Citá la frase del pedido.
- Alguien propone cambiar la línea 2 por `if horas < 8:` y la 4 por `return (horas - 7) * 100`. ¿Qué pruebas pasan ahora? ¿Y qué pasa con el pedido?
- Escribí el juego de pruebas que dejarías, con el límite y cada lado.

**Para retomar:** guardá los dos informes.

## 4. Las pruebas primero (50 min)

Una biblioteca pide: **«Recibís una lista con los días de atraso de cada devolución. Hasta 3 días no hay multa. Después son 50 por cada día que pasa de 3, con un tope de 400 por devolución. Devolvé la multa total. Si no hubo devoluciones, es 0»**.

1. **Pruebas.** Antes de escribir Python, armá dos juegos. Uno para `multa_una(dias)`, que devuelve la multa de una sola devolución. Otro para `multa_total(atrasos)`. Para cada prueba, anotá la entrada, lo esperado y por qué la elegiste. Buscá los **dos** límites del pedido.
2. **Programas equivocados.** Cinco personas entendieron mal o escribieron distinto. Para cada una, buscá con lápiz **una** prueba tuya en la que devuelva algo distinto de lo esperado, y anotá qué devolvería. Si no tenés ninguna, probá agregar una. Con una de las cinco no la vas a encontrar: cuando te parezca que es esa, dejá de buscar y seguí.
   - Persona 1: si hay más de 3 días, cobra 50 por **todos** los días, con el tope de 400.
   - Persona 2: se olvida del tope.
   - Persona 3: aplica el tope de 400 una sola vez, a la suma.
   - Persona 4: cuenta solo la primera devolución de la lista.
   - Persona 5: con menos de 3 días devuelve 0. Con 3 o más hace la cuenta `(dias - 3) * 50`, con el tope por devolución.
3. **La que no pudiste separar.** ¿Cuál es? Explicá con una cuenta por qué ninguna prueba correcta la separa. Si no encontraste la razón, anotá qué casos probaste.
4. **Tu programa.** Escribí las dos funciones y corré tus pruebas. Si una no coincide, primero releé el pedido. Si el pedido confirma lo esperado, anotá el contraejemplo y seguí esa llamada con lápiz, línea por línea, antes de tocar nada. Si en diez minutos no aparece, dejalo escrito y mirá la solución.
5. **Lo que queda.** Escribí dos cosas que no probaste y una pregunta para quien hizo el pedido.

**Para retomar:** guardá las pruebas con la fecha u hora en que las escribiste. Usá una hoja limpia para el último encargo.

## 5. La medalla (20 min)

Un gimnasio pide: **«Recibís los minutos que entrenó una persona cada día, en orden. Devolvé `True` si entrenó tres días seguidos o más. Si no, `False`»**.

```python
def medalla(minutos):
    seguidos = 0
    for m in minutos:
        if m > 0:
            seguidos = seguidos + 1
        else:
            seguidos = 0
    return seguidos >= 3
```

El informe dice: «Corrí seis pruebas y escribí lo esperado antes. Típico: `[20, 0, 30, 40]`, `False`. Vacío: `[]`, `False`. Límite y cada lado: `[0, 20, 30]`, `False`; `[20, 30, 40]`, `True`; `[20, 30, 40, 50]`, `True`. Repetidos: `[20, 20, 20]`, `True`. Las seis coinciden. Usé todos los tipos de caso. Queda aprobada para cualquier lista».

Autorizá, rechazá o poné una condición. Entregá lo que firmarías, con tu evidencia y su límite.

**Para retomar:** guardá el dictamen antes de abrir las soluciones. Si cortás acá, la próxima sesión empieza con el error plantado. Dejá escrito qué esperás que la solución confirme o contradiga.

Los programas, pedidos, datos y encargos son propios. De Python Tutor, de Philip Guo, solo se describe el uso.
