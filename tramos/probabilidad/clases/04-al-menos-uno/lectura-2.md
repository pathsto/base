# Contar primero que no pase nunca

Sigue la florería **ficticia**. Ahora mira solo si cada entrega falla o no. Los sábados manda tres ramos, y cada entrega falla en 20 de cada 100 mañanas. ¿En cuántas mañanas falla **al menos una**?

Sumar 20 + 20 + 20 cuenta de más si algunas mañanas fallan dos o tres. Para restar bien habría que seguir todas las coincidencias. Hay un camino más corto: contar las mañanas en que **no falla ninguna** y restarlas del total.

## Para multiplicar, primero contá

Suponé que las entregas son **independientes** (*independent*): saber qué pasó con una o con dos no cambia la probabilidad de las demás. Por ahora es una suposición, no un dato.

Pensá en 1000 mañanas en las que todo sale justo como el promedio.

- La primera no falla en 80 de cada 100: quedan 800 mañanas.
- De esas 800, la segunda tampoco falla en 80 de cada 100: quedan 640.
- De esas 640, la tercera tampoco falla en 80 de cada 100: quedan **512**.

Con probabilidades, 0,8 × 0,8 × 0,8 = 0,512. Se puede usar el mismo 0,8 las tres veces **porque** suponemos que son independientes. Si no lo fueran, en cada paso haría falta la probabilidad de que esa entrega no falle **dado** que las anteriores no fallaron. Eso se escribe P(B | A) y se lee «probabilidad de B dado A».

Quedan 1000 − 512 = **488 mañanas con al menos una falla**, el 48,8 %. No es el 60 % que daba la suma.

## El complemento

«No falla ninguna» es el **complemento** (*complement*) de «falla al menos una»: cada mañana cae en una de las dos, y nunca en las dos. Por eso suman 1:

**P(al menos una) = 1 − P(ninguna)**

Para encontrar el complemento, negá la frase entera. Lo contrario de «falla al menos una» no es «al menos una no falla». Es «no falla ninguna».

## Comprobarlo con un árbol

El árbol abre cada mañana en dos: la entrega llega bien o falla. En cada rama va su probabilidad y en cada recuadro, cuántas mañanas quedan de las 1000.

```mermaid
flowchart LR
  accTitle: Árbol de tres entregas en 1000 mañanas
  accDescr: De 1000 mañanas, la primera entrega llega bien en 800 y falla en 200. Al abrir la segunda quedan 640, 160, 160 y 40. Al abrir la tercera, las ocho puntas son 512, 128, 128, 32, 128, 32, 32 y 8. Solo la primera punta, 512, no tiene ninguna falla.
  R[1000] -->|1 bien · 0,8| B[800]
  R -->|1 falla · 0,2| F[200]
  B -->|2 bien · 0,8| BB[640]
  B -->|2 falla · 0,2| BF[160]
  F -->|2 bien · 0,8| FB[160]
  F -->|2 falla · 0,2| FF[40]
  BB -->|3 bien · 0,8| BBB[512: ninguna]
  BB -->|3 falla · 0,2| BBF[128: una]
  BF -->|3 bien · 0,8| BFB[128: una]
  BF -->|3 falla · 0,2| BFF[32: dos]
  FB -->|3 bien · 0,8| FBB[128: una]
  FB -->|3 falla · 0,2| FBF[32: dos]
  FF -->|3 bien · 0,8| FFB[32: dos]
  FF -->|3 falla · 0,2| FFF[8: tres]
```

Juntá las puntas según cuántas fallas tienen:

| Fallas | Mañanas |
|---|---|
| Ninguna | 512 |
| Exactamente una | 128 + 128 + 128 = 384 |
| Exactamente dos | 32 + 32 + 32 = 96 |
| Las tres | 8 |

384 + 96 + 8 = 488. Los dos caminos dan igual.

El error más común es quedarse con los 384. Esas son las mañanas con **exactamente una** falla. «Al menos una» incluye también las de dos y las de tres.

## Completá el caso

Otro sábado hay solo dos entregas independientes, y cada una falla en 30 de cada 100 mañanas. No falla ninguna en 0,7 × 0,7 = 0,49, así que falla al menos una en 51 de cada 100. Sumar daba 60. En tu hoja, escribí qué mañanas explican los 9 de diferencia. Comprobalo con un árbol de cuatro puntas: tienen que sumar 100.

> **Fuente:** calcular primero que algo no pase y restarlo de uno está adaptado de «Estimación de la probabilidad», en [Paradoja del cumpleaños](https://es.wikipedia.org/w/index.php?title=Paradoja_del_cumplea%C3%B1os&oldid=176609898), de colaboradores de Wikipedia, versión del 5 de diciembre de 2026, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: entregas en lugar de cumpleaños, casos contados y árbol propio. La multiplicación con y sin independencia está en Rafael A. Irizarry, [Introducción a la ciencia de datos, §§13.5.1 y 13.5.2](https://rafalab.dfci.harvard.edu/dslibro/probabilidad.html), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es): solo se enlaza.
