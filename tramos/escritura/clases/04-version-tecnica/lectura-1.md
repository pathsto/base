# Lo que hace falta menos lo que ya sabe (8 min)

La **versión técnica** de un hallazgo es el informe para quien va a repetir la verificación. Ya sabés que necesita material, pasos y resultado. Queda una decisión: cuánto explicar. El curso de escritura técnica de Google la plantea como una resta:

> **lo que hace falta saber para hacer la tarea − lo que esa persona ya sabe = lo que va en el informe**

Para calcular qué sabe, hacete tres preguntas:

- **¿A qué se dedica?** Da una primera idea y no alcanza sola.
- **¿Qué tan cerca está de este tema?** Dos personas con el mismo oficio pueden conocer programas, lugares o planillas distintas.
- **¿Hace cuánto que no lo usa?** Lo que no se usa se va olvidando.

## Un caso resuelto

Caso ficticio. Gael administra un edificio y sospecha que se pierde agua de noche. Sacó dos fotos del medidor, que muestra ocho cifras: cinco negras y tres rojas. En este medidor, las negras cuentan metros cúbicos y las rojas, litros.

| Foto | Cuándo | Negras | Rojas |
|---|---|---|---|
| `medidor-1.jpg` | 8 de junio de 2026, 23:00 | 00482 | 317 |
| `medidor-2.jpg` | 9 de junio de 2026, 6:00 | 00482 | 443 |

Dos personas van a repetir la cuenta, cada una por su lado. Tomás es encargado de otro edificio y lee un medidor igual todos los meses. Inés es contadora, vive en el cuarto piso y nunca miró un medidor.

| Para hacer la cuenta hay que saber… | Tomás | Inés | ¿Va en el informe? |
|---|---|---|---|
| Restar dos números | Lo sabe | Lo sabe | No |
| Qué cuentan las cifras rojas | Lo sabe | No lo sabe | Sí |
| Qué foto es la primera | No lo sabe | No lo sabe | Sí |

Que Gael sospeche una pérdida no aparece en la tabla: para restar no hace falta. Puede ir en otro lado, nunca mezclado con los pasos.

El informe queda así:

> **Para quién.** Para alguien que sabe restar y nunca leyó un medidor.
>
> **Qué se verifica.** ¿Cuántos litros avanzó el medidor entre las 23:00 del 8 de junio de 2026 y las 6:00 del día siguiente?
>
> **Material.** `medidor-1.jpg` y `medidor-2.jpg`, guardadas junto con este informe.
>
> **Pasos.**
> 1. Abrí `medidor-1.jpg`, la foto de las 23:00. Anotá las ocho cifras seguidas: las cinco negras, que son metros cúbicos, y las tres rojas, que son litros.
> 2. Abrí `medidor-2.jpg`, la foto de las 6:00, y anotá sus ocho cifras de la misma manera.
> 3. Restale el primer número al segundo. El resultado está en litros.
>
> **Resultado** (en otra hoja)**.** 126 litros.
>
> **Qué no demuestra.** Que haya una pérdida. Las fotos muestran que pasó agua, no por dónde salió.

En la clase 2, el hallazgo ya traía el número y el resultado iba en el mismo archivo. Ese archivo sigue sirviendo para guardar lo que encontraste. Para que otra persona lo verifique, cambiá el hallazgo por una pregunta y poné el resultado en otra hoja. Así no conoce el número antes de contar.

Sin la explicación de las cifras rojas, Inés podría copiar solo las negras, que se ven más importantes, y restar 482 menos 482. Le daría cero.

## Para cuál de los dos

Tomás no necesita esa explicación. Aun así, el informe se escribe para Inés: si Tomás lee una frase de más, llega a lo mismo. Si a Inés le falta, no tiene de dónde sacarla. Cuando varias personas van a seguir los mismos pasos, partí de la que menos conoce el tema.

> **Fuente:** la resta y las preguntas por el oficio, la cercanía y el tiempo están adaptadas de Google, [«Audience»](https://developers.google.com/tech-writing/one/audience), de *Technical Writing One*, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y aplicación a un informe de verificación. El caso y las partes del informe son propios.
