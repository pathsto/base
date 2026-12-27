// Controles del plan de la base que no necesitan la app: base.json se lee y tiene lo que pide, los ids no se repiten,
// las correlativas apuntan a tramos de la base y no forman ciclos, y cada carpeta de tramos/ es un tramo de la
// base con su tramo.json del mismo id. El validador completo (esquemas, clases, laboratorios, desafíos, traducciones)
// es el de la app, pathsto/app: corre en el mismo trabajo (validacion.yml), y a mano con npm run validar -- ../base.
// Uso: node .github/validar-base.mjs
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const errores = [];
const leer = (ruta) => {
  try {
    return JSON.parse(readFileSync(ruta, "utf8"));
  } catch (e) {
    errores.push(`${ruta}: no se puede leer como JSON (${e.message})`);
    return null;
  }
};

const base = leer("base.json");
if (base) {
  for (const campo of ["id", "titulo", "version", "repo", "tramos"]) if (base[campo] === undefined) errores.push(`base.json: falta ${campo}`);
  const tramos = Array.isArray(base.tramos) ? base.tramos : [];
  const ids = new Map(tramos.map((m) => [m.id, m]));
  if (ids.size !== tramos.length) errores.push("base.json: hay ids de tramo repetidos");
  for (const m of tramos) {
    if (!/^[a-z0-9-]+$/.test(m.id ?? "")) errores.push(`base.json: el id ${JSON.stringify(m.id)} tiene que ir en minúsculas, sin acentos ni espacios`);
    if ("paso" in m) errores.push(`base.json: ${m.id} tiene paso, y el paso lo pone cada camino`);
    for (const r of m.requiere ?? []) if (!ids.has(r)) errores.push(`base.json: ${m.id} requiere ${r}, que no está en la base`);
    if (m.junto_con && !ids.has(m.junto_con)) errores.push(`base.json: ${m.id} se cursa junto con ${m.junto_con}, que no está en la base`);
  }
  const estado = new Map();
  const visitar = (id, camino) => {
    if (estado.get(id) === "listo") return;
    if (estado.get(id) === "visitando") return errores.push(`base.json: ciclo de correlativas ${[...camino, id].join(" → ")}`);
    estado.set(id, "visitando");
    for (const r of ids.get(id)?.requiere ?? []) visitar(r, [...camino, id]);
    estado.set(id, "listo");
  };
  for (const id of ids.keys()) visitar(id, []);
  for (const d of existsSync("tramos") ? readdirSync("tramos") : []) {
    if (!statSync(join("tramos", d)).isDirectory()) continue;
    if (!ids.has(d)) errores.push(`existe tramos/${d} pero base.json no tiene ningún tramo con ese id`);
    const tramo = existsSync(join("tramos", d, "tramo.json")) ? leer(join("tramos", d, "tramo.json")) : (errores.push(`tramos/${d}: falta tramo.json`), null);
    if (tramo && tramo.id !== d) errores.push(`tramos/${d}/tramo.json: el id es ${tramo.id} y su carpeta se llama ${d}`);
  }
}

for (const e of errores) console.error(`error: ${e}`);
if (errores.length) process.exit(1);
console.log(`Plan de la base válido: ${base.tramos.length} tramos.`);
