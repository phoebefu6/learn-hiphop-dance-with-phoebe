"""Independent Python reference for assets/hh-live.js.
python3 materials/hh_reference.py            prints the ladder and both ramps
python3 materials/hh_reference.py --check    compares with node on every tempo, then proves a planted fault fails"""
import json, math, pathlib, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
LIMIT = {"new": 126, "practised": 168}; WOB = [.06, -.05, .07, -.03, .05, -.06, .04, -.04]
def up(p): return math.cos(p) < 0
def beat(p, bpm, lv, i):
    ratio = LIMIT[lv] / bpm / 4
    for _ in range(50): p -= (math.sin(p) + 2 * ratio * math.sin(2 * p)) * 3 / 50
    return p + WOB[i % 8]
def run(bpm, d, lv):
    p = math.pi - .1 if d == "up" else .1; seen = []
    for i in range(32): seen.append(up(p)); p = beat(p, bpm, lv, i)
    ok = [s == (d == "up") for s in seen]
    return [sum(ok), ok.index(False) + 1 if False in ok else None, round(60000 / bpm)]
def ramp(lv):
    T = list(range(80, 201, 20)); p, i, out = math.pi - .1, 0, []
    for bpm in T + T[-2::-1]:
        for _ in range(8): p = beat(p, bpm, lv, i); i += 1
        out.append([bpm, up(p)])
    return out
CASES = [(b, d, l) for b in range(60, 201, 5) for d in ("down", "up") for l in LIMIT]
mine = [run(*c) for c in CASES] + [ramp(l) for l in LIMIT]
if "--check" in sys.argv:
    js = f"const H=require('./assets/hh-live.js');const c={json.dumps(CASES)};console.log(JSON.stringify(c.map(([bpm,dir,level])=>{{const r=H.run({{bpm,dir,level}});return [r.held,r.flip,r.ms]}}).concat(['new','practised'].map(l=>H.ramp(l).steps))))"
    node = json.loads(subprocess.run(["node", "-e", js], cwd=R, capture_output=True, text=True, check=True).stdout)
    assert node == mine, [(c, a, b) for c, a, b in zip(CASES, node, mine) if a != b][:5]
    bad = json.loads(json.dumps(node)); bad[7][0] -= 1
    assert bad != mine
    print("agree on", len(mine), "runs; planted fault caught")
else:
    for c in [(90, "down", "new"), (90, "up", "new"), (140, "up", "new"), (140, "up", "practised"), (180, "up", "practised")]: print(c, run(*c))
    for l in LIMIT: print(l, ramp(l))
    for l in LIMIT: print(l, "up, beats held by tempo:", {b: run(b, "up", l)[0] for b in range(100, 201, 5)})
