# Dónde se guardan los parámetros

Los **parámetros** son los números que se ajustan al entrenar. Para usar el modelo hay que tenerlos guardados en la memoria de una máquina. Cuánto ocupan sale de una multiplicación:

```text
bytes = cantidad de parámetros × bytes por número
```

Un **byte** son 8 bits. Los bytes por número son un dato: dependen de con cuántas cifras se guarda cada uno. Hay formatos de 4, de 2 y de 1 byte. Con menos bytes entra más modelo, pero cada número queda redondeado. Eso puede cambiar las respuestas, y hay que medirlo.

## GB y GiB

Dos unidades parecidas miden cosas distintas:

- **1 GB** (gigabyte) = 10⁹ bytes = 1.000.000.000.
- **1 GiB** (gibibyte) = 2³⁰ bytes = 1.073.741.824.

El GiB es cerca de un 7 % más grande. La misma cantidad de bytes da un número menor en GiB. El mismo «GB» puede querer decir una u otra: al hablar de memoria se suele contar en potencias de 2, y al hablar de discos, en potencias de 10. Antes de comparar, averiguá cuál es y pasá todo a la misma unidad.

## Un caso resuelto

Un modelo ficticio dice «3B». La B es de *billion*, que en inglés son mil millones: tiene 3.000.000.000 de parámetros. No son billones ni bytes. Se guarda con 2 bytes por número:

```text
3.000.000.000 × 2 = 6.000.000.000 bytes
6.000.000.000 / 10⁹ = 6 GB
6.000.000.000 / 2³⁰ = 5,59 GiB
```

En una máquina con 8 GiB libres, esos parámetros entran. Con 4 bytes por número serían 12 GB, o 11,18 GiB, y no entrarían.

## Lo que esa cuenta no incluye

Es la memoria **solo para guardar los parámetros**. Para responder hace falta más: resultados intermedios, que crecen con el texto, y los otros programas de la máquina. Para entrenar, mucho más: con una forma habitual de hacerlo se guardan cuatro números por parámetro, sin contar los resultados intermedios.

Si los parámetros no entran, con esos bytes por número no se pueden tener todos juntos en esa memoria. Si entran, todavía no sabés si el modelo funciona ahí.

Y una conversación más larga no cambia esta cuenta. Los parámetros son los mismos con 10 tokens que con 10.000.

## Decidí antes de seguir

Caso ficticio. Un modelo de 1200 millones de parámetros se guarda con 4 bytes por número. La máquina tiene 4,6 GiB libres. ¿Entran los parámetros? ¿Qué dirías de usarlo ahí? Podés usar calculadora. Guardá tu cuenta para el chequeo.

## Para llevarte

- Si el programa reenvía la charla, cada pedido lleva todo lo anterior. El último pedido y la suma de los pedidos son dos números distintos.
- Al llenarse la ventana, lo que queda afuera depende del programa que arma el pedido. Que un dato entre no garantiza que la respuesta lo use.
- Al duplicar los tokens que se mandan, los pares que la máscara deja comparar pasan a casi cuatro veces.
- Parámetros por bytes por número da la memoria para guardarlos, y nada más. Compará GB con GB y GiB con GiB.

> **Fuentes:** las definiciones de GB y GiB, y la confusión entre las dos, están en NIST, [Prefixes for binary multiples](https://physics.nist.gov/cuu/Units/binary.html), en inglés. Solo enlace. Multiplicar parámetros por bytes, y los cuatro números por parámetro al entrenar, es una adaptación de Aston Zhang y colegas, [Dive into Deep Learning, sección 5.2](https://d2l.ai/chapter_builders-guide/parameters-state-memory.html), en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y otros números.
