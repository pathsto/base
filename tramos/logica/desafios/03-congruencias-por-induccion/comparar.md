La parte 1 trae controles. Desde la parte 2 aparece la solución. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. Controles

| n | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| 2 · 5²ⁿ + 3ⁿ⁺² | 11 | 77 | 1331 | 31 493 | 781 979 |
| dividido 11 | 1 | 7 | 121 | 2863 | 71 089 |
| t(n) | 5 | 11 | 59 | 269 | 1253 |
| resto de t(n) al dividir por 6 | 5 | 5 | 5 | 5 | 5 |

Pasá cada demostración por estas preguntas:

- ¿P(n) habla de un solo n?
- ¿Cuántos casos base comprobaste? La primera necesita uno. La segunda, si el paso usa los dos casos anteriores, dos.
- ¿La hipótesis dice «para un k» y desde qué valor?
- Tapá el renglón donde la usás. ¿La demostración se corta? Tiene que cortarse.
- ¿La conclusión dice desde qué n vale?

## 2. La afirmación 1

**P(n)** es «2 · 5²ⁿ + 3ⁿ⁺² ≡ 0 (mod 11)».

**Caso base.** P(0): 2 · 5⁰ + 3² = 2 + 9 = 11 ≡ 0 (mod 11).

**Paso.** Sea k ≥ 0 cualquiera y supongamos P(k): 2 · 5²ᵏ + 3ᵏ⁺² ≡ 0 (mod 11). Hay que llegar a 2 · 5²ᵏ⁺² + 3ᵏ⁺³ ≡ 0 (mod 11).

$$
\begin{aligned}
2 \cdot 5^{2k+2} + 3^{k+3} &= 25 \cdot (2 \cdot 5^{2k}) + 3 \cdot 3^{k+2} \\
&\equiv 3 \cdot (2 \cdot 5^{2k}) + 3 \cdot 3^{k+2} && \text{porque } 25 \equiv 3 \pmod{11} \\
&= 3 \cdot (2 \cdot 5^{2k} + 3^{k+2}) \\
&\equiv 3 \cdot 0 = 0 \pmod{11} && \text{por la hipótesis}
\end{aligned}
$$

**Conclusión.** Valen P(0) y el paso para todo k ≥ 0. Por inducción, P(n) vale para todo n ≥ 0.

**Con múltiplos.** Si 2 · 5²ᵏ + 3ᵏ⁺² = 11m, entonces 2 · 5²ᵏ = 11m − 3ᵏ⁺², y

$$
2 \cdot 5^{2k+2} + 3^{k+3} = 25\,(11m - 3^{k+2}) + 3 \cdot 3^{k+2} = 275m - 22 \cdot 3^{k+2} = 11\,(25m - 2 \cdot 3^{k+2})
$$

La hipótesis se usa al reemplazar 2 · 5²ᵏ.

**El primer paso, con números.** De P(0) a P(1): 25 · 2 + 3 · 9 = 50 + 27 = 77 = 11 · 7.

**Una demostración correcta que acá no alcanza.** Como 5² = 25 ≡ 3 (mod 11), 2 · 5²ⁿ + 3ⁿ⁺² ≡ 2 · 3ⁿ + 9 · 3ⁿ = 11 · 3ⁿ ≡ 0. Es verdadera y corta, y sirve para comprobar. No usa P(k): la inducción quedó adentro de la regla de las potencias.

## 3. La afirmación 2

**P(n)** es «t(n) ≡ 5 (mod 6)».

**Casos base.** t(0) = 5 ≡ 5, y t(1) = 11 = 6 + 5 ≡ 5 (mod 6).

**Paso.** Sea k ≥ 1 cualquiera y supongamos P(j) para todo j con 0 ≤ j ≤ k. Como k + 1 ≥ 2, vale la regla de la sucesión, y k y k − 1 están entre 0 y k:

$$
\begin{aligned}
t(k+1) &= 4 \cdot t(k) + 3 \cdot t(k-1) \\
&\equiv 4 \cdot 5 + 3 \cdot 5 && \text{por la hipótesis, para } k \text{ y para } k-1 \\
&= 35 = 6 \cdot 5 + 5 \equiv 5 \pmod{6}
\end{aligned}
$$

**Conclusión.** Están comprobados P(0) y P(1), y el paso vale para todo k ≥ 1. Por inducción fuerte, P(n) vale para todo n ≥ 0.

**El primer paso, con números.** El primer k + 1 es 2: t(2) = 4 · 11 + 3 · 5 = 59 = 6 · 9 + 5.

**Un caso menos.** Si solo se comprueba t(0), la afirmación queda demostrada para **n = 0 y nada más**. A 1 no se llega con el paso, porque la regla empieza en n = 2. Para llegar a 2 hace falta P(1), que nadie comprobó, y para los siguientes, también. La afirmación sigue siendo verdadera: lo que falta es la demostración.

**Otra manera.** Llamá Q(n) a «t(n) ≡ 5 y t(n + 1) ≡ 5 (mod 6)». Con Q alcanza la inducción simple: el caso base Q(0) comprueba t(0) y t(1), y de Q(k) sale Q(k + 1) con la misma cuenta.

## 4. Cuándo queda «logrado»

- **Objetivo 1:** P(n) sin «para todo» adentro, el caso 0 en la primera y los casos 0 y 1 en la segunda, con sus números.
- **Objetivo 2:** en las dos, un k cualquiera, una hipótesis que cubre lo que usás, un renglón que no se puede tapar y cuentas correctas hasta P(k + 1).
- **Objetivo 3:** en las dos, desde qué n vale y por qué; 77 y 59, con la cuenta (si comprobaste más casos base, el primero al que llega tu paso, que está en la tabla de la parte 1); y «solo n = 0» en el punto 4, con el motivo.

**Si tu paso está escrito de otra manera,** revisalo renglón por renglón. Probá cada uno con un k chico: si falla, está mal. Si no falla, todavía tenés que decir qué regla lo justifica para cualquier k.

| Error común | Qué falta |
|---|---|
| Calcular varios n y ver que dan bien | Los que quedan son infinitos |
| Suponer que la afirmación vale para todo n | Es lo que hay que demostrar. Se supone para un k |
| Partir de P(k + 1) y llegar a P(k) | Es el condicional al revés |
| Escribir «por hipótesis» en un renglón que no la necesita | La hipótesis tiene que reemplazar algo |
| En la segunda, suponer solo P(k) | El paso usa también P(k − 1) |
| Cambiar un exponente por su resto módulo 11 | El exponente no se puede cambiar así |

## 5. Cómo seguir

- **Los tres objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si usás un asistente y te dice otra cosa,** pedile el renglón y un k chico que muestre el error, y hacé la cuenta. Si los dos lados son congruentes con ese k, el ejemplo no muestra nada: pedile otro o fijate si tu renglón se sigue de los anteriores.

> **Fuente:** las afirmaciones y las demostraciones son propias.
