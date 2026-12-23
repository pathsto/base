# Decilo antes de calcular (9 min)

En el oral te van a cambiar un dato y a pedir qué pasa. Una **predicción** útil tiene tres partes: para qué lado se mueve, más o menos cuánto y por qué. «Va a cambiar» no puede fallar, así que tampoco enseña nada.

## Un cambio resuelto

Caso **ficticio**. Al final de la temporada, la pista revisa sus patines. Un control rápido marca 90 de cada 100 que tienen una cuchilla floja y, por error, 20 de cada 100 que están bien. En ese momento la mitad tiene la cuchilla floja.

De 1000 patines, marca 450 de los 500 flojos y 100 de los 500 sanos. De las 550 marcas, son ciertas 450: el **82 %**.

Después del arreglo queda floja 1 de cada 20. ¿Qué pasa con ese 82 %?

- **Para qué lado:** baja. Hay menos flojos para encontrar y más sanos para marcar por error.
- **Cuánto:** mucho. Los flojos son diez veces menos y los sanos, casi el doble.
- **Por qué:** el control es el mismo. Cambió a quiénes mira.

Ahora sí, la cuenta. De 1000 patines, marca 45 de los 50 flojos y 190 de los 950 sanos. De las 235 marcas, son ciertas 45: el **19 %**.

La predicción acertó el lado y el motivo. Si hubiera dicho «baja a 60», el lado estaría bien y el tamaño, no: ahí hay algo para revisar. Muchas veces es que se pensó en los flojos y no en los sanos.

## Qué se mueve y qué queda quieto

| Si cambia… | Se mueve | Queda quieto |
|---|---|---|
| Qué tan común es lo que se busca | Qué parte de los avisos es cierta y cuánto cuestan los errores en total | Cuánto reconoce y cuánto se equivoca el detector, si los casos se le parecen |
| Cuántos casos se sortean | El ancho del intervalo: con cuatro veces más, cerca de la mitad | A quién deja afuera el método |
| Cuánto cuesta un error | El umbral que conviene, o la decisión | Cuántos errores da cada umbral |
| Cuántas comparaciones se miran | Cuántos hallazgos falsos se esperan | La diferencia que se ve en cada una |

La última columna sirve de control. Si algo que tenía que quedar quieto se movió en tu cuenta, buscá ahí el error. Pero también es un supuesto: si los patines nuevos son de otra marca, quizá el control ya no reconozca 90 de cada 100.

## Te toca completar

La pista sorteó 100 personas entre todas las que patinaron en el año. El 48 % volvería de noche, con un intervalo del 95 % que va del 37 % al 58 %. Ahora sortea **400** y vuelve a dar 48 %.

Completá en papel, sin calcular: «El intervalo nuevo va más o menos de ___ a ___, porque ___. Si las 400 respuestas fueran de quienes ya estaban en la pista una noche, el intervalo sería ___ de ancho y yo ___, porque ___».

Guardalo para el chequeo.

> **Fuente:** el caso y las tablas son propios. El primer intervalo lo calculó un programa propio con 1000 remuestras.
