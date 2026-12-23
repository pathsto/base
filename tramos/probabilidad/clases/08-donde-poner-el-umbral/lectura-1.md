# Dos errores que se cuentan por separado (8 min)

Muchos avisos nacen de un número. Un programa le pone un puntaje a cada caso y alguien decide desde qué puntaje avisar. Ese límite es el **umbral** (*threshold*), o punto de corte. En esta clase la regla es siempre la misma:

> **Avisar si el puntaje es mayor o igual al umbral.**

En el empate, entonces, se avisa: con umbral 6, un puntaje de 6 da aviso. Otros programas avisan solo si el puntaje es mayor. Las dos reglas sirven, pero dan cuentas distintas, así que hay que decir cuál se usa.

## Los dos errores

Caso **ficticio**. Un sistema de bicicletas públicas le pone a cada bicicleta un puntaje de desgaste del 1 al 10. Si el puntaje llega al umbral, avisa y la bicicleta va al taller. Para probarlo, revisaron a fondo diez bicicletas, avisara o no el sistema. Por eso se sabe cuáles tenían una falla.

```text
puntaje       1   2   3   4   5   6   7   8   9   10
con falla                 X       X   X       X
sin falla     o   o   o       oo          o
```

Cada X o cada o es una bicicleta. Las dos «o» juntas son dos bicicletas con puntaje 5.

- **Falso positivo** (*false positive*): hay aviso y la bicicleta estaba bien. Fue al taller de más.
- **Falso negativo** (*false negative*): no hay aviso y la bicicleta tenía una falla. Siguió en la calle.

«Positivo» quiere decir que hubo aviso, no que sea una buena noticia.

## Un umbral resuelto

Con **umbral 6** se avisa por los puntajes 6, 7, 8 y 9.

1. Los avisos son cuatro. Tres tenían falla (6, 7 y 9) y una no (8): **1 falso positivo**.
2. Sin aviso quedan seis. Cinco estaban bien y una tenía falla (4): **1 falso negativo**.
3. Control: las que tenían falla son 4. Hubo 3 con aviso y 1 sin aviso, y 3 + 1 = 4.

La bicicleta con puntaje justo 6 recibe aviso, y tenía falla. Con la regla «mayor que 6» se habría escapado.

## Mover el umbral

| Umbral | Falsos positivos | Falsos negativos |
|---|---|---|
| 4 | 3 | 0 |
| 6 | 1 | 1 |
| 9 | 0 | 3 |

Al subir el umbral hay menos avisos o los mismos. Por eso los falsos positivos bajan o quedan igual, y los falsos negativos suben o quedan igual. Nunca se mejoran los dos solo con mover el umbral. Para eso hace falta un puntaje que separe mejor los casos.

> **Fuente:** la idea de que mover el punto de corte cambia un error por otro está adaptada de [Sensibilidad y especificidad](https://es.wikipedia.org/wiki/Sensibilidad_y_especificidad), de colaboradores de Wikipedia, versión del 12 de agosto de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, regla para el empate y caso propio.
