import json, sys, importlib, traceback, copy, ast
from pathlib import Path
from levels import RANKS, Chests
from lessons import LESSONS, EXAMPLES

HERE = Path(__file__).parent
SAVE, SOL = HERE / "save.json", HERE / "solution.py"

class OutOfStamina(BaseException): pass

def run(func, args, budget):
    """Run player code, allowing only `budget` executed lines of solution.py."""
    used = 0
    def trace(frame, event, arg):
        nonlocal used
        if frame.f_code.co_filename != func.__code__.co_filename: return None
        if event == "line":
            used += 1
            if used > budget: raise OutOfStamina
        return trace
    sys.settrace(trace)
    try: return func(*args)
    finally: sys.settrace(None)

def show(x):
    if isinstance(x, Chests):
        return f"<{len(x)} sorted chests>"
    r = repr(x)
    return r if len(r) <= 200 else r[:200] + "..."

def broken_rule(level):
    """Check world rules: must use recursion, or no built-in sorting."""
    tree = ast.parse(SOL.read_text())
    top = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == level["fn"]][-1]
    called = lambda node: {getattr(c.func, "id", getattr(c.func, "attr", None)) for c in ast.walk(node) if isinstance(c, ast.Call)}
    if level.get("recursive") and not any(f.name in called(f) for f in ast.walk(top) if isinstance(f, ast.FunctionDef)):
        return "This floor needs recursion: the function (or a helper inside it) must call itself."
    if level.get("no_sort") and {"sorted", "sort"} & called(top):
        return "No sorted() or .sort() here. Write the sort yourself."

def fight(level, rounds, name, practice=False):
    """Return "win", "loss" (costs XP) or "slip" (free)."""
    try:
        sys.modules.pop("solution", None)
        sys.dont_write_bytecode = True
        importlib.invalidate_caches()
        func = getattr(importlib.import_module("solution"), level["fn"], None)
        if func is None:
            print(f"  {level['fn']}() is missing from solution.py. No XP lost.")
            return "slip"
        rule = broken_rule(level)
        if rule:
            print(f"  {rule} No XP lost.")
            return "slip"
        for i in range(rounds):
            args, want = copy.deepcopy(EXAMPLES[level["fn"]]) if practice else level["make"]()
            if practice:
                print("  Input:    " + ", ".join(map(show, args)))
            mine = copy.deepcopy(args)
            got = run(func, mine, level["budget"])
            if got is None:
                print("  Your function returned None. Did you forget `return something`? No XP lost.")
                return "slip"
            try:
                ok = want(got) if callable(want) else got == want
            except Exception:
                ok = False
            changed = level.get("keep") and mine != args
            if not ok or changed:
                print(f"  {name} blocks your strike!")
                print("  Input:    " + ", ".join(show(x) for x in args))
                if not callable(want):
                    print("  Expected: " + show(want))
                print("  You gave: " + show(got))
                if changed:
                    print("  You changed the input list. Return a new one instead.")
                return "loss"
            print("  Example passed! Now try: fight" if practice else f"  Hit! {name} HP [{'#' * (rounds-i-1)}{'.' * (i+1)}]")
        return "win"
    except OutOfStamina:
        print(f"  Too slow: over {level['budget']} lines run. Check for endless or nested loops.")
        return "loss"
    except Exception:
        print("  Your spell backfired. No XP lost.\n" + traceback.format_exc(limit=-1))
        return "slip"

def stub(level):
    head = f"def {level['fn']}("
    text = SOL.read_text() if SOL.exists() else "# Write your code here, save, then type: fight\n"
    if head not in text:
        SOL.write_text(text + f"\n\n{head}{level['sig']}):\n    # {level['story']}\n    pass\n")

def main():
    s = json.loads(SAVE.read_text()) if SAVE.exists() else {"name": input("Hero name: ") or "Hero", "xp": 0, "stage": 0, "skills": []}
    failed = None
    while s["stage"] < len(RANKS) * 2:
        SAVE.write_text(json.dumps(s))
        rank, skill, trial, boss_name, boss = RANKS[s["stage"] // 2]
        is_boss = s["stage"] % 2 == 1
        level = boss if is_boss else trial
        name = boss_name if is_boss else "Training Dummy"
        stub(level)
        print(f"\n=== {s['name']} | Lv {s['xp']//100+1} | XP {s['xp']} | Skills: {', '.join(s['skills']) or 'none'} ===")
        print(f"File: {SOL.resolve()}  (save before fighting)")
        if not is_boss:
            print("\nLESSON: " + LESSONS[rank])
        args, want = EXAMPLES[level["fn"]]
        shown = ", ".join(str(x._d) if isinstance(x, Chests) else repr(x) for x in args)
        print(f"Example: {shown}  ->  {want}")
        print(f"Attempts on this floor: {s.get('tries', {}).get(level['fn'], 0)}")
        print(f"Rank {rank} {'BOSS' if is_boss else 'trial'}: {name}\n{level['story']}\nEdit {level['fn']}() in solution.py")
        cmd = input("[test / fight / hint / quit] > ").strip().lower()
        if cmd == "quit": return
        if cmd == "hint": print("Sage:", level["hint"])
        if cmd == "test":
            print("Practice run, no XP at stake:")
            fight(level, 1, name, practice=True)
        if cmd != "fight": continue
        code = SOL.read_text()
        if code == failed:
            print("Note: solution.py has not changed since your last miss. Did you save?")
        tries = s.setdefault("tries", {})
        tries[level["fn"]] = tries.get(level["fn"], 0) + 1
        result = fight(level, 8 if is_boss else 3, name)
        failed = None if result == "win" else code
        if result == "slip": continue
        if result == "win":
            gain = 150 if is_boss else 50
            s["xp"] += gain; s["stage"] += 1
            print(f"Victory! +{gain} XP")
            if not is_boss:
                s["skills"].append(skill); print(f"New skill forged: {skill}. Use it on the boss!")
        else:
            loss = min(s["xp"], 20 if is_boss else 5)
            s["xp"] -= loss
            print(f"You retreat, alive. {'-' + str(loss) if loss else 'No'} XP{'' if loss else ' lost'}. Skills and rank are safe. Sage: {level['hint']}")
    SAVE.write_text(json.dumps(s))
    print(f"\n{s['name']} cleared this world with {s['xp']} XP!")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgress saved. Farewell!")
