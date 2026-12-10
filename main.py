import os
import sys
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # ---- build CSR adjacency ----
    deg = [0] * n
    ebase = 3
    eend = ebase + 3 * m
    for i in range(ebase, eend, 3):
        deg[nums[i]] += 1
    start = [0] * (n + 1)
    run = 0
    for i in range(n):
        start[i] = run
        run += deg[i]
    start[n] = run
    to = [0] * m
    wt = [0] * m
    pos = start[:n]
    for i in range(ebase, eend, 3):
        u = nums[i]
        p = pos[u]
        to[p] = nums[i + 1]
        wt[p] = nums[i + 2]
        pos[u] = p + 1

    # ---- group queries by source ----
    qbase = eend
    bysrc = {}
    for qi in range(q):
        j = qbase + 2 * qi
        src = nums[j]
        tgt = nums[j + 1]
        lst = bysrc.get(src)
        if lst is None:
            bysrc[src] = [tgt, qi]
        else:
            lst.append(tgt)
            lst.append(qi)

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    cur = 0
    push = heappush
    pop = heappop

    for src, lst in bysrc.items():
        targets = set()
        for k in range(0, len(lst), 2):
            t = lst[k]
            if t == src:
                ans[lst[k + 1]] = 0
            else:
                targets.add(t)
        if not targets:
            continue
        cur += 1
        seen[src] = cur
        dist[src] = 0
        heap = [(0, src)]
        remaining = len(targets)
        while heap:
            d, u = pop(heap)
            if seen[u] != cur or d != dist[u]:
                continue
            if u in targets:
                remaining -= 1
                if remaining == 0:
                    break
            du = d
            for ei in range(start[u], start[u + 1]):
                v = to[ei]
                nd = du + wt[ei]
                if seen[v] != cur:
                    seen[v] = cur
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        for k in range(0, len(lst), 2):
            t = lst[k]
            if t != src and seen[t] == cur:
                ans[lst[k + 1]] = dist[t]

    return ("\n".join(map(str, ans)) + "\n").encode()


def main():
    argv = sys.argv
    if len(argv) > 1:
        with open(argv[1], "rb") as f:
            data = f.read()
        out = solve(data)
        if len(argv) > 2:
            with open(argv[2], "wb") as f:
                f.write(out)
        else:
            sys.stdout.buffer.write(out)
        return
    try:
        files = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        files = []
    if files:
        name = files[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        out = solve(data)
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", name[:-3] + ".out"), "wb") as f:
            f.write(out)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
