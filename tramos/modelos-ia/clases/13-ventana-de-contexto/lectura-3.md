# Cuántos pares se comparan

Para cada token, la **atención** (*attention*) calcula cuánto pesa cada uno de los tokens que puede mirar. En los modelos que escriben de izquierda a derecha, un token se compara con los anteriores y consigo mismo. Los que vienen después quedan tapados: a eso se le dice máscara (*causal mask*).

Con cuatro tokens:

| Token | Se compara con | Pares |
| --- | --- | --- |
| 1.º | 1 | 1 |
| 2.º | 1, 2 | 2 |
| 3.º | 1, 2, 3 | 3 |
| 4.º | 1, 2, 3, 4 | 4 |
| Total | | **10** |

Es la suma 1 + 2 + ⋯ + n. Con n tokens da:

```text
pares = n × (n + 1) / 2
```

Con 4: 4 × 5 / 2 = 10.

## Qué pasa al duplicar

| Tokens | Pares | Pares con el doble de tokens | Veces |
| --- | --- | --- | --- |
| 4 | 10 | 36 | 3,6 |
| 8 | 36 | 136 | 3,78 |
| 1000 | 500.500 | 2.001.000 | 3,998 |

Duplicar el texto no duplica los pares: los lleva a **casi cuatro veces**. Nunca llega a cuatro justo. Con 8 tokens están los 10 pares de la primera mitad, los 10 de la segunda y 4 × 4 = 16 que cruzan una con otra: 10 + 10 + 16 = 36.

## Hasta dónde llega la cuenta

- Es la cuenta de **una** atención. Un modelo grande hace muchas, en varias capas: etapas de cuentas, una después de otra. Con el mismo modelo, todas se multiplican por la misma cantidad fija y las veces no cambian.
- Cuenta pares, no segundos ni plata. El modelo hace también otras cuentas, y hay diseños que comparan menos pares.
- Cuenta los pares que la máscara deja. Un programa puede calcular la tabla entera, n × n, y después tapar lo que sobra. Ahí, con el doble de tokens hay exactamente cuatro veces las cuentas de antes.
- Depende de los tokens **que se mandan**. Una ventana grande con un pedido corto da pocos pares.

> **Fuente:** que la atención compara cada par y que la máscara tapa lo que viene después se explica con palabras propias a partir de Jurafsky y Martin, [Speech and Language Processing, capítulo 7, sección 7.3](https://web.stanford.edu/~jurafsky/slp3/7.pdf), en inglés. Solo enlace. Las tablas son propias.
