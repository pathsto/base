# Potencias, inducción y la suma de cifras

En el bloque anterior, la tabla de potencias se armó multiplicando de a un paso. Este bloque convierte eso en una regla para todos los exponentes, con una inducción que te toca completar, y la usa para explicar por qué un número deja el mismo resto que la suma de sus cifras.

## Una regla para todas las potencias

Si a ≡ b (mod n), entonces aᵐ ≡ bᵐ (mod n) para todo m ≥ 0. Se demuestra por inducción en m, con este enunciado:

$$
P(m): \quad a^m \equiv b^m \pmod{n}
$$

**Caso base.** Con m = 0, a⁰ = 1 y b⁰ = 1, y 1 ≡ 1.

**Paso, para completar.** Suponé que vale P(k), es decir, aᵏ ≡ bᵏ (mod n), para un k ≥ 0 cualquiera. Hay que llegar a P(k + 1). Escribí las dos potencias como productos:

$$
a^{k+1} = a^k \cdot a \qquad\qquad b^{k+1} = b^k \cdot b
$$

Te toca. En tu hoja, explicá por qué de ahí sale aᵏ⁺¹ ≡ bᵏ⁺¹ (mod n). ¿Qué regla del bloque anterior usás? ¿En qué renglón usás la hipótesis P(k), y en cuál que a ≡ b?

## Una demostración en un renglón

En el repaso demostraste por inducción que 10ⁿ − 1 es múltiplo de 9. Con la regla de las potencias sale en un renglón, porque 10 = 9 + 1 deja resto 1:

$$
10 \equiv 1 \pmod{9} \quad\Longrightarrow\quad 10^n \equiv 1^n = 1 \pmod{9}
$$

y eso dice que 9 divide a 10ⁿ − 1. No es una demostración sin inducción: la inducción está hecha una sola vez, en la regla de las potencias, y sirve para cualquier base y cualquier módulo.

## La suma de las cifras

Cada cifra de un número va multiplicada por una potencia de 10. Como cada potencia de 10 deja resto 1 módulo 9, se puede cambiar por 1:

$$
5284 = 5 \cdot 10^3 + 2 \cdot 10^2 + 8 \cdot 10 + 4 \equiv 5 + 2 + 8 + 4 = 19 \equiv 1 \pmod{9}
$$

Para comprobarlo: 5284 = 9 · 587 + 1. Todo número es congruente módulo 9 con la suma de sus cifras, y por eso es múltiplo de 9 si y solo si la suma de sus cifras lo es. Como 10 ≡ 1 también módulo 3, la regla vale igual para el 3.

## La prueba del nueve

Si a · b = c, los restos módulo 9 también cumplen la cuenta: el resto de a por el de b deja el mismo resto que c. Con 5284 · 7 = 36 988, los restos de los factores son 1 y 7, y 1 · 7 = 7; las cifras de 36 988 suman 34, y 34 ≡ 7. Coinciden.

Fijate qué forma tiene la regla: «si la cuenta está bien, los restos coinciden». Lo que se puede concluir con seguridad es su contrarrecíproca, que falla en los mismos casos que la regla: si los restos no coinciden, la cuenta está mal. Que coincidan no demuestra que esté bien.

Guardá tus respuestas antes del chequeo.

> **Fuentes.** Adaptación de colaboradores de Wikipedia, [Aritmética modular](https://es.wikipedia.org/w/index.php?title=Aritm%C3%A9tica_modular&oldid=174699291), sección «Proposiciones básicas», proposición 3 (las potencias, por inducción), y subsección «Teorema (Criterios de divisibilidad)» (la suma de cifras módulo 3 y módulo 9), y de [Prueba del nueve](https://es.wikipedia.org/w/index.php?title=Prueba_del_nueve&oldid=176134120), introducción y sección «Prueba del nueve en la multiplicación» (qué asegura cuando da mal y qué no cuando da bien), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: la inducción arranca en m = 0 y deja el paso para completar; los ejemplos y la comparación con el repaso son propios. La suma de cifras está también en Oscar Levin, [Discrete Mathematics: An Open Introduction, §6.2](https://discrete.openmathbooks.org/dmoi4/sec_addtops-numbth.html), ejemplo 6.2.3, que solo se enlaza.
