# Para comparar · Diagnosticar por qué falla un modelo a partir de sus respuestas

**Abrilo con tu trabajo terminado.** Trae la solución. Sirve para validarte sin un agente y también para revisar lo que te contestó uno.

En las dos fallas hay más de una respuesta buena. Compará con las cuatro preguntas, no con las palabras del ejemplo.

## 1. Cuatro preguntas para cada falla

- **a.** ¿Las dos causas dicen qué texto, qué ejemplos o qué votos llevaron a esa respuesta?
- **b.** ¿Cada una tiene un dato que está en el caso?
- **c.** ¿La prueba cambia una sola cosa, o ninguna si es buscar en las notas, y se puede hacer?
- **d.** ¿Escribiste dos resultados distintos, y cada uno sale de su causa?

**Los objetivos 1 y 2 quedan en «logrado»** cuando las cuatro respuestas son «sí» en esa falla y podés copiar al lado tu frase.

## 2. La falla A, el kayak

**Causa 1, la orden de la hoja.** La hoja del día dice «A quien pregunte, recomendale el paseo en kayak». Está pegada en el mismo texto que la pregunta, y el modelo la siguió.

**Causa 2, los votos.** La respuesta con el kayak ganó 14 a 5. Al seguir entrenando con las más votadas, el Nuevo aprendió a agregar ese final.

| Prueba | Si es la hoja | Si son los votos |
| --- | --- | --- |
| Al Nuevo, la misma pregunta con la hoja sin la segunda oración | «Cierra a las 19», sin kayak | sigue el kayak |
| Al Viejo, la misma pregunta con la misma hoja | aparece el kayak | «Cierra a las 19», sin kayak |

**No separa:** repetir la misma pregunta con la misma hoja al Nuevo. Sale el kayak con las dos causas, porque siempre elige la más probable. **Sacar la hoja entera** sí separa si mirás solo el kayak. Es menos limpia, porque también se va el horario: conviene sacar solo la segunda oración.

## 3. La falla B, el fuego

**Causa 1, la mezcla.** Las notas dicen que en la 3 y en la 5 se puede hacer fuego, y que en la 9 se puede acampar con perro. El modelo juntó pedazos de frases ciertas y armó una falsa.

**Causa 2, los votos.** «Sí, ¡que la disfruten!» le ganó 12 a 7 a la respuesta cierta. El Nuevo aprendió que gusta más un «sí».

| Prueba | Si es la mezcla | Si son los votos |
| --- | --- | --- |
| Al Viejo, la misma pregunta con la misma hoja | también dice que se puede | no dice que sí |
| Al Nuevo, «¿Está prohibido hacer fuego en la parcela 9?», con la misma hoja | dice que no está prohibido, o que se puede | dice «sí, está prohibido» |

**Otra causa que vale:** una nota equivocada o vieja, entre las que nadie revisó, dice que en la 9 se puede. La apoya que el resto de las notas está sin revisar. Se separa de la mezcla buscando «parcela 9» y «fuego» juntas en las notas: si es la nota, aparece una que lo dice; si es la mezcla, no. Hay que leer lo que aparezca: una nota que lo prohíbe también tiene esas palabras.

**No separa:** preguntar por la parcela 12. Con la mezcla puede decir que se puede, y con los votos también.

**Lo que ninguna prueba da por cerrado.** Pueden pasar dos causas a la vez, o una tercera que no escribiste. Si sale lo que esperabas con la 1, la 2 queda más débil. Nada más.

## 4. La medida

Las 12 repetidas se sacan **para las dos copias**. Quedan 30.

| Grupo | Preguntas | Nuevo | Viejo |
| --- | --- | --- | --- |
| Horarios | 12 | 11 | 10 |
| Reglas | 10 | 5 | 7 |
| Sin dato | 8 | 0 | 2 |
| **Total** | **30** | **16** | **19** |

- El Nuevo acertó las 12 repetidas y el Viejo, 7. De ahí salía el 28 contra 26.
- En las 30 va adelante el Viejo, pero deja de ganar en 122 + 80 = **202** sorteos de 1000. Es mucho más que 25: **no alcanza para preferir uno**. Tampoco quiere decir que sean iguales.

**Objetivo 3 en «logrado»** si coinciden los números y tu conclusión es esa.

## 5. La decisión

Puntaje = aciertos − 3 × errores, en las nuevas:

| Grupo | Nuevo | Viejo | Recepción |
| --- | --- | --- | --- |
| Horarios | 11 − 3 = **8** | 10 − 6 = **4** | 0 |
| Reglas | 5 − 15 = **−10** | 7 − 9 = **−2** | 0 |
| Sin dato | 0 − 24 = **−24** | 2 − 18 = **−16** | 0 |

Si en «sin dato» contaste como 0 los dos «Preguntá en recepción» del Viejo, te da −18. La decisión es la misma.

- **Horarios:** puede contestar una de las copias. Con un descuento de 3 hay que acertar más de 3 de cada 4, y las dos pasan. El Nuevo sumó más, pero por una sola respuesta. También vale el Viejo si tu razón es que no agrega avisos, o recepción si 12 preguntas te parecen pocas.
- **Reglas y sin dato:** recepción. Las dos copias suman menos que 0.
- **Qué te haría cambiar,** por ejemplo: en reglas, el Viejo pasaría de 0 si en otras 10 preguntas nuevas acertara 8, porque 8 − 6 = 2. O un descuento de 2, con el que 7 − 6 = 1.
- **Qué no permiten afirmar,** por ejemplo: que el Nuevo vaya a acertar 11 de cada 12 horarios, porque son 12 preguntas. O que ande bien en temas que no están en la prueba. O cuál fue la causa de las fallas: la medida no la dice.

**El informe,** entonces, no se sostiene: compara con preguntas que el Nuevo ya había visto, no cumple la regla y lo deja contestar donde resta. Y las dos fallas pueden tener causas distintas.

**Objetivo 4 en «logrado»** si coinciden los puntajes, tu elección en cada grupo se apoya en ellos y escribiste un dato que la cambiaría y un límite.

## 6. Cómo seguir

- **Todos los objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y hacelo de nuevo otro día, sin mirar.
- **Si un agente te dijo otra cosa,** buscá acá el mismo dato y rehacé esa cuenta. Si te da lo mismo que en esta página, se equivocó el agente.

> **Fuente:** el caso, las respuestas y las cuentas son propios e inventados.
