"""Check algebraic b + f(1-b) shapes in extracted EDF6 Deferred expression DAGs.

Usage: python3 tools/audit_edf6_whitening.py blender-mdb-addon-...zip

Run on the unmodified Blender MDB add-on source archive. This is structural
pattern detection, not proof of in-game program selection or pixel output.
"""

import gzip
import json
import sys
import zipfile
from functools import lru_cache


archive = sys.argv[1]
with zipfile.ZipFile(archive) as z:
    members = [m for m in z.namelist() if m.endswith("shader_gbuffer.json.gz")]
    assert len(members) == 1, members
    records = json.loads(gzip.decompress(z.read(members[0])))["EDF6"]


def analyze(nodes, root):
    @lru_cache(None)
    def expr(i):
        v = nodes[i]
        kind = v[0]
        if kind != "op":
            return tuple(v)
        op = v[1]
        if op == "neg":
            return minus(expr(v[2]))
        args = [expr(j) for j in v[2:]]
        if op == "mul":
            neg = False
            factors = []
            for arg in args:
                if arg[0] == "neg":
                    neg = not neg
                    arg = arg[1]
                if arg[0] == "mul":
                    factors.extend(arg[1:])
                else:
                    factors.append(arg)
            val = ("mul", *sorted(factors, key=str))
            return minus(val) if neg else val
        if op == "add":
            return ("add", *sorted(args, key=str))
        if op == "sub":
            return ("add", *sorted([args[0], minus(args[1])], key=str))
        return (op, *args)

    def minus(e):
        return e[1] if e[0] == "neg" else ("neg", e)

    def complement(e, base):
        return e[0] == "add" and len(e) == 3 and set(e[1:]) == {("const", 1.0), minus(base)}

    def whitening(e):
        if e[0] != "add" or len(e) != 3:
            return None
        for i in (1, 2):
            base = e[i]
            other = e[3-i]
            if other[0] == "mul" and any(complement(x, base) for x in other[1:]):
                return (base, tuple(x for x in other[1:] if not complement(x, base)))
        return None

    return whitening(expr(root))


families = []
for name, record in records.items():
    deferred = record.get("deferred")
    if not deferred:
        continue
    nodes = deferred["nodes"]
    roots = deferred["roots"]
    matched = [channel for channel in ("x", "y", "z") if analyze(nodes, roots[f"o0.{channel}"])]
    if matched:
        families.append((name, "".join(matched)))

print(f"Programs: {len(records)}; whitening matches: {len(families)}")
for name, channels in families:
    print(name, channels)

if len(sys.argv) > 2:
    for name in sys.argv[2:]:
        d = records[name]["deferred"]
        base, factor = analyze(d["nodes"], d["roots"]["o0.x"])
        print("DETAIL", name)
        print("BASE", str(base)[:800])
        print("FACTOR", str(factor)[:1400])
