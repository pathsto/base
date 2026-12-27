#!/usr/bin/env bash
# Lista los desafíos y arma la matriz del workflow Validación.
# Uso: listar-desafios.sh, desde la raíz del repo.
#
# Un desafío dice en desafio.json cómo se valida. Si «validacion» falta o es «pruebas», entra
# en la matriz. Si es «agente», no tiene nada para correr: se controla su estructura y se
# nombra en el resumen. Otro valor falla. Nunca se deduce por los archivos: a uno con
# pruebas al que le falta algo lo frenan sus controles.
#
# Los nombres de archivo y los textos vienen del pull request: se tratan siempre como texto, y
# mostrar() evita que un nombre raro se lea como una orden de GitHub Actions o como Markdown.
set -euo pipefail
shopt -s nullglob

# Escribe un nombre ajeno en una sola línea. %q alcanza para «::orden::», que solo vale
# al principio; «##[orden]» vale en cualquier parte de la línea y se corta aparte.
mostrar() {
    local texto orden='##[' corte='# #['
    printf -v texto %q "$1"
    printf '%s' "${texto//"$orden"/$corte}"
}

# Dice cómo se valida un desafío: «pruebas», «agente», «ilegible» u «otro» y el valor.
# Se compara dentro de jq: Bash borraría un salto de línea al final o un carácter nulo.
validacion_de() {
    jq -rs '
        if length != 1 or (.[0] | type) != "object" then "ilegible"
        elif .[0] | has("validacion") | not then "pruebas"
        else .[0].validacion | if . == "pruebas" or . == "agente" then . else "otro " + tojson end
        end' "$1" 2>/dev/null || echo ilegible
}

problema() {
    echo "::error::$(mostrar "$1"): $2"
    fallas=$((fallas + 1))
}

legible() { jq -es 'length == 1 and (.[0] | type) == "object"' "$1" >/dev/null 2>&1; }

# Solo la estructura de un desafío de agente: qué archivos y campos van y cuáles no.
# El esquema completo y las huellas de las traducciones los mira el validador de la app.
controlar_agente() {
    local archivo campo
    for archivo in {consigna,validador,comparar}{,.en}.md desafio.en.json; do
        [[ -f $1/$archivo ]] || problema "$1" "falta $archivo"
    done
    for archivo in pruebas entorno solucion trampas rubrica{,.en}.md; do
        [[ ! -e $1/$archivo && ! -L $1/$archivo ]] || problema "$1" "sobra $archivo: es de los desafíos con pruebas"
    done
    for campo in red semillas_ci escrita pruebas; do
        if jq -e --arg campo "$campo" 'has($campo)' "$1/desafio.json" >/dev/null; then
            problema "$1" "sobra el campo $campo en desafio.json: es de los desafíos con pruebas"
        fi
    done
    if [[ -f $1/desafio.en.json ]] && ! legible "$1/desafio.en.json"; then
        problema "$1" 'desafio.en.json no se puede leer como un objeto JSON'
    fi
    # La autoevaluación es optativa, pero va en los dos idiomas.
    [[ -e $1/autoevaluacion.json || -e $1/autoevaluacion.en.json ]] || return 0
    for archivo in autoevaluacion{,.en}.json; do
        if [[ ! -f $1/$archivo ]]; then
            problema "$1" "falta $archivo"
        elif ! legible "$1/$archivo"; then
            problema "$1" "$archivo no se puede leer como un objeto JSON"
        elif ! jq -e --arg en "$archivo" '.preguntas | type == (if $en == "autoevaluacion.en.json" then "object" else "array" end) and length >= 1 and length <= 5' "$1/$archivo" >/dev/null 2>&1; then
            problema "$1" "$archivo tiene que traer de 1 a 5 preguntas"
        fi
    done
}

fallas=0
pruebas='[]'
con_pruebas=()
de_agente=()
for carpeta in tramos/*/desafios/*/; do
    carpeta=${carpeta%/}
    if [[ ! -f $carpeta/desafio.json ]]; then
        problema "$carpeta" 'falta desafio.json'
        continue
    fi
    validacion=$(validacion_de "$carpeta/desafio.json")
    case $validacion in
        pruebas | agente) ;;
        ilegible)
            problema "$carpeta" 'desafio.json no se puede leer como un objeto JSON'
            continue ;;
        *)
            problema "$carpeta" "validacion es $(mostrar "${validacion#otro }") en desafio.json, y solo puede ser «pruebas» o «agente»"
            continue ;;
    esac
    if [[ $validacion == agente ]]; then
        controlar_agente "$carpeta"
        de_agente+=("$(mostrar "$carpeta")")
        continue
    fi
    modos=(linux)
    if [[ -f $carpeta/entorno/Dockerfile ]]; then modos+=(docker); fi
    con_pruebas+=("$(mostrar "$carpeta") (${modos[*]})")
    for modo in "${modos[@]}"; do
        pruebas=$(jq -c --arg d "$carpeta" --arg m "$modo" '. + [{desafio: $d, modo: $m}]' <<< "$pruebas")
    done
done

{
    # Con cuatro espacios, Markdown lo muestra tal cual.
    printf '    Corren sus pruebas: %s\n' "${#con_pruebas[@]}"
    if (( ${#con_pruebas[@]} )); then printf '    %s\n' "${con_pruebas[@]}"; fi
    printf '    Se validan con un agente y no corren; se controla su estructura: %s\n' "${#de_agente[@]}"
    if (( ${#de_agente[@]} )); then printf '    %s\n' "${de_agente[@]}"; fi
} | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"
if (( fallas )); then exit 1; fi
echo "pruebas=$pruebas" >> "${GITHUB_OUTPUT:-/dev/stdout}"
