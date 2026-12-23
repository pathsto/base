# Corregir y comprobar que no rompiste otra cosa

Caso ficticio. Una sala de ensayo cobra por horas enteras, de 1 en adelante: **«Las primeras 3 horas cuestan 500 en total. Cada hora siguiente suma 100. Nunca se cobra más de 900»**.

```python
def ensayo(horas):
    extra = horas - 3
    monto = 500 + extra * 100
    if monto > 900:
        return 900
    return monto
```

Hay cinco pruebas: 1, 3, 4, 7 y 8 horas. Falla la primera. Se espera 500 y devuelve 300. Una mirada después de la línea 2 muestra `extra -2`. Con una hora no hay horas extra: se esperaba 0. La falla nace ahí.

## Tres correcciones que arreglan la prueba

- **Ana** cambia la línea 6 por `return monto + 200`.
- **Bruno** agrega al principio `if horas == 1:` con `return 500`.
- **Carla** agrega, después de la línea 2, `if extra < 0:` con `extra = 0`.

En negrita, lo que no corresponde:

| Horas | Esperado | Ana | Bruno | Carla |
| --- | --- | --- | --- | --- |
| 1 | 500 | 500 | 500 | 500 |
| 3 | 500 | **700** | 500 | 500 |
| 4 | 600 | **800** | 600 | 600 |
| 7 | 900 | **1100** | 900 | 900 |
| 8 | 900 | 900 | 900 | 900 |
| 2 | 500 | **600** | **400** | 500 |

**Ana arregló el síntoma.** Tocó el lugar donde se ve la falla, con el número que le faltaba a ese caso. Se nota al **repetir todas las pruebas**, también las que ya pasaban.

**Bruno arregló un caso.** Pasa las cinco pruebas. La sexta sale de la hipótesis: si el problema es que `extra` queda por debajo de 0, con 2 horas también tiene que fallar. Una buena explicación anuncia otros casos. Probalos.

**Carla corrigió la causa.** No es la única manera. Agregar al principio `if horas <= 3:` con `return 500` cumple igual con cualquier cantidad de horas. Dos correcciones distintas pueden estar bien. La pregunta no es si se parece a la tuya. Es si la razón vale para cualquier entrada que admite el pedido.

## Una sola cosa por vez

Si cambiás dos líneas juntas y la prueba pasa, no sabés cuál hacía falta. Si algo se rompe, no sabés cuál lo rompió. Cambiá una, corré todo y anotá. Si el cambio no ayudó, **deshacelo** antes de probar otro.

A veces, mientras buscás, ves otro error. Anotalo aparte y seguí con el que tenés.

## Antes de cerrar

1. Corré la prueba que fallaba y todas las demás.
2. Agregá a tus pruebas el caso que falló y los que anunció tu hipótesis.
3. Buscá la misma causa en otras líneas del programa.
4. Sacá los `print` que pusiste para mirar y corré de nuevo.
5. Escribí dónde se veía, dónde nacía, qué cambiaste y qué queda sin probar.

Si después de corregir falla otra prueba, puede ser que tu cambio la haya roto. También puede ser que haya un segundo error que antes no se notaba. No lo adivines: es una hipótesis nueva.

## Decidí antes de probar

Caso ficticio. Un torneo pide: **«Recibís los puntos de cada partida, de 0 a 10. Hay al menos una. Devolvé la suma sin contar la partida más baja. Si hay varias iguales, se saca una sola»**.

```python
def sin_la_peor(puntos):
    total = 0
    peor = 0
    for p in puntos:
        total = total + p
        if p < peor:
            peor = p
    return total - peor
print(sin_la_peor([8, 3, 5]), 13)
```

Sale `16 13`. Dina propone que la línea 8 diga `return total - peor - 3`. Elio propone que la línea 3 diga `peor = 10`.

¿Dónde nace la falla? ¿Qué propuesta aceptás y con qué otra lista la probarías? Guardá tu decisión para el chequeo.

## Para llevarte

- Escribí la hipótesis antes de mirar, con el valor que se vería y el que la descarta.
- Mirá donde se parte en dos lo que falta. Que un valor coincida no aprueba todo lo anterior.
- Corregí donde nace la falla, una cosa por vez. Después repetí todas las pruebas y sacá los `print` que pusiste para mirar.
- Una corrección se acepta por su razón, no porque arregle el caso que falló.

> **Fuente:** no tapar el síntoma, ocuparse de un error por vez, buscar errores parecidos, sacar lo que se agregó para mirar y repetir todas las pruebas adaptan [Reading 13: Debugging](https://web.mit.edu/6.031/www/sp22/classes/13-debugging/), del curso 6.031 del MIT. Que una corrección puede servir solo para el caso donde se vio la falla adapta [Regression testing](https://en.wikipedia.org/w/index.php?title=Regression_testing&oldid=1379868633), de colaboradores de Wikipedia. Los dos en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, la lista de cierre, programas, tabla y casos propios.
