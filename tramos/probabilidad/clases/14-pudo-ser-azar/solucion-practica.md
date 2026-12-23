# Para comparar tus cuentas

## 1. El caso

1. 9 − 4 = **5 personas** a favor de A. En porcentajes, 75 % contra 33 %: unos 42 puntos.
2. Cualquier predicción sirve para comparar. Abajo está lo que se puede esperar.
3. **No.** Los «sí» son 13. Para que la diferencia fuera 0 tendrían que quedar repartidos en partes iguales, y 13 es impar. Por eso las diferencias van de a dos: … −3, −1, 1, 3, 5…

## 2. Las veinte mezclas

Las diferencias de la tanda del programa son:

```
-1   1  -1  -1   1  -1   3   3  -1   3
 3   1  -1  -1   5   5  -3   5   1   3
```

Hay **3 de 20**, el 15 %. Las tres son a favor de A, y es casualidad: también se buscaban las de −5 o menos.

Tu número puede ser otro. Esto calculó un programa, suponiendo mezclas parejas:

| Mezclas que cuentan, de 20 | De cada 100 tandas de 20 |
|---|---|
| 0 | 12 |
| 1 | 27 |
| 2 | 29 |
| 3 | 19 |
| 4 | 9 |
| 5 o más | 4 |

Con 0 a 5 estás en lo común. Seis es raro y puede pasar. Con siete o más, revisá si contaste las de 3 o si mezclaste poco; si está bien, tu tanda vale.

El programa sorteó otras diez tandas de 20. Los conteos fueron 1, 3, 2, 0, 1, 2, 2, 1, 0 y 3.

## 3. Las mil mezclas

En la tanda del programa cuentan 8 + 34 + 41 + 5 + 1 = **89 de 1000**: 8,9 %, cerca de 9 de cada 100.

El **valor exacto** sale de contar todos los repartos: 269.152 de 2.704.156, o sea 9,95 %, cerca de **10 de cada 100**. En al menos 95 de cada 100 tandas de 1000, el conteo cae entre 81 y 118. Si te dio menos de 70 o más de 130, revisá las fórmulas: eso pasa en cerca de 1 de cada 800 tandas.

| | Entre qué valores cae casi siempre |
|---|---|
| 20 mezclas | de 0 a 5: de 0 % a 25 % |
| 1000 mezclas | de 81 a 118: de 8,1 % a 11,8 % |

Compará tus cinco repeticiones con la segunda fila. Ahí están también tus predicciones: con 1000 mezclas, el porcentaje cambia menos de una tanda a otra que con 20. Todas salen de los mismos 24 datos. Lo que baila es la aproximación, no lo que hicieron las personas.

**Si te dio cerca de 50 de 1000**, contaste solo las mezclas a favor de A. El valor exacto de un solo lado es 4,98 %, la mitad. Fijate qué pasa si alguien usa el 5 % como umbral: con un lado «pasa» y con los dos, no, y los datos son los mismos. Por eso el lado se decide antes.

**Si te dio cerca de 12 de 1000**, usaste «mayor que 5» y dejaste afuera las que dan justo 5.

**Si B4 quedó lejos de 0**, las fórmulas de A no están mirando las columnas correctas: los «sí» van de C a O.

La hoja supone que los números al azar son parejos e independientes. El caso supone que el sorteo de carteles fue de verdad y que cada persona decidió por su cuenta.

## 4. El libro

- **Poldrack** revuelve a qué grupo pertenece cada uno de 10 deportistas simulados, 5 y 5, y lo repite 10.000 veces. Cuenta un solo lado: el signo `>` toma los valores de *t* que pasan de 8,01 y deja afuera los que bajan de −8,01. Lo hace porque su pregunta era si un grupo levantaba **más** que el otro. Compara con otra medida, llamada *t*, en lugar de la diferencia.
- **Introduction to Modern Statistics** mezcla 150 tarjetas en dos pilas de 75 y lo repite 1000 veces. También cuenta un solo lado: 6 de las 1000 dieron una diferencia de 20 puntos o más.

En los dos se mantienen las respuestas y se vuelve a sortear quién está en cada grupo, como en tu bolsa. Lo distinto es que acá contaste los dos lados, porque la biblioteca no había dicho cuál iba a ganar.

## 5. Qué significa

Una respuesta posible, con la tanda del programa:

> Con el cartel A se anotaron 9 de 12 personas y con el B, 4 de 12. Con 1000 mezclas, el valor p dio 8,9 %. Si el cartel no cambiara nada, una diferencia de 5 personas o más, a favor de cualquiera, saldría en unos 9 de cada 100 sorteos.

**Frases que no se siguen**, entre otras:

- «Hay un 9 % de probabilidad de que haya sido azar.»
- «Hay un 91 % de probabilidad de que A funcione mejor.»
- «Como pasa de 5 %, los carteles son iguales.»
- «A consigue que se anote el doble de gente», como si 24 personas alcanzaran para fijar ese número.

**Qué hacer.** Se sostienen varias decisiones, si dicen el costo:

- Usar A mientras se sigue probando. Si los dos cuestan lo mismo y A no gana nada, se pierde poco.
- Repetir el sorteo con más personas antes de elegir, si imprimir es caro o si el cartel va a quedar años.

Lo que no se sostiene es decir que quedó probado que A es mejor, o que quedó probado que da igual.

## 6. Los dos informes

**La heladería.** Se puede afirmar que el sábado pidieron el sabor nuevo 21 de 30 y el lunes, 12 de 30, y que un reparto al azar de esas respuestas da una diferencia así en unos 4 de cada 100 casos. **No** se puede afirmar que fue el cartel: no hubo sorteo, y los días también cambian el público, la hora y las ganas de helado. Antes de imprimir 50, conviene sortear el cartel, por ejemplo por persona o por turnos, dentro de los mismos días.

**El club.** Se puede afirmar que con 28 personas no se distinguen las invitaciones. **No** se puede afirmar que funcionen igual: una diferencia real podría no notarse con tan poca gente. Usar cualquiera de las dos por ahora está bien. Si importa saber cuál es mejor, hay que sortear a más personas. Si no importa, se puede dejar de probar, pero la razón es esa y no que «funcionan igual».

**No puede faltar:** en la heladería, que los grupos no salieron de un sorteo; en el club, que un valor p alto no prueba igualdad.

El valor p más chico está en el informe con el peor diseño. Si le creíste más a la heladería porque 4 es menor que 5, ese es el error que buscaba esta parte.

> **Fuente:** los datos de la parte 4 salen de [Statistical Thinking for the 21st Century, §9.3.5.4](https://statsthinking21.github.io/statsthinking21-core-spanish-site/hypothesis-testing.html), de Russell A. Poldrack, CC BY-NC 2.0, solo enlace, y de [Introduction to Modern Statistics, §11.2](https://openintro-ims.netlify.app/foundations-randomization), de Mine Çetinkaya-Rundel y Johanna Hardin, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Las demás cuentas y tandas salen de programas propios.
