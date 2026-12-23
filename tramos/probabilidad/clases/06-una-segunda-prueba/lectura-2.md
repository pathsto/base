# Un segundo aviso: ¿se puede multiplicar?

Seguimos con la cancha ficticia. El arco sonó con 1.160 personas: 180 con bengala y 980 sin bengala. Para esas personas, la probabilidad de llevar bengala ya no es 2 %, es 15,5 %. **Lo que salió a posteriori del primer aviso es lo que sabés antes del segundo.** Por eso la tabla nueva arranca con 1.160 personas y no con 10.000.

## Un perro que huele pólvora

A cada una de las 1.160 la huele un perro. Marca a 90 de cada 100 que llevan bengala y a 10 de cada 100 que no llevan, igual que el arco. Se equivoca por otros motivos: lo confunden otros olores, no las hebillas. Su guía no sabe si el arco sonó.

| De las 1.160 | El perro marca | No marca |
|---|---|---|
| 180 con bengala | 162 | 18 |
| 980 sin bengala | 98 | 882 |

Marcó a 260 personas y 162 llevan bengala: 62,3 %.

Usar el 10 % sobre esas 980 equivale a multiplicar: 10 % de 10 % de las 9.800 personas sin bengala son 98. **Se puede porque suponemos algo**: que, dentro de cada fila, el perro acierta y se equivoca igual con quienes hicieron sonar el arco que con quienes no. Así se dice que los dos avisos son **independientes** dentro de cada fila. Es un supuesto, no un resultado de la cuenta. Escribilo siempre al lado del número.

## El mismo arco, otra vez

Ahora, en lugar del perro, cada persona vuelve a pasar por el arco con la misma ropa. Quien sonó por la hebilla sigue con la hebilla puesta. Mirá el caso extremo, en el que el arco responde siempre igual ante la misma persona.

| De las 1.160 | Vuelve a sonar | No suena |
|---|---|---|
| 180 con bengala | 180 | 0 |
| 980 sin bengala | 980 | 0 |

Sonó dos veces con las mismas 1.160 personas: 180 ÷ 1.160 = 15,5 %. El segundo aviso no agregó nada. Quien multiplica igual anuncia 62,3 % y se equivoca por mucho, aunque los porcentajes del arco sean correctos.

Entre los dos casos hay muchos intermedios. Si parte de la gente se saca el cinturón, el segundo paso por el arco dice algo. Para saber cuánto, hay que contar cuántas personas de cada fila vuelven a sonar.

```mermaid
flowchart TD
  accTitle: Qué hacer con un segundo aviso
  accDescr: Si están contados los casos con los dos avisos, se usan esos números. Si no, se mira si el segundo detector falla por otros motivos. Si es así, se multiplica y se declara el supuesto. Si no, no se multiplica.
  A{¿Están contados los casos con los dos avisos?} -->|sí| B[Usá esos números]
  A -->|no| C{¿El segundo falla por otros motivos?}
  C -->|sí| D[Multiplicá y escribí el supuesto]
  C -->|no, o no se sabe| E[No multipliques: hay que contar]
```

Otra marca o un aparato nuevo no alcanzan para decir «otros motivos». Dos arcos de marcas distintas suenan con la misma hebilla.

## Completá el caso

El arco sonó con una persona y el perro **no** la marcó. En tu hoja, usá la otra columna de la tabla del perro y calculá la probabilidad de que lleve bengala. Compará el resultado con el 2 % del principio y buscá por qué da eso. Lo vas a necesitar en el chequeo.

> **Fuente.** Desarrollo propio con un caso ficticio. La idea de encadenar resultados, con lo que sale de una cuenta como punto de partida de la siguiente, está en [el §11.3 del libro de Russell A. Poldrack](https://statsthinking21.github.io/statsthinking21-core-spanish-site/bayesian-statistics.html), CC BY-NC 2.0, solo enlace.
