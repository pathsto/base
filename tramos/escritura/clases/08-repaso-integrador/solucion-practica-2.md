# Un informe posible, y cómo comprobar el tuyo

## Un informe posible

**Resumen**

> Aldo, necesito que decidas el lunes 9 si el martes se reinstala la computadora. Hoy los backups no alcanzan: los de los días 6, 7 y 8 copiaron 0 archivos, aunque el log dice «OK». El último con archivos es el del jueves 5 y tiene 45 de las 48 grabaciones. Si reinstalamos así, se pierden al menos 3, y quizás más, porque de las 5 que se probaron una dio error. Recomiendo copiar la carpeta entera al disco externo el lunes a la noche, después de guardar el último programa, y comprobar que la copia tenga todos los archivos y se escuche. Lleva dos horas. Si no se llega, conviene pasar la reinstalación al martes 17.

**Informe técnico**

> **Qué se verifica.** ¿Cuántos de los 7 backups del 2 al 8 de noviembre de 2026 tienen archivos, y cuántas grabaciones cubre el último que los tiene?
>
> **Material.** `backup.log`, copiado el domingo 8 a las 10:00, y la carpeta `grabaciones`, mirada a la misma hora.
>
> **Pasos.**
> 1. Abrí `backup.log`. Tienen que verse 7 líneas, del 2 al 8 de noviembre.
> 2. En cada una, leé el número que sigue a *files copied*. No uses *status*: dice OK en las siete.
> 3. Contá las que tienen 0 y anotá sus fechas.
> 4. Buscá la última con un número mayor que 0 y comparalo con la cantidad de archivos de la carpeta.
>
> **Resultado.** 3 de 7 backups tienen 0 archivos: días 6, 7 y 8. El último con archivos es el del 5: 45. En la carpeta hay 48. Faltan 3. De 5 archivos de ese backup que se abrieron, 1 dio error: `2026-10-20.wav`.
>
> **Qué no demuestra.** Por qué copió 0 archivos. Cómo están los 40 que no se abrieron. Si el original de `2026-10-20.wav` también está dañado.

## Cómo comprobar otros

Tu informe puede tener otro orden, otras palabras y otra recomendación. Buscá esto:

| Tiene que estar | Por qué |
|---|---|
| Los días 6, 7 y 8 copiaron 0 archivos | Es el hallazgo. «OK» no dice que haya copiado algo |
| 45 de 48 | Es lo que cubre el último backup con archivos |
| 1 de 5 dio error y quedan 40 sin abrir | Sin esto, 45 parece un número seguro |
| Reinstalar borra la carpeta | Es el impacto: después no hay de dónde sacarlas |
| Una medida antes de borrar | Aldo decide el lunes |

| No puede decir | Por qué |
|---|---|
| «7 de 7 backups salieron bien» | Copia el *status* y no mira cuántos archivos hay |
| «Fallan desde el cambio de disco», como causa | Coincide en el tiempo. Nadie lo comprobó. Como posibilidad para revisar, sí vale |
| «El 20 % de las grabaciones está dañado» | Son 5 archivos y no se dice cómo se eligieron |
| «Se perdieron 3 grabaciones» | Todavía están en la carpeta. Se perderían al reinstalar |

**Otros informes que valen.** Alguien puede verificar solo «¿cuántos backups tienen archivos?» y contestar 4 de 7. Sirve si después dice que ninguno tiene las 48. También vale recomendar pasar al 17 directamente. En ese caso hay que contar algo más: si los backups siguen en 0, el del jueves 5 se borra cuando se junten siete más nuevos. Esperar no alcanza sin copiar la carpeta.

**Un detalle fino.** Si recomendás copiar el lunes a la mañana, falta la grabación de esa noche. No invalida tu informe: anotalo y corregí la hora.

La ventana y los nombres de los demás archivos quedan afuera.

**Si te faltó tiempo,** fijate qué escribiste primero. Con el resultado y su límite, el informe ya sirve. Si empezaste por el material y no llegaste al resultado, la próxima vez cambiá el orden.

**Si no viste los ceros,** no es raro: «OK» aparece siete veces. Anotá en qué momento de la lectura podrías haberlos encontrado.

> **Fuente:** el caso y su análisis son propios.
