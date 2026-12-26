"""Exact integer realization of the sign table and two layer constructions."""
from itertools import combinations
from collections import Counter


def area(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def signs(P):
    positive = {"aaa", "aba", "abb", "bab"}
    for i, j, k in combinations(range(len(P)), 3):
        word = "".join("ab"[v % 2] for v in (i, j, k))
        if area(P[i], P[j], P[k]) * (1 if word in positive else -1) <= 0:
            return False
    return True


def add_pair(P):
    a, b = P[-2:]
    dx, dy = b[0]-a[0], b[1]-a[1]
    for t in range(2, 1024):
        s = 1 << t
        # A' = A - (B-A)/s + rotate_ccw_90(B-A)/s^2.
        # B' = B + (A + A' - 2B)/s. Clear all denominators.
        A = (s*s*a[0]-s*dx-dy, s*s*a[1]-s*dy+dx)
        B = tuple((s-2)*s*s*b[j]+s*s*a[j]+A[j] for j in (0,1))
        Q = [(s**3*x, s**3*y) for x,y in P] + [(s*A[0], s*A[1]), B]
        if signs(Q):
            return Q
    raise AssertionError("no placement found")


def verify(P, rows, bound):
    total = Counter()
    for row in rows:
        used, edges = set(), []
        assert 1 <= len(row) <= bound
        for c, leaves in row.items():
            assert c not in leaves and used.isdisjoint([c]+leaves)
            used.update([c]+leaves)
            edges.extend((c,v) for v in leaves)
        for (a,b),(c,d) in combinations(edges,2):
            if a == c:
                continue
            A,B,C,D = [P[v] for v in (a,b,c,d)]
            assert area(A,B,C)*area(A,B,D)>0 or area(C,D,A)*area(C,D,B)>0
        total.update(tuple(sorted(e)) for e in edges)
    assert total == Counter(combinations(range(len(P)), 2))


P = [(0,0), (4,0), (0,4), (1,1)]
for t in range(2, 10):
    if t > 2:
        P = add_pair(P)
    assert signs(P)
    # Choose the layer and center for each pair of vertices.
    for n in (2*t, 2*t-1):
        if n < 5 or (n % 2 == 0 and n <= 8):
            continue
        rows = [{} for _ in range(t+2 if n % 2 == 0 else t+1)]
        for x,y in combinations(range(n),2):
            i,j = x//2+1, y//2+1
            if i == j:
                r,c,v = i,x,y
            elif (x+y)%2:
                r,c,v = i-1,x,y
            else:
                r,c,v = j + x%2,y,x
            rows[r].setdefault(c,[]).append(v)
        verify(P[:n],rows,4)
    rows = [{} for _ in range(t+1)]
    for x,y in combinations(range(2*t),2):
        if x//2 == y//2:
            r,c,v = t,x,y
        elif (x+y)%2:
            r,c,v = y//2,y,x
        else:
            r,c,v = x//2,x,y
        rows[r].setdefault(c,[]).append(v)
    verify(P,rows,max(t,4))
print("Integer placements through 18 vertices. Both constructions pass in their stated ranges.")
