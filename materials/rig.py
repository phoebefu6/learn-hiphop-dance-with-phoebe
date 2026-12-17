"""Draw a pose from build_rig.py as SVG. Same maths as assets/dance-rig.js."""
import math
from build_rig import BONES as B, POSES

def ik(a, t, l1, l2, s):
    dx, dy = t[0] - a[0], t[1] - a[1]
    d = math.hypot(dx, dy) or .001
    reach = min(d, l1 + l2 - .01)
    ux, uy = dx / d, dy / d
    m = (l1 * l1 - l2 * l2 + reach * reach) / (2 * reach)
    h = math.sqrt(max(0, l1 * l1 - m * m))
    mid = (a[0] + m * ux - s * h * uy, a[1] + m * uy + s * h * ux)
    return mid, (a[0] + reach * ux, a[1] + reach * uy), d - (l1 + l2)

def solve(p):
    r = math.radians(p["lean"]); sx, sy = math.sin(r), -math.cos(r)
    hx, hy = p["hip"]
    sw, hw = (3, 2) if p["side"] else (B["shoulder"], B["hip"])
    sc = (hx + sx * B["torso"], hy + sy * B["torso"])
    sh = [(sc[0] + k * sw * math.cos(r), sc[1] + k * sw * math.sin(r)) for k in (-1, 1)]
    hp = [(hx - hw, hy), (hx + hw, hy)]
    j = {"hips": hp, "shoulders": sh, "neck": sc, "over": [],
         "head": (sc[0] + sx * B["head"] + p["head"][0], sc[1] + sy * B["head"] + p["head"][1])}
    j["arms"], j["legs"] = [], []
    for i in (0, 1):
        el, ha, o1 = ik(sh[i], p["hands"][i], B["upper"], B["fore"], p["e"][i])
        kn, an, o2 = ik(hp[i], p["feet"][i], B["thigh"], B["shin"], p["k"][i])
        j["arms"].append((sh[i], el, ha)); j["legs"].append((hp[i], kn, an)); j["over"] += [o1, o2]
    return j

def dancer(name, x, y, s=1.0, C=None, ground=True, ghost=False):
    """C: dict(ink, top, leg, shoe, cap, skin, floor)"""
    p = POSES[name]; j = solve(p)
    f = lambda q: f"{q[0]:.1f} {q[1]:.1f}"
    def limb(a, w, c):
        d = f"M{f(a[0])} L{f(a[1])} L{f(a[2])}"
        if ghost: return f'<path d="{d}" stroke="{C["floor"]}" stroke-width="{w}"/>'
        return f'<path d="{d}" stroke="{C["ink"]}" stroke-width="{w+3.4}"/><path d="{d}" stroke="{c}" stroke-width="{w}"/>'
    def shoe(i):
        ax, ay = j["legs"][i][2]; q = p["shoe"][i]
        d = f"M{ax-4*q:.1f} {ay-3:.1f} h{8*q} q{5*q} 1 {6*q} 7 h{-14*q} z"
        return f'<path d="{d}" fill="{C["floor"] if ghost else C["shoe"]}"' + (f' stroke="{C["floor"]}"' if ghost else ' stroke-width="1.6"') + '/>'
    def hand(i): return "" if ghost else f'<circle cx="{j["arms"][i][2][0]:.1f}" cy="{j["arms"][i][2][1]:.1f}" r="4" fill="{C["skin"]}" stroke-width="1.5"/>'
    sh, hp = j["shoulders"], j["hips"]
    w = 13 if p["side"] else 8
    torso = f"M{f(sh[0])} L{f(sh[1])} L{f(hp[1])} L{f(hp[0])} Z"
    o = f'<g transform="translate({x:g} {y:g}) scale({s:g})">'
    if ground: o += f'<path d="M8 153 H112" stroke="{C["floor"]}" stroke-width="2"/>'
    o += limb(j["arms"][0], 7, C["top"]) + hand(0) if p["side"] else ""
    o += limb(j["legs"][0], 9, C["leg"]) + shoe(0) + limb(j["legs"][1], 9, C["leg"]) + shoe(1)
    if ghost: o += f'<path d="{torso}" fill="{C["floor"]}" stroke="{C["floor"]}" stroke-width="{w}"/>'
    else: o += f'<path d="{torso}" stroke="{C["ink"]}" stroke-width="{w+3.4}" fill="{C["top"]}"/><path d="{torso}" fill="{C["top"]}" stroke="{C["top"]}" stroke-width="{w}"/>'
    hx, hy = j["head"]; R = B["headR"]
    if ghost: o += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{R}" fill="{C["floor"]}" stroke="{C["floor"]}"/>'
    else:
        o += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{R}" fill="{C["skin"]}" stroke-width="1.7"/>'
        o += f'<path d="M{hx-R:.1f} {hy-2:.1f} A{R} {R} 0 0 1 {hx+R:.1f} {hy-2:.1f} ' + (f'h7' if p["side"] else "") + f' Z" fill="{C["cap"]}" stroke-width="1.7"/>'
    for i in ((1,) if p["side"] else (0, 1)): o += limb(j["arms"][i], 7, C["top"]) + hand(i)
    return o + "</g>"

if __name__ == "__main__":
    bad = {n: [round(v, 1) for v in solve(p)["over"] if v > .5] for n, p in POSES.items()}
    print({n: v for n, v in bad.items() if v} or "every hand and foot target is within reach")
