# Las notas antes de publicar (20 min)

**Sin ayuda.** Todo el caso es **ficticio**. Una huerta comunitaria riega con un programador automático. Tiene dos sectores, Norte y Sur. Ramiro escribió este informe:

> **Qué se verifica.** ¿En cuántos riegos de septiembre de 2026 algún sector se quedó sin agua?
>
> **Material.** `riego.log`, el archivo donde el programador anota la fecha y la hora de cada riego y los litros que pasaron por cada sector. Son 40 riegos.
>
> **Resultado** (en otra hoja)**.** Sur: 6 de 40 con 0 litros. Norte: 0 de 40.
>
> **Qué no demuestra.** Por qué pasó. Tampoco qué ocurrió antes de septiembre.

Datos del lugar:

- Cuando Sur se queda sin agua, sus plantas esperan hasta el día siguiente.
- Antes de contar, Ramiro había anotado que esperaba 3 riegos sin agua.
- En 2 de esas 6 veces hizo mucho calor y se secaron 18 de las 300 plantas de Sur.
- Elena siguió los pasos de Ramiro con el mismo `riego.log` y también contó 6.
- En la carpeta están `informe.md`, `resumen.md` y `riego.log`. En el primer commit había además un `contactos.csv` con los teléfonos de quienes cuidan la huerta. En el segundo, Ramiro lo borró. Todavía no publicó nada.
- `resumen.md` no tiene los pasos y dice que no se sabe la causa. Es para quien decide si se compra otro programador.
- La huerta le dio permiso para publicar el informe y el log.

Antes de publicar, Ramiro dejó estas notas. **Tres tienen un error.** Una nota tiene un error si el informe o los datos la desmienten, o si afirma algo que no sale de ellos.

1. El alcance es el sector Sur: 6 de 40 riegos sin agua. En Norte no pasó ninguna vez en septiembre.
2. El programador deja sin agua a Sur el 6 % de las veces: se secaron 18 de sus 300 plantas.
3. El impacto es que Sur pasa un día sin agua, y en dos de esas seis veces hubo plantas que se secaron.
4. Que Elena haya contado también 6 respalda la cuenta. No explica por qué el agua no llegó a Sur esos días.
5. Antes de contar anoté que esperaba 3 y me dio 6: en septiembre, Sur se quedó sin agua el doble de veces que en un mes común.
6. Elena y yo contamos con el mismo log. Si el programador anotara mal los litros, las dos cuentas darían 6 igual.
7. Ya borré `contactos.csv` con un commit nuevo, así que puedo publicar este repositorio.
8. En `riego.log` hay solo fechas, horas y litros por sector. Con el permiso de la huerta, se puede publicar así.
9. En el resumen no puse los pasos. Sí puse que no sabemos la causa, porque puede cambiar si conviene comprar otro programador.

Marcá primero las tres que revisarías antes y por qué. Después, para cada error, copiá **el dato que lo desmiente o el que falta** y escribí la corrección. Para las demás, anotá qué las respalda.
