# Cerrar un informe (11 min)

Un informe está cerrado cuando otra persona puede comprobar cada resultado sin preguntarte y publicarlo no expone a nadie. Son cuatro revisiones.

**1. Las dos versiones.** La técnica y la ejecutiva dan los mismos números, y el límite que puede cambiar la decisión está en las dos.

**2. La evidencia de cada resultado.** Va en el **informe de verificación**, con una fila por resultado.

**3. La ayuda.** Si alguien o algo te ayudó, contás qué pediste, qué descartaste y por qué, y cómo comprobaste lo que aceptaste.

**4. Lo que no se publica.**

## Un caso para completar

Caso ficticio. La cooperadora de una escuela probó 24 notebooks el martes 10 de noviembre de 2026. Cinco no encendieron. Nina repitió los pasos y llegó a los mismos cinco códigos. Después, Raúl enchufó esas cinco con un cargador que funcionaba en las otras, y encendieron 3. Nadie las abrió ni probó sus propios cargadores.

| Resultado | Evidencia | Cómo se comprobó | Qué no demuestra |
|---|---|---|---|
| 5 de 24 no encienden | `prueba.csv`, un código por equipo | Nina repitió los pasos: los mismos 5 códigos | Por qué no encienden |
| 3 de esas 5 encienden con otro cargador | `prueba.csv`, columna «Con otro cargador» | ______ | ______ |

En papel, completá las dos celdas que faltan. Cuidado con la última: es fácil escribir la causa que te imaginás. Guardala para el chequeo.

«Lo revisé» no sirve en la tercera columna. Decí qué se hizo, quién lo hizo y qué dio.

## Qué sacar antes de publicar

| Qué puede aparecer | Qué hacer |
|---|---|
| Nombres, teléfonos, direcciones, correos | Borrarlos o cambiarlos por códigos. La lista que dice quién es cada código queda fuera de la carpeta |
| Una descripción que señala a alguien: «la única persona que enseña arpa» | Contarlo de otra manera: «una persona del equipo» |
| Capturas con pestañas, notificaciones o un usuario a la vista | Recortarlas, o hacerlas de nuevo con datos inventados |
| Contraseñas y direcciones que abren algo sin pedirlas | Sacarlas. Si se publicaron o las pudo ver alguien más, además cambiarlas |
| Una falla que sigue abierta en un sistema | No publicarla hasta que quien lo administra la arregle y esté de acuerdo |

Los datos tampoco son tuyos por haberlos contado. Pedí permiso a quien te los dio.

## El historial también se publica

Un repositorio guarda la historia de la carpeta. Cada versión guardada es un **commit**. Si en el primero subiste una planilla con teléfonos y en el segundo la borraste, la planilla ya no se ve en la carpeta, y **sigue en el primer commit**.

Por eso el orden es: primero limpiar, después hacer el primer commit. Si ya la habías guardado y todavía no publicaste nada, lo más simple es empezar un repositorio nuevo. Copiá solo los archivos limpios, no la carpeta entera: el historial está en una carpeta oculta, `.git`.

Si ya estaba publicada, borrarla no alcanza:

- Una contraseña se cambia primero.
- Un dato personal no se puede cambiar. Hay que reescribir el historial, y conviene pedir ayuda. Aun así, la versión vieja puede seguir accesible en el sitio donde la publicaste y en copias de otras personas. Pedile al sitio que la saque y avisale a quien corresponda.

> **Fuente:** que los datos quedan en el historial, que un secreto se cambia primero y que la versión vieja puede seguir en el sitio y en otras copias está adaptado de [«Removing sensitive data from a repository»](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), de GitHub Docs, consultado el 22 de diciembre de 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y aplicación a un informe. Las cuatro revisiones, la primera tabla, la lista de qué sacar y el caso son propios.
