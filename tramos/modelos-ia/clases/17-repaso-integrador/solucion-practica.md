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

Si solo vieras la comida, no alcanza: sale `pescado` las cuatro veces. Hay que mirar las probabilidades. Repetir `nutria hoy menú` tampoco separa. También vale mirar si `nutria` está en la tabla, si la tenés.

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

**Sin lugar**, los dos animales tienen el mismo peso y las comidas empatan. Sale `cangrejo` porque está primero en la tabla. Al dar vuelta el aviso no cambia ningún número. **Al revés**, el modelo sí usa el orden, pero prefiere el primer animal: al dar vuelta el aviso pasa a `pescado`.

Otra causa que vale: el value de `foca` está mal y apunta a `cangrejo`, (4, 0). Con esa, dar vuelta el aviso tampoco cambia la comida, así que esa prueba no la separa de «sin lugar» si solo mirás qué sale. `foca hoy menú` sí: sin lugar da `pescado`, y con el value mal, `cangrejo`. Un sorteo desafortunado no explica este error, porque se eligió la más probable.

## 4. Cinco casos sueltos

**A. Norte.** Quiero saber cuánto se equivoca: sorpresa promedio. Norte: 2 bits en cada lugar, promedio 2. Sur: (1 + 1 + 1 + 6) / 4 = 2.25. Decide el lugar 4: sin él, Sur va adelante, 1 contra 2. Son solo cuatro lugares, así que no alcanza para preferir uno en general.

**B.** La tabla de lugares pasa de 20 × 6 = 120 a 240 números: el doble. La de vectores sigue en 500 × 6 = 3000. Las comparaciones pasan de 20 × 21 / 2 = 210 a 40 × 41 / 2 = 820, casi cuatro veces. El error más común es duplicar todo.

**C.** Acierta 28 de 40, el 70 %. El 90 % que declara no entra en la cuenta. Si un error resta 3, da lo mismo con 75 %: no conviene, 28 − 3 × 12 = −8. Si resta 2, da lo mismo con 67 %: conviene, 28 − 2 × 12 = 4. Con 40 respuestas, los dos resultados están cerca del punto justo: con otras 40 podría cambiar.

**D.** No alcanza. Esa frase y el correo llegan al modelo como texto, y nada asegura cuál va a pesar más. Cambiaría lo que puede hacer: que no envíe solo, o que una persona apruebe cada envío viendo el destinatario y el contenido. También vale quitarle el acceso a la lista. La frase puede quedar como ayuda, no como control.

**E.** Sale `zumba` ocho veces y corta el límite: 5 le gana a 3 en cada paso. Sorteando, «zumba zumba» y `<fin>` es 5/8 × 3/8 = 15/64, unas 23 de cada 100. El error más común es sumar las dos partes.

## 5. Qué repasar

Es tuya. Sirve si nombra un ejercicio concreto y una forma de saber que salió, como «rehacer el sorteo de la clase 4 sin mirar y que coincidan las seis salidas».

Todo el material es propio.
