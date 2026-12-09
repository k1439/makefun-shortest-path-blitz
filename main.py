# Shortest path solver: one Dijkstra run per distinct query source,
# stopping as soon as every target of that source is settled.
# Reads the single case file from the input directory and writes the
# answers to the output directory. Standard library only.
import os
import sys
from heapq import heappop, heappush

INF = 10 ** 18


def solve(in_path, out_path):
    with open(in_path, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    if not nums:
        with open(out_path, "w") as fh:
            fh.write("")
        return
    it = iter(nums)
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source; within a source, group by target so a
    # repeated (source, target) pair is answered once.
    by_source = {}
    for idx in range(q):
        s = next(it)
        t = next(it)
        by_source.setdefault(s, {}).setdefault(t, []).append(idx)

    ans = [-1] * q
    dist = [INF] * n
    touched = []

    for s, targets in by_source.items():
        pending = {}
        for t, idxs in targets.items():
            if t == s:
                for idx in idxs:
                    ans[idx] = 0
            else:
                pending[t] = idxs
        if not pending:
            continue
        remaining = len(pending)
        dist[s] = 0
        touched.append(s)
        heap = [(0, s)]
        push = heappush
        pop = heappop
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            idxs = pending.pop(u, None)
            if idxs is not None:
                for idx in idxs:
                    ans[idx] = d
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for node in touched:
            dist[node] = INF
        touched.clear()

    with open(out_path, "w") as fh:
        fh.write("\n".join(map(str, ans)))
        if q:
            fh.write("\n")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(sys.argv) >= 3:
        in_path, out_path = sys.argv[1], sys.argv[2]
    else:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
        names.sort()
        case = names[0]
        in_path = os.path.join(in_dir, case)
        out_path = os.path.join(out_dir, case[:-3] + ".out")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    solve(in_path, out_path)


if __name__ == "__main__":
    main()
