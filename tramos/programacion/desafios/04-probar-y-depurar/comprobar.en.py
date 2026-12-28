# Check your tests and your program · Programming 4
#
# 1. Paste your tests and your program between the quotes.
# 2. Save this file and run it:  python3 comprobar.en.py   (on Windows:  py comprobar.en.py)
#
# It says which cases match and which do not. It does not say whether you master the topic: you decide that.
# It uses Python 3.9 or later. It installs nothing and does not use the internet. It runs your program on your machine.

# Leave this line as it is, unless the instructions ask you to write "essential".
VERSION = ""

# One test per line, like:  print(changes([3, 4], 10), 0)
TESTS = r'''

'''

# The whole program. If it has three single quotes in a row inside, change them for three double ones.
PROGRAM = r'''

'''

# ---------------------------------------------------------------------------------------------
# STOP READING HERE IF YOU HAVE NOT FINISHED YET. What follows has a solution and the ten faulty
# versions, like “Compare your solution”. You do not need to look at it to use the file.
# ---------------------------------------------------------------------------------------------

import ast
import itertools
import json
import random
import subprocess
import sys
import textwrap
import time

WAIT = 5  # seconds a call can take before it is stopped
LIMIT = 20  # seconds in total: after that, no more inputs are run
FUNCTION = "changes"
PARAMETERS = ("cuts", "length")
VERSIONS = {"": True, "essential": False, "full": True}

# Eight inputs to test the program.
INPUTS = [
    ([6, 6], 6), ([2, 5, 7, 1], 7), ([13, 4, 9, 13, 5], 12), ([1, 1, 1, 1], 3),
    ([15], 14), ([3, 9, 2, 8], 11), ([5, 1, 5, 1], 6), ([7, 20, 7, 6], 20),
]

# The faulty versions: which rule each one breaks and what it does wrong.
# A, B and C are the faults of the program you got: for those, only the rule is given.
FAULTS = {
    "A": ("3", None),
    "B": ("4", None),
    "C": ("5", None),
    "D": ("1", "putting in the first roll counts as a change"),
    "E": ("2", "it sorts the cuts from smallest to largest before starting"),
    "F": ("4", "when it changes the roll, it adds what was left of the old one to the new one"),
    "G": ("3 and 5", "it also skips the cut that measures exactly `length`"),
    "H": ("5", "a cut of more meters than `length` uses a whole roll"),
    "I": ("1", "the first roll always has 10 meters"),
    "J": ("5", "with a cut of more meters than `length`, it ends there"),
}


def work_out(cuts, length, fault=""):
    """The roll changes according to the five rules. With `fault`, what that version returns."""
    left = {"D": 0, "I": 10}.get(fault, length)
    times = 0
    for cut in sorted(cuts) if fault == "E" else cuts:
        needs = cut
        if cut > length or (fault == "G" and cut == length):
            needs = 0
            if fault == "J":
                return times
            if fault == "H":
                needs = length
        if needs > left or (fault == "A" and needs == left) or (fault == "C" and cut > left):
            times = times + 1
            left = length + (left if fault == "F" else 0)
            if fault == "B":
                continue
        left = left - needs
    return times


def more_inputs():
    """Many more inputs: all the short lists with small rolls and some long ones. Always the same."""
    found = []
    for length in range(1, 5):
        for how_many in range(5):
            for cuts in itertools.product(range(1, length + 2), repeat=how_many):
                found.append((list(cuts), length))
    chance = random.Random(4)
    for _ in range(500):
        length = chance.randint(1, 40)
        found.append(([chance.randint(1, length + 3) for _ in range(chance.randint(1, 12))], length))
    return sorted(found, key=lambda e: (len(e[0]), sum(e[0])))


# Runs in another process: if the pasted program does not end or breaks, this one goes on.
ISOLATED = r'''
import io, json, sys
job = json.loads(sys.stdin.read())
out = sys.stdout
class Screen(io.TextIOBase):
    text = ""
    def writable(self):
        return True
    def write(self, s):
        if len(self.text) < 200:
            self.text += s[:200]
        return len(s)
def report(**data):
    out.write("\n" + job["key"] + json.dumps(data) + "\n")
    out.flush()
def error(e):
    line = None
    if isinstance(e, SyntaxError) and e.filename == "<program>":
        line = e.lineno
    step = e.__traceback__
    while step:
        if step.tb_frame.f_code.co_filename == "<program>":
            line = step.tb_lineno
        step = step.tb_next
    try:
        message = (e.msg if isinstance(e, SyntaxError) else str(e))[:200]
    except BaseException:
        message = ""
    return {"kind": type(e).__name__, "message": message, "line": line}
try:
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (2 ** 29, 2 ** 29))
except BaseException:
    pass
sys.stdin = io.StringIO()
sys.stdout = sys.stderr = Screen()
space = {"__name__": "program"}
try:
    exec(compile(job["program"], "<program>", "exec"), space)
    function = space.get(job["function"])
except BaseException as e:
    report(load=error(e))
else:
    report(load="good" if callable(function) else "missing")
    for cuts, length in job["calls"] if callable(function) else []:
        sys.stdout = sys.stderr = screen = Screen()
        own = list(cuts)
        try:
            gave = function(own, length)
            number = isinstance(gave, (int, float))
            data = {"gave": gave if number else repr(gave)[:80], "number": number}
            json.dumps(data)
        except BaseException as e:
            data = {"error": error(e)}
        data["showed"] = screen.text.strip()[:60]
        data["changed"] = own != cuts
        report(**data)
'''


def run(program, calls):
    """Runs the program with each call. Returns how it loaded and one result per call."""
    load, results, stopped, start = None, [], 0, time.monotonic()
    while True:
        key = "%032x " % random.SystemRandom().getrandbits(128)
        pending = calls[len(results):]
        job = {"program": program, "function": FUNCTION, "calls": pending, "key": key}
        process = subprocess.Popen(
            [sys.executable, "-I", "-X", "utf8", "-c", ISOLATED],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        )
        sent = json.dumps(job).encode("utf-8")
        slow = False
        try:
            text = process.communicate(sent, timeout=WAIT)[0]
        except subprocess.TimeoutExpired:
            slow = True
            process.kill()
            text = process.communicate()[0]
        notes = []
        for line in text.decode("utf-8", "replace").split("\n"):
            if line.startswith(key):
                try:
                    notes.append(json.loads(line[len(key):]))
                except ValueError:
                    pass
        why = {"kind": "slow" if slow else "closed", "message": "", "line": None}
        if not notes:
            return why, []
        load = notes[0]["load"]
        if load != "good":
            return load, []
        results += notes[1:]
        if len(results) >= len(calls):
            return load, results
        if len(notes) == 1:  # if some answered, the missing one is tried again with the whole time
            results.append({"error": why})
            stopped += 1
        if stopped == 2 or time.monotonic() - start > LIMIT:
            results += [{"error": {"kind": "not run", "message": "", "line": None}}] * (len(calls) - len(results))
            return load, results


def clean(text):
    """What was pasted, without the ``` marks or the extra indentation."""
    lines = [r for r in text.expandtabs(4).split("\n") if not r.strip().startswith("```")]
    return textwrap.dedent("\n".join(lines)).strip("\n") + "\n"


def write_call(cuts, length):
    return "%s(%s, %s)" % (FUNCTION, cuts, length)


def read_tests(text):
    """Separates the tests that can be checked from those that cannot. Returns (tests, notes)."""
    tests, notes, names = [], [], {}

    def value(node):
        if isinstance(node, ast.Name) and node.id in names:
            return names[node.id]
        return ast.literal_eval(node)

    def is_call(node):
        return isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == FUNCTION

    try:
        parts = ast.parse(text).body
    except (SyntaxError, ValueError) as e:
        line = getattr(e, "lineno", None) or 1
        every = text.split("\n")
        return [], [("error", "Python cannot read your tests. Look at line %d: %s" % (line, every[min(line, len(every)) - 1].strip()))]
    for part in parts:
        source = " ".join((ast.get_source_segment(text, part) or "").split())[:100]
        node = part.value if isinstance(part, ast.Expr) else part
        if isinstance(part, ast.Assign) and len(part.targets) == 1 and isinstance(part.targets[0], ast.Name):
            try:
                names[part.targets[0].id] = value(part.value)
                continue
            except (ValueError, TypeError):
                pass
        two = []
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print":
            two = node.args
            node = two[0] if len(two) == 1 else None
        elif isinstance(node, ast.Assert):
            node = node.test
        if isinstance(node, ast.Compare) and len(node.ops) == 1 and isinstance(node.ops[0], ast.Eq):
            two = [node.left, node.comparators[0]]
        if len(two) == 2 and is_call(two[1]) and not is_call(two[0]):
            two = [two[1], two[0]]
        if len(two) != 2 or not is_call(two[0]):
            notes.append(("unread", source))
            continue
        try:
            data = dict(zip(PARAMETERS, [value(a) for a in two[0].args]))
            data.update({k.arg: value(k.value) for k in two[0].keywords})
            cuts, length = data[PARAMETERS[0]], data[PARAMETERS[1]]
            whole = lambda n: type(n) is int and n >= 1
            usable = len(data) == 2 and len(two[0].args) <= 2 and isinstance(cuts, list) and all(map(whole, cuts)) and whole(length)
        except (ValueError, TypeError, KeyError):
            notes.append(("unread", source))
            continue
        if not usable:
            notes.append(("outside", source))
            continue
        try:
            mine = value(two[1])
            if type(mine) not in (int, float):
                mine = None
        except (ValueError, TypeError):
            mine = None
        tests.append({"cuts": list(cuts), "length": length, "mine": mine, "source": source, "right": work_out(cuts, length)})
    return tests, notes


def title(text):
    print("\n" + text + "\n" + "-" * len(text))


def explain(error, program):
    """A runtime error, in one sentence."""
    kind = error["kind"]
    if kind == "slow":
        return "it did not end in %d seconds: it may be a loop that does not stop" % WAIT
    if kind == "closed":
        return "the program closed Python before answering"
    phrase = "Python stopped with %s" % kind
    if error["message"]:
        phrase += ": " + error["message"]
    lines = program.split("\n")
    if error["line"] and error["line"] <= len(lines):
        phrase += "\n        line %d of your program: %s" % (error["line"], lines[error["line"] - 1].strip())
    if kind == "NameError":
        phrase += "\n        It uses a name that does not exist: check the spelling."
    if kind == "EOFError":
        phrase += "\n        The program asks for data with input: it has to use only what it receives."
    return phrase


def objective_1(tests):
    title("OBJECTIVE 1 · The expected result comes from the request")
    good = [p for p in tests if p["mine"] is not None and p["mine"] == p["right"]]
    for p in tests:
        call = write_call(p["cuts"], p["length"])
        if p in good:
            print("  matches        %s: you wrote %s" % (call, p["mine"]))
        elif p["mine"] is None:
            print("  DOES NOT MATCH %s\n        the expected result has to be a number written by you, not a call or anything else" % p["source"])
        else:
            print("  DOES NOT MATCH %s: you wrote %s and it should be %s" % (call, p["mine"], p["right"]))
    print("  %d of %d tests match." % (len(good), len(tests)))
    return good


def objective_2(good):
    title("OBJECTIVE 2 · Your tests uncover the faults")
    print("  Only the tests that match in objective 1 are used.")
    uncovered = 0
    for letter, (rule, what) in FAULTS.items():
        for p in good:
            returns = work_out(p["cuts"], p["length"], letter)
            if returns != p["right"]:
                uncovered += 1
                print("  uncovered      version %s, with %s: expected %s, returns %s" % (letter, write_call(p["cuts"], p["length"]), p["right"], returns))
                break
        else:
            print("  GETS PAST YOU  version %s: it breaks %s %s%s" % (letter, "rules" if " " in rule else "rule", rule, ". It is a fault of the program you got" if what is None else "; " + what))
    print("  Uncovered: %d of %d faulty versions." % (uncovered, len(FAULTS)))


def objective_3(tests, program):
    title("OBJECTIVE 3 · Your program meets the request")
    own_ones = [(p["cuts"], p["length"]) for p in tests]
    shown = own_ones + [e for e in INPUTS if e not in own_ones]
    others = [e for e in more_inputs() if e not in shown]
    load, results = run(program, shown + others)
    if load != "good":
        print("  *** RUNTIME ERROR: no case could be tried ***")
        if load == "missing":
            print("      Your program has no function called %s." % FUNCTION)
        else:
            print("      " + explain(load, program))
        print("  This is not a wrong result: fix it and run again.")
        return
    count = {"good": 0, "bad": 0, "error": 0, "none": 0}
    rest = dict(count)
    first, showed, changed, previous = {}, None, None, None
    for i, ((cuts, length), r) in enumerate(zip(shown + others, results)):
        call, expected = write_call(cuts, length), work_out(cuts, length)
        if "error" in r and r["error"]["kind"] == "not run":
            how, text = "none", ""
        elif "error" in r:
            phrase = explain(r["error"], program)
            how, text = "error", "  *** ERROR ***  %s\n        %s" % (call, "the same error" if phrase == previous else phrase)
            previous = phrase
        elif r["number"] and r["gave"] == expected:
            how, text = "good", "  matches        %s: expected %s, returns %s" % (call, expected, r["gave"])
        else:
            how, text = "bad", "  DOES NOT MATCH %s: expected %s, returns %s" % (call, expected, r["gave"])
            if not r["number"]:
                text += "\n        It is not a number. Check whether the return is missing."
        if r.get("showed") and not showed:
            showed = (call, r["showed"].split("\n")[0])
        if r.get("changed") and not changed:
            changed = call
        if i < len(shown):
            count[how] += 1
            if text:
                print(text)
        else:
            rest[how] += 1
            first.setdefault(how, text)
    print("  Of %d cases: %d match, %d do not." % (len(shown), count["good"], count["bad"]))
    print("  Of another %d inputs: %d match, %d do not." % (len(others), rest["good"], rest["bad"]))
    if rest["bad"] and not count["bad"]:
        print("  The shortest one that does not match:\n" + first["bad"])
    if count["error"] + rest["error"]:
        print("  *** RUNTIME ERRORS: %d. They do not count as cases that do not match: there was no result. ***" % (count["error"] + rest["error"]))
        if not count["error"]:
            print(first["error"])
    if count["none"] + rest["none"]:
        print("  Not run: %d inputs, because the program took too long or stopped answering." % (count["none"] + rest["none"]))
    if showed:
        print("  MISSING        the request says it shows nothing, and with %s it showed: %s" % showed)
    if changed:
        print("  MISSING        the request says it does not modify the list it receives, and with %s it changed it" % changed)
    if count["bad"] or rest["bad"]:
        print("  Choose the shortest case and follow it on paper: in which round does it depart from the rules?")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    version = VERSION.strip().lower()
    pending = []
    if version not in VERSIONS:
        pending.append('in VERSION, write "essential" or leave the quotes empty')
    if not TESTS.strip():
        pending.append("paste your tests in TESTS")
    if not PROGRAM.strip():
        pending.append("paste your program in PROGRAM")
    if pending:
        print("Before running, open this file and fill in the top part:")
        for f in pending:
            print("  - " + f)
        return
    program = clean(PROGRAM)
    tests, notes = read_tests(clean(TESTS))
    print(("Version: %s. " % version if version else "") + "This shows which cases match. It is not a grade.")
    for kind, text in notes:
        if kind == "error":
            print("\n*** ERROR IN YOUR TESTS ***\n  " + text)
        elif kind == "outside":
            print("\nThis test is not used, because the request does not allow its input:\n  " + text)
        else:
            print("\nThis line is not used, because it does not have the form print(%s([3, 4], 10), 0):\n  %s" % (FUNCTION, text))
    if tests:
        good = objective_1(tests)
        if VERSIONS[version]:
            objective_2(good)
    else:
        print("\nThere was no test left to check. The objectives that depend on your tests were not looked at.")
    objective_3(tests, program)
    title("IN YOUR OWN WORDS")
    print("  Why does the program you got fail objective 3? If yours still does not match in some case,")
    print("  answer about yours. In two or three sentences: an input, the round in which it departs from")
    print("  the rules and the cause. The guide is in “Compare your solution”, part 4.")


if __name__ == "__main__":
    main()
