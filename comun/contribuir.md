# Anexo común · ensayo local para contribuir

Optativo y fuera de las horas de clase. Usá una terminal con shell POSIX y Git, en una carpeta propia fuera de cualquier repositorio. No necesitás cuenta ni conexión. Antes de cada comando, predecí qué cambia. Ejecutá de a una línea.

```sh
pwd
mkdir pathsto-practica && cd pathsto-practica
```

Si falla la creación o el cambio de carpeta, **frená**. Verificá con el segundo `pwd` que estás en la carpeta nueva antes de escribir.

```sh
pwd
printf '%s\n' 'Plan' > plan.txt
ls
cat plan.txt
git init
git status --short
git add plan.txt
git -c user.name=Practice -c user.email=practice@example.invalid commit -m "docs: record plan"
printf '%s\n' 'Check' >> plan.txt
git diff -- plan.txt
git log -1 --oneline
git status --short
```

Comprobá que el archivo contiene el plan, que el historial muestra un commit (una versión registrada) y que el diff (lo que cambió entre dos versiones) muestra una línea agregada que todavía no está en ningún commit. El nombre y correo de práctica solo valen para ese comando. No publiques este ensayo.

Para proponer una mejora real, trabajá en una rama propia de una copia del proyecto. Repetí la comprobación de la clase, revisá `git diff` y `git status --short`, seleccioná solo los archivos previstos y revisá `git diff --cached` antes de hacer el commit con tu identidad. Describí cómo reproducir la prueba al abrir la propuesta.

Consultas, solo enlaces: Athalye, Gjengset y Gonzalez Ortiz, The Missing Semester 2020, [terminal](https://missing.csail.mit.edu/2020/course-shell/) y [Git](https://missing.csail.mit.edu/2020/version-control/), [CC BY-NC-SA 4.0](https://missing.csail.mit.edu/license/); Chacon y Straub, [Pro Git, capítulo 2](https://git-scm.com/book/es/v2), [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). Ejercicio propio.
