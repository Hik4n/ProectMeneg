import csv
import json
import random
import datetime as dt
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent
P4, P5 = ROOT.parent / "phase-4", ROOT.parent / "phase-5"
N, SEED = 120000, 20261112
ROLES = ["BE", "FE", "ALG", "QA"]
RULES = ["SLK", "FREE", "LST", "LFT", "LSTLFT", "GRPW", "LPT", "MIS", "GRD", "GRWC", "GCRWC", "ROT"]

def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))

def write(path, header, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(header)
        w.writerows(rows)

H = read(P4 / "history_tasks.csv")
A = read(P4 / "academic_tasks.csv")
W = read(P5 / "project_wbs.csv")
B = {int(x["id"][1:]): dict(name=x["task"], uc=x["uc"], d=int(x["hours"]), r=x["resource"], p=[int(p[1:]) for p in x["predecessors"].split(",") if p]) for x in W}
assert all(v["d"] > 0 and v["r"] in ROLES and all(p in B for p in v["p"]) for v in B.values())
succ = {i: [j for j in B if i in B[j]["p"]] for i in B}
topo = []
while len(topo) < len(B):
    ready = [i for i in B if i not in topo and set(B[i]["p"]) <= set(topo)]
    if not ready:
        raise ValueError("Cycle in dependencies")
    topo.extend(ready)

ES, EF, LS, LF = {}, {}, {}, {}
for i in topo:
    ES[i] = max([EF[j] for j in B[i]["p"]] or [0])
    EF[i] = ES[i] + B[i]["d"]
CP = max(EF.values())
for i in reversed(topo):
    LF[i] = min([LS[j] for j in succ[i]] or [CP])
    LS[i] = LF[i] - B[i]["d"]
slack = {i: LS[i] - ES[i] for i in B}
free = {i: min([ES[j] for j in succ[i]] or [CP]) - EF[i] for i in B}

def priority(i, rule):
    d = B[i]["d"]
    ds = sum(B[j]["d"] for j in succ[i])
    k = len(succ[i])
    return dict(SLK=slack[i], FREE=free[i], LST=LS[i], LFT=LF[i],
                LSTLFT=LS[i]+LF[i], GRPW=-(d+ds), LPT=-d, MIS=-k,
                GRD=-d, GRWC=-1, GCRWC=-(1+k), ROT=-1/d)[rule]

def schedule(rule=None, seed=None):
    rng = random.Random(seed)
    pending, s = set(B), {}
    used = {r: set() for r in ROLES}
    while pending:
        ready = sorted(i for i in pending if set(B[i]["p"]) <= s.keys())
        assert ready
        i = rng.choice(ready) if seed is not None else min(ready, key=lambda j: (priority(j, rule), j))
        v = B[i]
        a = max([s[j][1] for j in v["p"]] or [0])
        d, r = v["d"], v["r"]
        while any(t in used[r] for t in range(a, a+d)):
            a += 1
        s[i] = (a, a+d)
        used[r].update(range(a, a+d))
        pending.remove(i)
    for i, (a,b) in s.items():
        assert b-a == B[i]["d"] and all(s[j][1] <= a for j in B[i]["p"])
    end = max(b for a,b in s.values())
    assert all(sum(B[i]["r"] == r and a <= t < b for i,(a,b) in s.items()) <= 1
               for r in ROLES for t in range(end))
    return end, s

def simulate():
    first = min(dt.date.fromisoformat(x["start"]) for x in H)
    first -= dt.timedelta(days=first.weekday())
    last = max(dt.date.fromisoformat(x["finish"]) for x in H)
    weeks = (last-first).days//7+1
    counts, hours = [0]*weeks, [0.]*weeks
    for x in H:
        a = (dt.date.fromisoformat(x["start"])-first).days
        b = (dt.date.fromisoformat(x["finish"])-first).days
        h = float(x["planned_hours"])
        assert b >= a and h >= 0
        counts[b//7] += 1
        for t in range(a,b+1):
            hours[t//7] += h/(b-a+1)
    estimates = [(float(x["L"]), float(x["M"]), float(x["U"])) for x in A]
    assert all(0 <= l <= m <= u for l,m,u in estimates)
    assert any(counts) and any(hours)
    r1, r2 = random.Random(SEED), random.Random(SEED+1)
    f1, f2 = Counter(), Counter()
    for _ in range(N):
        t = n = 0
        while n < len(A):
            n += r1.choice(counts)
            t += 1
        f1[t] += 1
        target = sum(r2.triangular(l,u,m) for l,m,u in estimates)
        t, h = 0, 0
        while h < target:
            h += r2.choice(hours)
            t += 1
        f2[t] += 1
    return counts, hours, f1, f2

def stat(f):
    c, p, med = 0, None, None
    for i in sorted(f):
        c += f[i]
        if med is None and c >= N*.5:
            med = i
        if p is None and c >= N*.8:
            p = i
    return dict(p80=p, median=med, mean=sum(i*n for i,n in f.items())/N)

def run():
    counts, hours, f1, f2 = simulate()
    candidates, best = [], None
    for name,seed in [(r,None) for r in RULES]+[(f"RANDOM_{i+1:03}",SEED+i) for i in range(600)]:
        d,s = schedule(name if seed is None else None,seed)
        candidates.append((name,d,"Систематическая" if seed is None else "Случайная"))
        if best is None or d < best[1]:
            best = (name,d,s)
    labor = sum(v["d"] for v in B.values())
    result = dict(counts=counts,hours=hours,model1=stat(f1),model2=stat(f2),cpm=CP,best=best[0],duration=best[1],labor=labor,reserve=labor*.25,violations=0)
    return result,f1,f2,candidates,best[2]

if __name__ == "__main__":
    result,f1,f2,candidates,s = run()
    (ROOT/"results.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n", encoding="utf-8")
    write(P4/"monte_carlo.csv", ["week","model1_count","model2_count"], [(i,f1[i],f2[i]) for i in range(1,max(max(f1),max(f2))+1)])
    write(P5/"heuristics.csv", ["method","hours","type"], candidates)
    write(P5/"schedule.csv", ["id","start_hour","end_hour","resource"], [(f"P{i:02}",*s[i],B[i]["r"]) for i in B])
    print(json.dumps(result,ensure_ascii=False,indent=2))
