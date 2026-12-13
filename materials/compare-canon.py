"""Compare the python and node canon BY VALUE (five ladder rungs x twelve charts + extracts + mart builds, three break
buttons on every rung, every value of the five levers on every rung, the a3 mini bill). Exit 1 on any difference.
Self-test: --plant perturbs one node number (the Revenue scorecard's billed bytes on rung 2) by 0.1% and must fail.
Also checks that the browser data file holds the same object as bench-data.json."""
import json, subprocess, sys, os, re
H = os.path.dirname(os.path.abspath(__file__))
def sh(cmd): return json.loads(subprocess.check_output(cmd, cwd=H))
tmp = os.path.join(H, ".canon-py.json")
subprocess.check_call([sys.executable, "bench_ref.py", "--json", tmp], cwd=H, stdout=subprocess.DEVNULL)
py = json.load(open(tmp)); os.remove(tmp)
js = sh(["node", "run-bench-node.js"])
if "--plant" in sys.argv:
    js["ladder"]["part"]["charts"][1]["reads"][0]["billed"] *= 1.001
bad, n = [], [0]
def walk(a, b, where):
    if isinstance(a, dict):
        if not isinstance(b, dict) or set(a) != set(b): bad.append((where, "keys")); return
        for k in a: walk(a[k], b[k], where + "." + k)
    elif isinstance(a, list):
        if not isinstance(b, list) or len(a) != len(b): bad.append((where, "len")); return
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, where + "[%d]" % i)
    elif isinstance(a, bool) or isinstance(b, bool) or a is None or b is None:
        n[0] += 1
        if a != b: bad.append((where, a, b))
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        n[0] += 1
        if abs(a - b) > 1e-9 * max(1.0, abs(a)): bad.append((where, a, b))
    else:
        n[0] += 1
        if a != b: bad.append((where, a, b))
walk(py, js, "canon")
src = open(os.path.join(H, "..", "assets", "data-studio-bench-data.js")).read()
blob = re.search(r"var LSD = (\{.*\});\nif \(typeof module", src, re.S).group(1)
same = json.loads(blob) == json.load(open(os.path.join(H, "bench-data.json")))
if not same: bad.append(("browser data file differs from warehouse-stats.json",))
for r in ("raw", "part", "cache", "extract", "mart"):
    b = py["ladder"][r]
    print("%-8s %.3f TiB  list $%.2f  after free $%.2f  queries %d" % (r, b["query_tib"], b["list_usd"], b["free_usd"], round(b["queries_month"])))
print("values compared:", n[0], "| browser data == json:", same)
print("DIFFERENCES:", bad[:10] if bad else "none")
sys.exit(1 if bad else 0)
