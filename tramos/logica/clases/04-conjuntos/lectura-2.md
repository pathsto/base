# ¿Cuándo una lista está dentro de otra?

Volvé a la red de prueba ficticia del bloque anterior, con E = {web, vpn, wiki, dev} y S = {vpn, wiki, db, backup}. Sumamos una lista más.

- C: los equipos que tienen un backup, es decir, una copia de seguridad. Acá «un backup» es esa copia, no el equipo llamado backup, que también tiene la suya y por eso está en la lista. C = {web, wiki, db, backup, nas}.

A es **subconjunto** de B (*subset*), y se escribe A ⊆ B, si todo elemento de A es también elemento de B. Es un universal con flecha, como en la clase 03.

$$
A \subseteq B \quad \text{si y solo si} \quad \forall x\,(x \in A \to x \in B)
$$

## Un caso resuelto

La política de la oficina dice «Todo equipo con datos sensibles tiene un backup». En conjuntos es S ⊆ C. Calculá la flecha para cada equipo del universo.

| Equipo | x ∈ S | x ∈ C | x ∈ S → x ∈ C |
|---|---|---|---|
| web | F | V | V |
| vpn | V | F | F |
| wiki | V | V | V |
| dev | F | F | V |
| db | V | V | V |
| backup | V | V | V |
| print | F | F | V |
| nas | F | V | V |

vpn está en S y no está en C: es un contraejemplo, y uno alcanza. La política no se cumple. Su negación es la de la clase 03.

$$
S \not\subseteq C \quad \text{si y solo si} \quad \exists x\,(x \in S \land x \notin C)
$$

Dicho con una operación, S ⊈ C justo cuando S \ C no es vacío. Acá S \ C = {vpn}.

Los equipos fuera de S no ponen a prueba la política: web, dev, print y nas dan V con antecedente falso. Por eso **el conjunto vacío está incluido en cualquier conjunto**. Con A = ∅ no hay ningún elemento que pueda ser contraejemplo.

Ojo con la recíproca. C ⊆ S es otra afirmación, y es falsa por web, que tiene un backup y no guarda datos sensibles. Si valen las dos inclusiones, A ⊆ B y B ⊆ A, los conjuntos tienen los mismos elementos: A = B.

Tampoco confundas ∈ con ⊆. vpn ∈ S dice que el equipo vpn es un elemento. {vpn} ⊆ S dice que todo elemento del conjunto {vpn} está en S. En cambio, {vpn} ∈ S es falso: los elementos de S son equipos, no conjuntos.

Para decidir A ⊆ B, seguí este recorrido.

```mermaid
flowchart TD
  accTitle: Cómo decidir si A está incluido en B
  accDescr: Se revisan los elementos de A de a uno. Si alguno no está en B, es un contraejemplo y A no está incluido en B. Si no queda ninguno por revisar, A está incluido en B.
  A{¿Queda algún elemento de A sin revisar?} -->|no| B[A ⊆ B: revisaste todos]
  A -->|sí| C{¿Ese elemento está en B?}
  C -->|sí| A
  C -->|no| D[A ⊈ B: es un contraejemplo]
```

## Completá el caso

Sumamos M, los equipos con monitoreo: M = {web, vpn, wiki, db}. ¿Vale M ⊆ E ∪ S? Del bloque anterior sabés que E ∪ S = {web, vpn, wiki, dev, db, backup}. web, vpn y wiki ya están revisados: los tres son de E. En tu hoja, revisá el elemento que falta, decí de qué lista viene y decidí. Después decidí si vale E ⊆ M y qué equipo lo decide.

> **Fuente.** Adaptación de Richard Zach, [Sets, Logic, Computation](https://slc.openlogicproject.org/), cap. 1, §1.2 (definición 1.5, ejemplos 1.6 y 1.7, proposición 1.8 y definición 1.9), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Traducción, red ficticia, cuadro por elemento y diagrama propio.
