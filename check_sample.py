# Local checks for the shortest-path entry: public examples, random
# cases against a plain reference Dijkstra, hand-made edge cases, and
# a worst-case-size benchmark. Run from the entry directory.
import os
import random
import subprocess
import sys
import tempfile
import time
from heapq import heappop, heappush

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.expanduser(
    "~/workspace/make-fun/shortest-path-blitz/kit/"
    "u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6-kit"
)
MAIN = os.path.join(HERE, "main.py")


def run_solver(in_text, case="case"):
    with tempfile.TemporaryDirectory() as tmp:
        in_dir = os.path.join(tmp, "in")
        out_dir = os.path.join(tmp, "out")
        os.makedirs(in_dir)
        with open(os.path.join(in_dir, case + ".in"), "w") as fh:
            fh.write(in_text)
        env = dict(os.environ)
        env["MAKEFUN_INPUT_DIR"] = in_dir
        env["MAKEFUN_OUTPUT_DIR"] = out_dir
        t0 = time.perf_counter()
        proc = subprocess.run(
            [sys.executable, MAIN], env=env, capture_output=True, text=True
        )
        dt = time.perf_counter() - t0
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr)
        with open(os.path.join(out_dir, case + ".out")) as fh:
            return fh.read(), dt


def reference(n, edges, queries):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
    out = []
    for s, t in queries:
        dist = [10 ** 18] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if u == t:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        out.append(str(dist[t] if dist[t] < 10 ** 18 else -1))
    return "\n".join(out) + "\n"


def case_text(n, edges, queries):
    lines = [f"{n} {len(edges)} {len(queries)}"]
    lines += [f"{u} {v} {w}" for u, v, w in edges]
    lines += [f"{s} {t}" for s, t in queries]
    return "\n".join(lines) + "\n"


def main():
    # 1. Public examples from the kit.
    for case in ("ex1-brief", "ex2-edges", "ex3-single", "p1-practice"):
        in_path = os.path.join(KIT, "examples", "input", case + ".in")
        ref_path = os.path.join(KIT, "examples", "reference", case + ".out")
        with open(in_path) as fh:
            got, dt = run_solver(fh.read(), case)
        with open(ref_path) as fh:
            want = fh.read()
        assert got == want, f"{case}: mismatch"
        print(f"example {case}: PASS ({dt:.3f}s)")

    # 2. Random cases vs the plain reference, incl. zero weights,
    # self-loops, parallel edges, huge weights, unreachable targets.
    rng = random.Random(20261209)
    total = 0
    for trial in range(300):
        n = rng.randint(1, 60)
        m = rng.randint(0, 200)
        edges = [
            (
                rng.randrange(n),
                rng.randrange(n),
                rng.choice([0, 0, 1, 2, 7, 10 ** 9, 10 ** 12]),
            )
            for _ in range(m)
        ]
        q = rng.randint(1, 40)
        queries = [(rng.randrange(n), rng.randrange(n)) for _ in range(q)]
        got, _ = run_solver(case_text(n, edges, queries))
        want = reference(n, edges, queries)
        assert got == want, f"random trial {trial}: mismatch"
        total += 1
    print(f"random cases: {total}/300 match reference")

    # 3. Hand-made edge cases.
    edge_cases = [
        # single node, s == t, no edges
        (1, [], [(0, 0)], "0\n"),
        # s == t with a self-loop: answer must be 0, not the loop
        (1, [(0, 0, 5)], [(0, 0)], "0\n"),
        # one-way edge only
        (2, [(0, 1, 3)], [(1, 0), (0, 1)], "-1\n3\n"),
        # parallel edges, lightest last
        (2, [(0, 1, 9), (0, 1, 4), (0, 1, 7)], [(0, 1)], "4\n"),
        # zero-weight cycle
        (3, [(0, 1, 0), (1, 0, 0), (1, 2, 5)], [(0, 2)], "5\n"),
        # longer path lighter than the short one
        (3, [(0, 2, 10), (0, 1, 1), (1, 2, 1)], [(0, 2)], "2\n"),
        # answer above 2^53: chain of 10^12 weights
        (4, [(0, 1, 10 ** 12), (1, 2, 10 ** 12), (2, 3, 10 ** 12)],
         [(0, 3)], "3000000000000\n"),
        # huge single weight 2*10^13
        (2, [(0, 1, 2 * 10 ** 13)], [(0, 1)], "20000000000000\n"),
        # no edges at all
        (5, [], [(0, 0), (0, 4), (3, 3)], "0\n-1\n0\n"),
        # repeated queries
        (2, [(0, 1, 6)], [(0, 1), (0, 1), (1, 1)], "6\n6\n0\n"),
    ]
    for i, (n, edges, queries, want) in enumerate(edge_cases):
        got, _ = run_solver(case_text(n, edges, queries))
        assert got == want, f"edge case {i}: got {got!r} want {want!r}"
    print(f"edge cases: {len(edge_cases)}/{len(edge_cases)} PASS")

    # 4. Benchmark: worst-case size per the rules (25k nodes, 60k
    # edges, 50k queries) from 3 sources, plus a many-sources case.
    rng = random.Random(7)
    n, m, q = 25000, 60000, 50000
    edges = [(rng.randrange(n), rng.randrange(n), rng.randint(0, 10 ** 9))
             for _ in range(m)]
    sources = [0, 1, 2]
    queries = [(rng.choice(sources), rng.randrange(n)) for _ in range(q)]
    got, dt = run_solver(case_text(n, edges, queries))
    print(f"benchmark 25k/60k/50k, 3 sources: {dt:.3f}s "
          f"(hidden cap 1.65s)")
    # Spot-check the benchmark answers against the reference on a
    # sample of its queries.
    want = reference(n, edges, queries[:200])
    assert got.splitlines()[:200] == want.splitlines()
    print("benchmark spot-check (first 200 queries): PASS")

    n2, m2 = 200, 4000
    edges2 = [(rng.randrange(n2), rng.randrange(n2), rng.randint(0, 1000))
              for _ in range(m2)]
    queries2 = [(rng.randrange(n2), rng.randrange(n2)) for _ in range(1054)]
    got2, dt2 = run_solver(case_text(n2, edges2, queries2))
    want2 = reference(n2, edges2, queries2)
    assert got2 == want2
    print(f"benchmark many sources (200 nodes, 1054 queries, "
          f"~200 sources): {dt2:.3f}s PASS")

    # 5. Zero-weight-heavy ties case.
    n3, m3 = 12345, 35249
    edges3 = [(rng.randrange(n3), rng.randrange(n3), rng.choice([0, 1, 2]))
              for _ in range(m3)]
    queries3 = [(rng.randrange(3), rng.randrange(n3)) for _ in range(2000)]
    got3, dt3 = run_solver(case_text(n3, edges3, queries3))
    print(f"benchmark zero-weight ties (12k nodes, 35k edges, "
          f"2000 queries): {dt3:.3f}s")


if __name__ == "__main__":
    main()
