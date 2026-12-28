# Tramos comunes de Paths To

**Shared stages of [Paths To](https://pathsto.org): critical thinking, programming, logic, writing, probability and how AI models work, used by several learning paths, in Spanish and English.** · **Los tramos comunes de [Paths To](https://pathsto.org): pensamiento crítico, programación, lógica, escritura, probabilidad y cómo funcionan los modelos de IA, que usan varios caminos, en español y en inglés.**

Para sumarte, mirá [CONTRIBUTING.md](CONTRIBUTING.md). Cómo validarlo en tu máquina: [abajo](#cómo-contribuir).

Esta base reúne los tramos comunes de [Paths To](https://pathsto.org). Cada camino define en su plan dónde va cada tramo. El material se mantiene acá y lo que avanzás en un tramo cuenta en todos los caminos que lo usan.

## Qué hay

- `base.json` enumera los tramos y sus correlativas dentro de la base. Su traducción al inglés está en `base.en.json`.
- `tramos/<id>/` contiene el plan (`tramo.json`), los recursos externos (`recursos.json`) y las clases, laboratorios y desafíos disponibles. Las traducciones van junto a cada original, por ejemplo `tramo.en.json`.
- `desafiar.sh` genera y verifica una instancia de un desafío en tu máquina. Se usa con `bash desafiar.sh tramos/<id>/desafios/01-…`.

| Tramo | Correlativas en la base | Se cursa junto con |
|---|---|---|
| `pensamiento-critico` · Pensamiento crítico y argumentación | ninguna | Escritura |
| `programacion` · Resolución de problemas y programación | ninguna | |
| `logica` · Lógica y matemática discreta | ninguna | |
| `escritura` · Escritura y comunicación técnica | Pensamiento crítico | Pensamiento crítico |
| `probabilidad` · Probabilidad y estadística | Lógica | |
| `modelos-ia` · Cómo funcionan los modelos de IA | Programación y Lógica | |

En un camino con los niveles prendidos, Lógica es recomendada: no es requisito de Probabilidad ni de Modelos de IA, y no frena a ninguno de los dos. Lo dice `requiere_con_niveles`, en `base.json`. Sigue en el plan y conserva su propio aprobado. Con los niveles apagados valen las correlativas de la tabla. · In a path with levels turned on, Logic is recommended: it is not required for Probability or How AI models work, and it holds back neither of them. `requiere_con_niveles`, in `base.json`, says so. It stays in the plan and keeps its own pass. With levels turned off, the prerequisites in the table apply.

Los cuatro primeros tramos de la tabla vienen de [pathsto/ciberseguridad](https://github.com/pathsto/ciberseguridad). Cada plan y cada clase indica qué conviene saber antes, qué vas a entender y qué podés construir y comprobar.

Las clases están publicadas. Ninguna persona las revisó todavía; si encontrás un error, avisanos. · The classes are published. No one has reviewed them yet; if you find a mistake, let us know.

Cada tramo se termina sin depender de nadie. En `tramos/<id>/evaluacion/` están los casos, la lista para corregirte y un prompt para validar tu proyecto con tu propio asistente, o a mano si no usás uno. Los desafíos son para practicar y no frenan nada. · You can finish every stage without depending on anyone. In `tramos/<id>/evaluacion/` you'll find the cases, the checklist to grade yourself and a prompt to validate your project with your own assistant, or by hand if you don't use one. The challenges are for practice and don't hold anything back.

## Cómo sumar un tramo a un camino

En la lista `tramos` de `camino.json`, agregá el tramo con su posición, sus correlativas y el campo `desde` que identifica la base.

```json
{ "id": "logica", "numero": 3, "titulo": "Lógica y matemática discreta", "bloque": "Base común", "paso": 2, "requiere": [], "desde": "pathsto/base" }
```

El camino usa el contenido de esta base sin copiar la carpeta. Tiene que incluir las correlativas de `base.json` y puede pedir más. Por ejemplo, Escritura requiere Pensamiento crítico, directamente o a través de otro tramo. Consultá el [formato de Paths To](https://github.com/pathsto/app/blob/main/docs/formato.md) y la [guía de tramos comunes](https://github.com/pathsto/app/blob/main/docs/tramos-comunes.md).

## Material común · Shared material

- [Lista de problemas](comun/problemas.md) · [Problem list](comun/problemas.en.md)
- [Anexo práctico para contribuir](comun/contribuir.md) · [Contribution practice](comun/contribuir.en.md)

## Cómo contribuir

Cualquiera puede sumar o mejorar una clase, un laboratorio o un desafío de estos tramos por pull request. Empezá por [CONTRIBUTING.md](CONTRIBUTING.md) y la [lista de primeras tareas](https://github.com/pathsto/.github/blob/main/docs/primeras-tareas.md). Estas guías explican cómo preparar el material.

- [COMO-ARMAR-UNA-CLASE.md](https://github.com/pathsto/ciberseguridad/blob/main/COMO-ARMAR-UNA-CLASE.md): la forma de una clase, qué controla el validador y qué mira una persona.
- [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md): qué es un desafío, cómo se arma y cómo se corrige.
- [Idiomas](https://github.com/pathsto/app/blob/main/docs/idiomas.md): cada traducción va al lado de su original y anota de qué versión sale.
- **Evaluación de cada tramo**: en `tramos/<id>/evaluacion/` van un examinador para pegar en el asistente propio, la misma rúbrica como lista de casillas, un banco de verdadero o falso y `validar-proyecto.md`, con el prompt para que cada persona valide su proyecto. Nadie depende de otra persona para terminar un tramo: no pidas pares, correctores ni un oral con alguien. El modelo es [el de Pensamiento crítico](tramos/pensamiento-critico/evaluacion/README.md).

### Reglas de la base

- Usá `base.json` para el plan compartido. Las carpetas `clases/`, `labs/` y `desafios/` van dentro de `tramos/<id>/`.
- Escribí cada tramo para que sirva en distintos caminos. Podés usar ejemplos de un área sin dar por hecho que quien estudia sigue un camino en particular.
- Para sumar un tramo que sirva a varios caminos, agregalo en `base.json` con sus correlativas y creá su carpeta en `tramos/`. Cada camino lo incorpora en su propio `camino.json`.
- Conservá el `id` de cada tramo. Los caminos lo usan para identificarlo y el sitio guarda el avance con ese dato.

Antes de abrir el pull request, corré el validador de la app.

```sh
git clone https://github.com/pathsto/app       # al lado de este repo
cd app && npm ci
npm run validar -- ../base
npm run traducir -- ../base                    # qué falta traducir, con la huella a anotar
```

Tiene que terminar en `Contenido válido`. Hace falta Git y Node 22.23.4 o más nuevo.

Para ver el tramo en el sitio con el camino que lo usa, cloná también el camino al lado (`git clone https://github.com/pathsto/ciberseguridad`) y, desde `app`, corré `CAMINOS=../ciberseguridad BASES=../base npm run dev -w site`.

## Qué corre en cada pull request

GitHub Actions, sin secretos y con permiso de solo lectura, con el workflow [Validación](.github/workflows/validacion.yml):

- **Contenido**: corre el validador completo de [pathsto/app](https://github.com/pathsto/app), con su `main`, y controla que no cambie ni se borre una versión de una evaluación ya publicada.
- **Laboratorios**: lee todos los JSON, controla el plan de `base.json` (ids, correlativas sin ciclos, una carpeta por tramo de la base) y prueba cada laboratorio con su `probar.sh`, sin red y, si tiene `Dockerfile`, en Docker.
- **Desafíos**: corre los controles de cada desafío con pruebas (instancias, solución de referencia y trampas), sin red y en Docker. Uno con `"validacion": "agente"` en `desafio.json` no corre: se controla que estén sus archivos y se nombra en el resumen.

En cada push a `main` corre lo mismo y, si pasa todo, el último trabajo le pide a Cloudflare que rearme pathsto.org. También se puede pedir a mano, sin correr las pruebas: Actions → [Avisar al sitio](.github/workflows/avisar-al-sitio.yml) → Run workflow, en `main`.

El CI de [pathsto/app](https://github.com/pathsto/app) también valida el `main` de este repo, y el build del sitio no se arma si algo no es válido.

## Reglas

- Lo primero se hace a mano: de memoria, sin ayuda y con tus palabras. Los agentes entran después, para escalar lo que ya sabés hacer.
- Todo resultado lleva su evidencia.
- El material se arma con fuentes que existen y se citan. Lo que no tiene fuente no va.

## Licencia

El contenido es [CC BY-SA 4.0](LICENSE), igual que el de los caminos. Los recursos externos conservan su propia licencia. Al proponer contenido aceptás publicarlo con esta licencia.
