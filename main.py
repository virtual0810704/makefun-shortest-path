"""Shortest Path Blitz: one Dijkstra per source, stopping when its targets settle."""
import os
import sys
from heapq import heappop, heappush


def solve(data):
    it = iter(map(int, data.split()))
    n = next(it); m = next(it); q = next(it)
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it); v = next(it); w = next(it)
        adj[u].append((v, w))
    groups = {}
    for i in range(q):
        s = next(it); t = next(it)
        groups.setdefault(s, []).append((t, i))
    ans = [0] * q
    dist = [-1] * n
    mark = bytearray(n)
    for s, qs in groups.items():
        remaining = 0
        for t, _ in qs:
            if not mark[t]:
                mark[t] = 1
                remaining += 1
        touched = [s]
        dist[s] = 0
        heap = [] if remaining == 1 and mark[s] else [(0, s)]
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if mark[u]:
                mark[u] = 0
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                dv = dist[v]
                if dv < 0 or nd < dv:
                    if dv < 0:
                        touched.append(v)
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for t, i in qs:
            ans[i] = dist[t]
            mark[t] = 0
        for u in touched:
            dist[u] = -1
    return "\n".join(map(str, ans)) + "\n"


def main():
    try:
        names = [e.name for e in os.scandir("/input") if e.name.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
