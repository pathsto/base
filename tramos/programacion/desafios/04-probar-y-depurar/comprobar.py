# Comprobá tus pruebas y tu programa · Programación 4
#
# 1. Pegá tus pruebas y tu programa entre las comillas.
# 2. Guardá este archivo y corrélo:  python3 comprobar.py   (en Windows:  py comprobar.py)
#
# Dice qué casos coinciden y cuáles no. No dice si dominás el tema: eso lo decidís vos.
# Usa Python 3.9 o posterior. No instala nada ni usa internet. Corre tu programa en tu máquina.

# Dejá esta línea como está, salvo que la consigna te pida escribir "esencial".
VERSION = ""

# Una prueba por renglón, como:  print(cambios([3, 4], 10), 0)
PRUEBAS = r'''

'''

# El programa entero. Si adentro tiene tres comillas simples seguidas, cambialas por tres dobles.
PROGRAMA = r'''

'''

# ---------------------------------------------------------------------------------------------
# NO SIGAS LEYENDO SI TODAVÍA NO TERMINASTE. Lo que sigue trae una solución y las diez versiones
# falladas, como «Compará tu solución». Para usar el archivo no hace falta mirarlo.
# ---------------------------------------------------------------------------------------------

import ast
import itertools
import json
import random
import subprocess
import sys
import textwrap
import time

ESPERA = 5  # segundos que puede tardar una llamada antes de cortarla
LIMITE = 20  # segundos en total: después no se corren más entradas
FUNCION = "cambios"
PARAMETROS = ("cortes", "largo")
VERSIONES = {"": True, "esencial": False, "completa": True}

# Ocho entradas para probar el programa.
ENTRADAS = [
    ([6, 6], 6), ([2, 5, 7, 1], 7), ([13, 4, 9, 13, 5], 12), ([1, 1, 1, 1], 3),
    ([15], 14), ([3, 9, 2, 8], 11), ([5, 1, 5, 1], 6), ([7, 20, 7, 6], 20),
]

# Las versiones falladas: qué regla rompe cada una y qué hace mal.
# A, B y C son las fallas del programa recibido: de esas se dice solo la regla.
FALLAS = {
    "A": ("3", None),
    "B": ("4", None),
    "C": ("5", None),
    "D": ("1", "poner el primer rollo cuenta como un cambio"),
    "E": ("2", "ordena los cortes de menor a mayor antes de empezar"),
    "F": ("4", "al cambiar el rollo, le suma al nuevo lo que quedaba del anterior"),
    "G": ("3 y 5", "saltea también el corte que mide justo `largo`"),
    "H": ("5", "un corte de más metros que `largo` usa un rollo entero"),
    "I": ("1", "el primer rollo tiene siempre 10 metros"),
    "J": ("5", "con un corte de más metros que `largo`, termina ahí"),
}


def calcular(cortes, largo, falla=""):
    """Los cambios de rollo según las cinco reglas. Con `falla`, lo que devuelve esa versión."""
    queda = {"D": 0, "I": 10}.get(falla, largo)
    veces = 0
    for corte in sorted(cortes) if falla == "E" else cortes:
        pide = corte
        if corte > largo or (falla == "G" and corte == largo):
            pide = 0
            if falla == "J":
                return veces
            if falla == "H":
                pide = largo
        if pide > queda or (falla == "A" and pide == queda) or (falla == "C" and corte > queda):
            veces = veces + 1
            queda = largo + (queda if falla == "F" else 0)
            if falla == "B":
                continue
        queda = queda - pide
    return veces


def otras_entradas():
    """Muchas entradas más: todas las listas cortas con rollos chicos y algunas largas. Siempre las mismas."""
    lista = []
    for largo in range(1, 5):
        for cuantos in range(5):
            for cortes in itertools.product(range(1, largo + 2), repeat=cuantos):
                lista.append((list(cortes), largo))
    azar = random.Random(4)
    for _ in range(500):
        largo = azar.randint(1, 40)
        lista.append(([azar.randint(1, largo + 3) for _ in range(azar.randint(1, 12))], largo))
    return sorted(lista, key=lambda e: (len(e[0]), sum(e[0])))


# Corre en otro proceso: si el programa pegado no termina o se corta, este sigue.
AISLADO = r'''
import io, json, sys
trabajo = json.loads(sys.stdin.read())
salida = sys.stdout
class Pantalla(io.TextIOBase):
    texto = ""
    def writable(self):
        return True
    def write(self, s):
        if len(self.texto) < 200:
            self.texto += s[:200]
        return len(s)
def avisar(**datos):
    salida.write("\n" + trabajo["clave"] + json.dumps(datos) + "\n")
    salida.flush()
def error(e):
    renglon = None
    if isinstance(e, SyntaxError) and e.filename == "<programa>":
        renglon = e.lineno
    tramo = e.__traceback__
    while tramo:
        if tramo.tb_frame.f_code.co_filename == "<programa>":
            renglon = tramo.tb_lineno
        tramo = tramo.tb_next
    try:
        mensaje = (e.msg if isinstance(e, SyntaxError) else str(e))[:200]
    except BaseException:
        mensaje = ""
    return {"tipo": type(e).__name__, "mensaje": mensaje, "renglon": renglon}
try:
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (2 ** 29, 2 ** 29))
except BaseException:
    pass
sys.stdin = io.StringIO()
sys.stdout = sys.stderr = Pantalla()
espacio = {"__name__": "programa"}
try:
    exec(compile(trabajo["programa"], "<programa>", "exec"), espacio)
    funcion = espacio.get(trabajo["funcion"])
except BaseException as e:
    avisar(carga=error(e))
else:
    avisar(carga="bien" if callable(funcion) else "falta")
    for cortes, largo in trabajo["llamadas"] if callable(funcion) else []:
        sys.stdout = sys.stderr = pantalla = Pantalla()
        propia = list(cortes)
        try:
            dio = funcion(propia, largo)
            numero = isinstance(dio, (int, float))
            datos = {"dio": dio if numero else repr(dio)[:80], "numero": numero}
            json.dumps(datos)
        except BaseException as e:
            datos = {"error": error(e)}
        datos["mostro"] = pantalla.texto.strip()[:60]
        datos["cambio"] = propia != cortes
        avisar(**datos)
'''


def correr(programa, llamadas):
    """Corre el programa con cada llamada. Devuelve cómo cargó y un resultado por llamada."""
    carga, resultados, cortadas, comienzo = None, [], 0, time.monotonic()
    while True:
        clave = "%032x " % random.SystemRandom().getrandbits(128)
        faltan = llamadas[len(resultados):]
        trabajo = {"programa": programa, "funcion": FUNCION, "llamadas": faltan, "clave": clave}
        proceso = subprocess.Popen(
            [sys.executable, "-I", "-X", "utf8", "-c", AISLADO],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        )
        entrada = json.dumps(trabajo).encode("utf-8")
        demora = False
        try:
            texto = proceso.communicate(entrada, timeout=ESPERA)[0]
        except subprocess.TimeoutExpired:
            demora = True
            proceso.kill()
            texto = proceso.communicate()[0]
        avisos = []
        for renglon in texto.decode("utf-8", "replace").split("\n"):
            if renglon.startswith(clave):
                try:
                    avisos.append(json.loads(renglon[len(clave):]))
                except ValueError:
                    pass
        por_que = {"tipo": "demora" if demora else "corte", "mensaje": "", "renglon": None}
        if not avisos:
            return por_que, []
        carga = avisos[0]["carga"]
        if carga != "bien":
            return carga, []
        resultados += avisos[1:]
        if len(resultados) >= len(llamadas):
            return carga, resultados
        if len(avisos) == 1:  # si contestó alguna, la que falta se prueba de nuevo con todo el tiempo
            resultados.append({"error": por_que})
            cortadas += 1
        if cortadas == 2 or time.monotonic() - comienzo > LIMITE:
            resultados += [{"error": {"tipo": "sin correr", "mensaje": "", "renglon": None}}] * (len(llamadas) - len(resultados))
            return carga, resultados


def limpiar(texto):
    """Lo pegado, sin las marcas ``` ni la sangría de más."""
    renglones = [r for r in texto.expandtabs(4).split("\n") if not r.strip().startswith("```")]
    return textwrap.dedent("\n".join(renglones)).strip("\n") + "\n"


def escribir(cortes, largo):
    return "%s(%s, %s)" % (FUNCION, cortes, largo)


def leer_pruebas(texto):
    """Separa las pruebas que se pueden comprobar de las que no. Devuelve (pruebas, avisos)."""
    pruebas, avisos, nombres = [], [], {}

    def valor(nodo):
        if isinstance(nodo, ast.Name) and nodo.id in nombres:
            return nombres[nodo.id]
        return ast.literal_eval(nodo)

    def es_llamada(nodo):
        return isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Name) and nodo.func.id == FUNCION

    try:
        partes = ast.parse(texto).body
    except (SyntaxError, ValueError) as e:
        renglon = getattr(e, "lineno", None) or 1
        todos = texto.split("\n")
        return [], [("error", "Python no puede leer tus pruebas. Mirá el renglón %d: %s" % (renglon, todos[min(renglon, len(todos)) - 1].strip()))]
    for parte in partes:
        fuente = " ".join((ast.get_source_segment(texto, parte) or "").split())[:100]
        nodo = parte.value if isinstance(parte, ast.Expr) else parte
        if isinstance(parte, ast.Assign) and len(parte.targets) == 1 and isinstance(parte.targets[0], ast.Name):
            try:
                nombres[parte.targets[0].id] = valor(parte.value)
                continue
            except (ValueError, TypeError):
                pass
        dos = []
        if isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Name) and nodo.func.id == "print":
            dos = nodo.args
            nodo = dos[0] if len(dos) == 1 else None
        elif isinstance(nodo, ast.Assert):
            nodo = nodo.test
        if isinstance(nodo, ast.Compare) and len(nodo.ops) == 1 and isinstance(nodo.ops[0], ast.Eq):
            dos = [nodo.left, nodo.comparators[0]]
        if len(dos) == 2 and es_llamada(dos[1]) and not es_llamada(dos[0]):
            dos = [dos[1], dos[0]]
        if len(dos) != 2 or not es_llamada(dos[0]):
            avisos.append(("sin leer", fuente))
            continue
        try:
            datos = dict(zip(PARAMETROS, [valor(a) for a in dos[0].args]))
            datos.update({k.arg: valor(k.value) for k in dos[0].keywords})
            cortes, largo = datos[PARAMETROS[0]], datos[PARAMETROS[1]]
            entero = lambda n: type(n) is int and n >= 1
            sirve = len(datos) == 2 and len(dos[0].args) <= 2 and isinstance(cortes, list) and all(map(entero, cortes)) and entero(largo)
        except (ValueError, TypeError, KeyError):
            avisos.append(("sin leer", fuente))
            continue
        if not sirve:
            avisos.append(("fuera", fuente))
            continue
        try:
            puse = valor(dos[1])
            if type(puse) not in (int, float):
                puse = None
        except (ValueError, TypeError):
            puse = None
        pruebas.append({"cortes": list(cortes), "largo": largo, "puse": puse, "fuente": fuente, "corresponde": calcular(cortes, largo)})
    return pruebas, avisos


def titulo(texto):
    print("\n" + texto + "\n" + "-" * len(texto))


def explicar(error, programa):
    """Un error de ejecución, en una frase."""
    tipo = error["tipo"]
    if tipo == "demora":
        return "no terminó en %d segundos: puede ser un bucle que no para" % ESPERA
    if tipo == "corte":
        return "el programa cerró Python antes de contestar"
    frase = "Python se detuvo con %s" % tipo
    if error["mensaje"]:
        frase += ": " + error["mensaje"]
    renglones = programa.split("\n")
    if error["renglon"] and error["renglon"] <= len(renglones):
        frase += "\n        renglón %d de tu programa: %s" % (error["renglon"], renglones[error["renglon"] - 1].strip())
    if tipo == "NameError":
        frase += "\n        Usa un nombre que no existe: fijate si está bien escrito."
    if tipo == "EOFError":
        frase += "\n        El programa pide un dato con input: tiene que usar solo lo que recibe."
    return frase


def objetivo_1(pruebas):
    titulo("OBJETIVO 1 · Lo esperado sale del pedido")
    bien = [p for p in pruebas if p["puse"] is not None and p["puse"] == p["corresponde"]]
    for p in pruebas:
        llamada = escribir(p["cortes"], p["largo"])
        if p in bien:
            print("  coincide      %s: pusiste %s" % (llamada, p["puse"]))
        elif p["puse"] is None:
            print("  NO COINCIDE   %s\n        lo esperado tiene que ser un número escrito por vos, no una llamada ni otra cosa" % p["fuente"])
        else:
            print("  NO COINCIDE   %s: pusiste %s y corresponde %s" % (llamada, p["puse"], p["corresponde"]))
    print("  Coinciden %d de %d pruebas." % (len(bien), len(pruebas)))
    return bien


def objetivo_2(bien):
    titulo("OBJETIVO 2 · Tus pruebas descubren las fallas")
    print("  Se usan solo las pruebas que coinciden en el objetivo 1.")
    descubiertas = 0
    for letra, (regla, que) in FALLAS.items():
        for p in bien:
            devuelve = calcular(p["cortes"], p["largo"], letra)
            if devuelve != p["corresponde"]:
                descubiertas += 1
                print("  descubierta   versión %s, con %s: esperado %s, devuelve %s" % (letra, escribir(p["cortes"], p["largo"]), p["corresponde"], devuelve))
                break
        else:
            print("  SE ESCAPA     versión %s: rompe %s %s%s" % (letra, "las reglas" if " " in regla else "la regla", regla, ". Es una falla del programa recibido" if que is None else "; " + que))
    print("  Descubiertas: %d de %d versiones falladas." % (descubiertas, len(FALLAS)))


def objetivo_3(pruebas, programa):
    titulo("OBJETIVO 3 · Tu programa cumple el pedido")
    propias = [(p["cortes"], p["largo"]) for p in pruebas]
    a_la_vista = propias + [e for e in ENTRADAS if e not in propias]
    otras = [e for e in otras_entradas() if e not in a_la_vista]
    carga, resultados = correr(programa, a_la_vista + otras)
    if carga != "bien":
        print("  *** ERROR DE EJECUCIÓN: no se pudo probar ningún caso ***")
        if carga == "falta":
            print("      En tu programa no hay una función llamada %s." % FUNCION)
        else:
            print("      " + explicar(carga, programa))
        print("  Esto no es un resultado incorrecto: arreglalo y volvé a correr.")
        return
    cuenta = {"bien": 0, "mal": 0, "error": 0, "nada": 0}
    resto = dict(cuenta)
    primeras, mostro, cambio, anterior = {}, None, None, None
    for i, ((cortes, largo), r) in enumerate(zip(a_la_vista + otras, resultados)):
        llamada, esperado = escribir(cortes, largo), calcular(cortes, largo)
        if "error" in r and r["error"]["tipo"] == "sin correr":
            como, texto = "nada", ""
        elif "error" in r:
            frase = explicar(r["error"], programa)
            como, texto = "error", "  *** ERROR ***  %s\n        %s" % (llamada, "el mismo error" if frase == anterior else frase)
            anterior = frase
        elif r["numero"] and r["dio"] == esperado:
            como, texto = "bien", "  coincide      %s: esperado %s, devuelve %s" % (llamada, esperado, r["dio"])
        else:
            como, texto = "mal", "  NO COINCIDE   %s: esperado %s, devuelve %s" % (llamada, esperado, r["dio"])
            if not r["numero"]:
                texto += "\n        No es un número. Fijate si falta el return."
        if r.get("mostro") and not mostro:
            mostro = (llamada, r["mostro"].split("\n")[0])
        if r.get("cambio") and not cambio:
            cambio = llamada
        if i < len(a_la_vista):
            cuenta[como] += 1
            if texto:
                print(texto)
        else:
            resto[como] += 1
            primeras.setdefault(como, texto)
    print("  De %d casos: coinciden %d, no coinciden %d." % (len(a_la_vista), cuenta["bien"], cuenta["mal"]))
    print("  De otras %d entradas: coinciden %d, no coinciden %d." % (len(otras), resto["bien"], resto["mal"]))
    if resto["mal"] and not cuenta["mal"]:
        print("  La más corta que no coincide:\n" + primeras["mal"])
    if cuenta["error"] + resto["error"]:
        print("  *** ERRORES DE EJECUCIÓN: %d. No cuentan como casos que no coinciden: ahí no hubo resultado. ***" % (cuenta["error"] + resto["error"]))
        if not cuenta["error"]:
            print(primeras["error"])
    if cuenta["nada"] + resto["nada"]:
        print("  Sin correr: %d entradas, porque el programa tardó demasiado o dejó de contestar." % (cuenta["nada"] + resto["nada"]))
    if mostro:
        print("  FALTA         el pedido dice que no muestra nada, y con %s mostró: %s" % mostro)
    if cambio:
        print("  FALTA         el pedido dice que no modifica la lista que recibe, y con %s la cambió" % cambio)
    if cuenta["mal"] or resto["mal"]:
        print("  Elegí el caso más corto y seguilo en papel: ¿en qué vuelta se aparta de las reglas?")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    version = VERSION.strip().lower()
    faltan = []
    if version not in VERSIONES:
        faltan.append('en VERSION, escribí "esencial" o dejá las comillas vacías')
    if not PRUEBAS.strip():
        faltan.append("pegá tus pruebas en PRUEBAS")
    if not PROGRAMA.strip():
        faltan.append("pegá tu programa en PROGRAMA")
    if faltan:
        print("Antes de correr, abrí este archivo y completá la parte de arriba:")
        for f in faltan:
            print("  - " + f)
        return
    programa = limpiar(PROGRAMA)
    pruebas, avisos = leer_pruebas(limpiar(PRUEBAS))
    print(("Versión %s. " % version if version else "") + "Esto muestra qué casos coinciden. No es una nota.")
    for tipo, texto in avisos:
        if tipo == "error":
            print("\n*** ERROR EN TUS PRUEBAS ***\n  " + texto)
        elif tipo == "fuera":
            print("\nNo se usa esta prueba, porque su entrada no está permitida por el pedido:\n  " + texto)
        else:
            print("\nNo se usa este renglón, porque no tiene la forma print(%s([3, 4], 10), 0):\n  %s" % (FUNCION, texto))
    if pruebas:
        bien = objetivo_1(pruebas)
        if VERSIONES[version]:
            objetivo_2(bien)
    else:
        print("\nNo quedó ninguna prueba para comprobar. Los objetivos que dependen de tus pruebas no se miraron.")
    objetivo_3(pruebas, programa)
    titulo("CON TUS PALABRAS")
    print("  ¿Por qué falla en el objetivo 3 el programa que recibiste? Si el tuyo todavía no coincide")
    print("  en algún caso, contestá sobre el tuyo. En dos o tres oraciones: una entrada, la vuelta en la")
    print("  que se aparta de las reglas y la causa. La guía está en «Compará tu solución», parte 4.")


if __name__ == "__main__":
    main()
