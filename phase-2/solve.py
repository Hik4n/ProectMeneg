from itertools import product

hours = [5,7,6,6,7,5,6,6]
prefs = [[5,3,3,3],[5,3,3,3],[3,5,3,3],[3,5,3,3],[3,3,5,3],[3,3,5,3],[3,3,3,5],[3,3,3,5]]
best = None
valid = 0
for assignment in product(range(4), repeat=len(hours)):
    loads = [sum(h for h, a in zip(hours, assignment) if a == j) for j in range(4)]
    if not all(10 <= h <= 14 for h in loads):
        continue
    valid += 1
    score = sum(prefs[i][j] for i,j in enumerate(assignment))
    key = (score, -(max(loads)-min(loads)))
    if best is None or key > best[0]:
        best = (key, assignment, loads)
assert best[0] == (40, 0)
print('Feasible:', valid)
print('Score:', best[0][0])
for j in range(4):
    print('E', j+1, [f'T{i+1:02}' for i,a in enumerate(best[1]) if a==j], best[2][j])
