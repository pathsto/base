# Volvé a tu primera predicción

## Las propiedades en el libro

El libro corrige la pregunta de lectura y los problemas de práctica en el momento. Acá va solo lo que agrega esta clase.

En el ejemplo 2.6.13, los pares (5, −5) y (−5, 5) cumplen «suma cero», y forman el camino 5 → −5 → 5. La transitividad pide entonces (5, 5), pero 5 + 5 = 10. Es el caso de la lectura 2 del camino que vuelve al principio: x y z son el mismo número.

«No simétrica» pide un solo par sin vuelta. «Antisimétrica» pide que ningún par con x ≠ y tenga su vuelta. Una relación puede no ser ninguna de las dos: H, la de las alertas, tiene la ida y la vuelta entre web y vpn, y también el par (vpn, db) sin vuelta.

## Requisitos de un plan de talleres

1. Hay 5 · 5 = 25 pares posibles, y J tiene 5.
2. La tabla tiene un ✓ en las filas de terminal (columnas redes y scripts), redes (web y cripto) y scripts (web). El grafo tiene esas cinco flechas.
3. Las cuatro propiedades:
   - No es reflexiva: falta (terminal, terminal). De hecho, no tiene ningún lazo: es irreflexiva.
   - No es simétrica: (terminal, redes) está y (redes, terminal) no.
   - Es antisimétrica: ningún par tiene su vuelta, así que no hay ningún caso que la refute.
   - No es transitiva: terminal → redes → web, y (terminal, web) no está.
4. J⁻¹ = {(redes, terminal), (scripts, terminal), (web, redes), (web, scripts), (cripto, redes)}. Es «tiene como requisito directo a».
5. Los caminos de dos flechas son terminal → redes → web, terminal → scripts → web y terminal → redes → cripto. Entonces J ∘ J = {(terminal, web), (terminal, cripto)}, y los dos pares faltan en J. Con ellos, la relación tiene 7 pares. Sus caminos de dos flechas dan pares que ya están, así que alcanzó con una vuelta. La relación final lista todos los requisitos, directos o a través de otro taller: para web y para cripto hace falta terminal, aunque no figure como requisito directo.
6. Con (web, terminal) aparece el ciclo terminal → redes → web → terminal. La primera vuelta suma seis pares: (terminal, web), (terminal, cripto), (redes, terminal), (scripts, terminal), (web, redes) y (web, scripts). La segunda suma ocho, entre ellos los lazos de terminal, redes, scripts y web. La tercera no suma nada. La relación final tiene 20 pares: los 16 entre terminal, redes, scripts y web, lazos incluidos, y los cuatro pares de esos talleres con cripto. Un lazo como (terminal, terminal) dice que terminal es requisito de sí mismo: para empezarlo habría que haberlo terminado. Nadie puede empezar ninguno de los cuatro talleres del ciclo, ni tampoco cripto.

## Relaciones a pedido

1. Hay muchas respuestas. Estas sirven en {1, 2, 3, 4}:
   - **Reflexiva y simétrica, no transitiva:** los cuatro lazos, (1, 2), (2, 1), (2, 3) y (3, 2). El camino 1 → 2 → 3 no tiene atajo.
   - **Reflexiva y transitiva, no simétrica:** los cuatro lazos y (1, 2). Los caminos 1 → 1 → 2 y 1 → 2 → 2 tienen su atajo, (1, 2). (2, 1) falta.
   - **Simétrica y transitiva, no reflexiva:** la relación vacía, o {(1, 1), (1, 2), (2, 1), (2, 2)}. En la segunda, todos los caminos quedan dentro de {1, 2} y dan pares que están. No es reflexiva porque faltan (3, 3) y (4, 4).
2. El argumento usa una flecha a → b, pero no todo elemento tiene una flecha que sale. Para los que sí la tienen, la simetría da la vuelta y la transitividad da el lazo. Para los demás no hay nada que lo pida. La relación vacía en {1} es simétrica y transitiva, y no es reflexiva.
3. Tomá un elemento cualquiera x. Por la hipótesis nueva, hay un y con x Q y. Por la simetría, y Q x. Por la transitividad, con x Q y e y Q x, vale x Q x. Como x era cualquiera, Q es reflexiva. Cada hipótesis se usa una vez, en ese orden.
4. Las respuestas varían. «Tiene algún día de turno en común con», en un grupo ficticio donde Luz trabaja lunes y martes, Mateo martes y jueves y Nora jueves: es reflexiva y simétrica, y Luz → Mateo → Nora no tiene atajo. «Nació el mismo año que» es una relación de equivalencia.

## Un dictamen sobre las claves de la red

- **(i)** La conclusión y la razón son correctas. (vpn, wiki) está en E y (wiki, vpn) no. También sirven (vpn, dev), (wiki, db) y (dev, db).
- **(ii)** La conclusión es correcta, pero la razón no la sostiene. E no es transitiva porque web → vpn → web pide (web, web). Pasa lo mismo con db → backup → db. También vpn → wiki → db pide (vpn, db), que falta. Pero que no haya lazos no impide ser transitiva: la relación final del paso 5 del plan de talleres no tiene lazos y es transitiva. Los lazos hacen falta porque E tiene pares de ida y vuelta.
- **(iii)** Es falsa. Con los caminos web → vpn → wiki → db → backup y web → vpn → dev, quien controla web llega a vpn, wiki, dev, db y backup. También vuelve a web por web → vpn → web, que no le agrega nada. Una clave directa no es lo único que importa: cuenta todo camino de flechas.
- **(iv)** Es falsa. Sin (wiki, db) queda el camino web → vpn → dev → db.

**Sobre la propuesta.** Borrar (web, vpn) corta todo, porque es la única clave de web, pero web ya no puede hacer sus backups. Si (web, vpn) se queda, ninguna clave sola alcanza: hay dos caminos a db que comparten solo el tramo web → vpn. Borrar (vpn, wiki) deja vpn → dev → db, y borrar (dev, db) deja wiki → db. Hacen falta dos claves, una de cada camino. Por ejemplo, (wiki, db) y (dev, db), que deja a web llegando a wiki y dev, o (vpn, wiki) y (vpn, dev), que además le corta wiki y dev. Un buen dictamen elige una y dice qué otra entrada se pierde.

**Lo que la tabla no demuestra.** La tabla lista las claves que alguien relevó, no todos los accesos. No muestra contraseñas compartidas, otras cuentas, servicios expuestos ni claves que se agreguen después, y tampoco que cada clave funcione. Un buen dictamen dice que las conclusiones valen para las claves de la tabla y que, para afirmar que web no llega a db, hay que revisar esos otros caminos.

Para que (iv) pase a ser verdadera alcanza con borrar (vpn, dev) o (dev, db). Si borrás (vpn, dev), web deja de llegar a dev. Si borrás (dev, db), web sigue llegando a los mismos servidores, pero todos los caminos a db pasan por (wiki, db).

> **Fuente de la resolución.** Resolución propia. El problema 2.2 de Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), y los ejercicios adicionales de Oscar Levin no publican soluciones: no hubo con qué cotejar. Cada relación se comprobó recorriendo todos sus caminos de dos flechas. Las respuestas de la pregunta de lectura y de los problemas de práctica de Levin quedan en el libro y no se copian.
