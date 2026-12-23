# Contribuir a los tramos comunes · Contributing

[English below](#english)

Este repo sigue la [guía general de Paths To](https://github.com/pathsto/.github/blob/main/CONTRIBUTING.md#español): cómo elegir una tarea, trabajar en tu máquina, abrir el pull request y qué reglas sigue el contenido. Acá está lo propio de la base.

## Las guías

Las clases, los laboratorios y los desafíos de la base tienen la misma forma que los de un camino:

- [COMO-ARMAR-UNA-CLASE.md](https://github.com/pathsto/ciberseguridad/blob/main/COMO-ARMAR-UNA-CLASE.md): la forma de una clase, de dónde sale el material, cómo se traduce, qué controla el validador y la lista de quien revisa.
- [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md): qué es un desafío, cómo se arma y el kit de evaluación de cada tramo.
- [Tramos comunes](https://github.com/pathsto/app/blob/main/docs/tramos-comunes.md), [idiomas](https://github.com/pathsto/app/blob/main/docs/idiomas.md) y [formato](https://github.com/pathsto/app/blob/main/docs/formato.md), en el repo de la app.
- Las [reglas de la base](README.md#reglas-de-la-base), en el README.

## Lo propio de la base

- **Cada tramo sirve a varios caminos.** Podés usar ejemplos de un área, sin dar por hecho que quien estudia sigue un camino en particular.
- **No cambies el `id` de un tramo, de una clase ni de un paso publicado**: los caminos lo usan y el avance de cada persona se guarda con él.
- Un tramo nuevo entra en `base.json` con sus correlativas y su carpeta en `tramos/`; cada camino lo suma después en su `camino.json`.

## Antes de abrir el pull request

Con la app clonada al lado de este repo:

```sh
cd app && npm ci
npm run validar -- ../base     # tiene que terminar en «Contenido válido»
npm run traducir -- ../base    # qué falta traducir, con la huella a anotar
```

Para ver el tramo en el sitio dentro de un camino que lo usa, cloná también `ciberseguridad` al lado y, desde `app`, `CAMINOS=../ciberseguridad BASES=../base npm run dev -w site`.

---

## English

This repository follows the [Paths To contribution guide](https://github.com/pathsto/.github/blob/main/CONTRIBUTING.md#english). Classes here have the same shape as in a path; the guides are in Spanish: [how to build a class](https://github.com/pathsto/ciberseguridad/blob/main/COMO-ARMAR-UNA-CLASE.md) and [how to build a challenge](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md). Each stage here serves several paths, so do not assume the learner follows a particular one, and never change a published `id`.

Before opening a pull request, run `npm run validar -- ../base` from the app (cloned next to this repository): it must end with `Contenido válido`.
