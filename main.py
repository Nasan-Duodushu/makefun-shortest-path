#!/usr/bin/env python3
"""Shortest Path Blitz: fastest single-source shortest path solver.

Reads one case from /input/<id>.in (the only file in /input) and writes its
answers to /output/<id>.out. Input: N M Q, then M directed edges u v w
(non-negative integer weights), then Q queries s t. One output line per
query: the exact minimum total weight from s to t, or -1 when unreachable.

Method: group the queries by source and run one Dijkstra per distinct
source, stopping as soon as every target of that source is settled.
Python 3.13, standard library only, deterministic.
"""

import os
import sys
from heapq import heappop, heappush

INF = 10 ** 30


def solve_one(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u, v, w = nums[idx], nums[idx + 1], nums[idx + 2]
        idx += 3
        adj[u].append((v, w))
    queries = []
    for _ in range(q):
        s, t = nums[idx], nums[idx + 1]
        idx += 2
        queries.append((s, t))

    by_source = {}
    for qi, (s, t) in enumerate(queries):
        by_source.setdefault(s, []).append((qi, t))
    answers = [-1] * q

    for s, qlist in by_source.items():
        targets = {}
        for qi, t in qlist:
            targets.setdefault(t, []).append(qi)
        if len(targets) == 1 and s in targets:
            for qi in targets[s]:
                answers[qi] = 0
            continue
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        settled = bytearray(n)
        remaining = set(targets)
        if s in remaining:
            remaining.discard(s)
            for qi in targets[s]:
                answers[qi] = 0
        while heap and remaining:
            d, u = heappop(heap)
            if d != dist[u] or settled[u]:
                continue
            settled[u] = 1
            if u in remaining:
                remaining.discard(u)
                for qi in targets[u]:
                    answers[qi] = d
                if not remaining:
                    break
            nd_base = d
            for v, w in adj[u]:
                nd = nd_base + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
    return "\n".join(str(a) for a in answers) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    if len(names) != 1:
        raise SystemExit(f"expected exactly one .in file in {in_dir}, got {names}")
    name = names[0]
    case_id = name[:-3]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    out = solve_one(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w", encoding="utf-8") as f:
        f.write(out)


if __name__ == "__main__":
    main()
