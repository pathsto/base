# La cuenta, las causas y los casos

Las salidas salen de ejecutar el programa con Python 3.14.3.

## 1. Una predicción de punta a punta

Entran 4: sale `foca`, la más vieja, y `feriado` se cambia por `<desconocido>`.

| Lugar | Token | Comparación | Potencia | Peso | Aporte |
| --- | --- | --- | --- | --- | --- |
| 1 | `pulpo` | 3 + 0 = 3 | 8 | 0.5 | (2, 0) |
| 2 | `<desconocido>` | 1 + 1 = 2 | 4 | 0.25 | (0, 0.5) |
| 3 | `hoy` | −1 + 2 = 1 | 2 | 0.125 | (0, 0) |
| 4 | `menú` | 1 + 0 = 1 | 2 | 0.125 | (0, 0) |

Las potencias suman 16 y los aportes, (2, 0.5).

| Salida | Puntaje | Potencia | Probabilidad | Suma acumulada |
| --- | --- | --- | --- | --- |
| `cangrejo` | 4 − 0.5 = 3.5 | 11.314 | 0.883 | 0.883 |
| `pescado` | −2 + 1 = −1 | 0.5 | 0.039 | 0.922 |
| `<fin>` | 0 | 1 | 0.078 | 1 |

- **La más probable:** `cangrejo`.
- **Con 0.90:** `pescado`. 0.883 no es mayor que 0.90 y 0.922 sí. Que tenga solo 0.039 no impide que salga.
- **Con temperatura 1/2:** los cuadrados son 0.780, 0.002 y 0.006. Al repartir, `cangrejo` queda en 0.990 y con 0.90 sale `cangrejo`.
- **Sorpresa:** con `cangrejo`, 0.18 bits. Con `pescado`, 4.68. Con la tabla, un valor cercano también vale.
- **`foca` y `feriado`:** `foca` no llegó, así que no pesa nada. `feriado` llegó sin su significado: pesa 0.25 y empuja un poco hacia `pescado`, igual que cualquier palabra desconocida en ese lugar.

No demuestra que el modelo siempre acierte. Muestra qué hizo con este aviso.

## 2. El programa

```python
        tokens.pop(0)
```

```python
        comparaciones.append(key[tokens[i]] + lugares[i])
```

```text
pulpo foca menú -> pescado
  entran ['pulpo', 'foca', 'menú']
  pesos [0.25, 0.5, 0.25] suma [1.0, 2.0]
  puntajes [0.0, 3.0, 0.0] probabilidades [0.1, 0.8, 0.1]
foca pulpo feriado hoy menú -> cangrejo
  entran ['pulpo', '<desconocido>', 'hoy', 'menú']
  pesos [0.5, 0.25, 0.125, 0.125] suma [2.0, 0.5]
  puntajes [3.5, -1.0, 0.0] probabilidades [0.883, 0.039, 0.078]
```

`tokens.pop(0)` saca el más viejo. Sin nada entre los paréntesis, `pop()` saca el último, que es `menú`.

## 3. Tres errores, seis causas

### Error 1

```text
--- error 1
foca hoy turno tarde menú -> cangrejo
  entran ['hoy', 'turno', 'tarde', 'menú']
  pesos [0.091, 0.182, 0.364, 0.364] suma [0.727, 0.0]
  puntajes [1.455, -0.727, 0.0] probabilidades [0.631, 0.139, 0.23]
foca tarde menú -> pescado
  entran ['foca', 'tarde', 'menú']
  pesos [0.471, 0.059, 0.471] suma [0.118, 1.882]
  puntajes [-1.647, 3.647, 0.0] probabilidades [0.023, 0.905, 0.072]
foca hoy turno tarde menú -> pescado
  entran ['foca', 'hoy', 'turno', 'tarde', 'menú']
  pesos [0.291, 0.036, 0.073, 0.018, 0.582] suma [0.036, 1.164]
  puntajes [-1.091, 2.291, 0.0] probabilidades [0.074, 0.769, 0.157]
foca tarde menú -> pescado
  entran ['foca', 'tarde', 'menú']
  pesos [0.471, 0.059, 0.471] suma [0.118, 1.882]
  puntajes [-1.647, 3.647, 0.0] probabilidades [0.023, 0.905, 0.072]
```

| Prueba | Con la causa ventana (4) | Con la causa sorteo (5) | ¿Separa? |
| --- | --- | --- | --- |
| (a) mismo aviso, la más probable | `cangrejo` | `pescado` | sí |
| (b) `foca tarde menú` | `pescado` | `pescado` | no |

La (b) tienta porque arregla la respuesta. Pero con tres tokens no se recorta nada, y además ya no se sortea: con las dos causas sale bien.

Con la causa ventana no queda ningún animal, y `tarde` inclina hacia `cangrejo`. Con la causa sorteo, `cangrejo` tiene 0.074: sale unas 7 veces de cada 100. Cambiar la temperatura no devuelve a `foca`, y agrandar la ventana no evita un sorteo poco probable. Por eso importa cuál es.

Si la (a) da `cangrejo`, el sorteo queda más débil, pero la ventana no queda probada. Con el value de `foca` equivocado, (4, 0), y los 5 tokens adentro, también sale `cangrejo` (0.786). Para separar esas dos sí sirve la (b): con la ventana sale `pescado` y con el value mal, `cangrejo` (0.928). Una prueba sirve o no según qué causas compara.

### Error 2

```text
--- error 2, palabra desconocida
nutria hoy menú -> pescado
  entran ['<desconocido>', 'hoy', 'menú']
  pesos [0.182, 0.091, 0.727] suma [0.0, 0.364]
  puntajes [-0.364, 0.727, 0.0] probabilidades [0.226, 0.482, 0.291]
plim hoy menú -> pescado
  entran ['<desconocido>', 'hoy', 'menú']
  pesos [0.182, 0.091, 0.727] suma [0.0, 0.364]
  puntajes [-0.364, 0.727, 0.0] probabilidades [0.226, 0.482, 0.291]
--- error 2, dato viejo
nutria hoy menú -> pescado
  entran ['nutria', 'hoy', 'menú']
  pesos [0.471, 0.059, 0.471] suma [0.0, 1.882]
  puntajes [-1.882, 3.765, 0.0] probabilidades [0.018, 0.914, 0.067]
plim hoy menú -> pescado
  entran ['<desconocido>', 'hoy', 'menú']
  pesos [0.182, 0.091, 0.727] suma [0.0, 0.364]
  puntajes [-0.364, 0.727, 0.0] probabilidades [0.226, 0.482, 0.291]
```

Con **palabra desconocida**, `nutria` y `plim` dan los mismos números, porque las dos entran como `<desconocido>`. Con **dato viejo** no: `pescado` pasa de 0.914 a 0.482.

Eso muestra que `nutria` está en el vocabulario. No muestra que el dato sea viejo: pudo cargarse mal. Para saberlo hay que mirar las pizarras del entrenamiento.

Si solo vieras la comida, **esta prueba** no alcanza: sale `pescado` las cuatro veces. Podés mirar las probabilidades o cambiar de texto. Con `pulpo nutria menú`, si es desconocida sale `cangrejo` (0.816), porque decide el pulpo; con el dato viejo sale `pescado` (0.8). Repetir `nutria hoy menú` tampoco separa. También vale mirar si `nutria` está en la tabla, si la tenés.

### Error 3

```text
--- error 3
pulpo foca menú -> cangrejo
  entran ['pulpo', 'foca', 'menú']
  pesos [0.444, 0.444, 0.111] suma [1.778, 1.778]
  puntajes [1.778, 1.778, 0.0] probabilidades [0.436, 0.436, 0.127]
foca pulpo menú -> cangrejo
  entran ['foca', 'pulpo', 'menú']
  pesos [0.444, 0.444, 0.111] suma [1.778, 1.778]
  puntajes [1.778, 1.778, 0.0] probabilidades [0.436, 0.436, 0.127]
pulpo foca menú -> cangrejo
  entran ['pulpo', 'foca', 'menú']
  pesos [0.5, 0.25, 0.25] suma [2.0, 1.0]
  puntajes [3.0, 0.0, 0.0] probabilidades [0.8, 0.1, 0.1]
foca pulpo menú -> pescado
  entran ['foca', 'pulpo', 'menú']
  pesos [0.5, 0.25, 0.25] suma [1.0, 2.0]
  puntajes [0.0, 3.0, 0.0] probabilidades [0.1, 0.8, 0.1]
```

**Sin lugar**, los dos animales tienen el mismo peso y las comidas empatan. Sale `cangrejo` porque está primero en la tabla. Al dar vuelta el aviso no cambia ningún número. **Al revés**, el modelo sí usa el orden, pero le da más peso al primer animal: al dar vuelta el aviso pasa a `pescado`.

Otra causa que vale: el value de `foca` está mal y apunta a `cangrejo`, (4, 0). Con esa, dar vuelta el aviso tampoco cambia la comida, así que esa prueba no la separa de «sin lugar» si solo mirás qué sale. `foca hoy menú` sí: sin lugar da `pescado`, y con el value mal, `cangrejo`. Otra más: las comidas están cruzadas, `pulpo` con (0, 4) y `foca` con (4, 0). Da los mismos números que `al_reves` en los dos avisos. Las separa un aviso con un solo animal: con `pulpo menú`, al revés da `cangrejo` y cruzadas, `pescado`.

Un sorteo desafortunado no explica este error, porque se eligió la más probable.

## 4. Cinco casos sueltos

**A. Tinta.** Quiero saber cuánto se equivoca: sorpresa promedio. Lápiz: (3 + 2 + 3 + 3) / 4 = 2.75. Tinta: (2 + 1 + 5 + 2) / 4 = 2.5. No alcanza con el peor lugar: en el 3, Tinta pierde 2 bits, pero en los otros tres gana 1 en cada uno. El error más probable es descartar a Tinta por ese 1/32. Son solo cuatro lugares, así que no alcanza para preferir uno en general.

**B.** La tabla de lugares pasa de 12 × 5 = 60 a 120 números: el doble. La de vectores sigue en 800 × 5 = 4000. Las comparaciones pasan de 12 × 13 / 2 = 78 a 24 × 25 / 2 = 300, casi cuatro veces. El error más común es duplicar todo.

**C.** Acierta 40 de 50, el 80 %. El 95 % que declara no entra en la cuenta. Si un error resta 5, da lo mismo con 83 %: no conviene, 40 − 5 × 10 = −10. Si resta 2, da lo mismo con 67 %: conviene, 40 − 2 × 10 = 20. Con 5, el 80 % está cerca del punto justo: con otras 50 respuestas podría cambiar.

**D.** No alcanza. Quitaron un permiso, pero no el que usa este pedido: todavía puede borrar. El comentario llega al modelo como texto y nada asegura que no lo siga. Cambiaría lo que puede hacer: que solo proponga el borrado y una persona lo apruebe viendo la foto. También vale quitarle el borrado. Guardar una copia ayuda a recuperarla, pero no impide que la borre.

**E.** Sale `zumba` ocho veces y corta el límite: 5 le gana a 3 en cada paso. Sorteando, «zumba zumba» y `<fin>` es 5/8 × 3/8 = 15/64, unas 23 de cada 100. El error más común es sumar las dos partes.

## 5. Qué repasar

Es tuya. Sirve si nombra un ejercicio concreto y una forma de saber que salió, como «rehacer el sorteo de la clase 4 sin mirar y que coincidan las seis salidas».

Todo el material es propio.
