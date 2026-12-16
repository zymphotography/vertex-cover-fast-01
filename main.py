import sys, os
sys.setrecursionlimit(20000)

def cover_size(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    best = [n]

    def matching_bound(alive):
        used = 0
        cnt = 0
        m = alive
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            nb = adj[v] & alive & ~used
            if nb:
                u = (nb & -nb).bit_length() - 1
                used |= (1 << v) | (1 << u)
                cnt += 1
                m &= ~(1 << u)
        return cnt

    def search(alive, chosen):
        # strip isolated vertices
        while True:
            iso = 0
            m = alive
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                if adj[v] & alive == 0:
                    iso |= lsb
            if not iso:
                break
            alive &= ~iso
        if not alive:
            if chosen < best[0]:
                best[0] = chosen
            return
        if chosen + matching_bound(alive) >= best[0]:
            return
        # degree-1 reduction: take the neighbour
        m = alive
        leaf_nb = -1
        pick = -1
        pick_deg = -1
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            deg = bin(adj[v] & alive).count("1")
            if deg == 1:
                leaf_nb = (adj[v] & alive).bit_length() - 1
                break
            if deg > pick_deg:
                pick_deg = deg
                pick = v
        if leaf_nb >= 0:
            search(alive & ~(1 << leaf_nb), chosen + 1)
            return
        v = pick
        # branch: take v, or take all its neighbours
        search(alive & ~(1 << v), chosen + 1)
        nb = adj[v] & alive
        search(alive & ~nb & ~(1 << v), chosen + bin(nb).count("1"))

    search((1 << n) - 1, 0)
    return best[0]

def solve(text):
    it = iter(text.split())
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it)); m = int(next(it))
        edges = [(int(next(it)), int(next(it))) for _ in range(m)]
        out.append(str(cover_size(n, edges)))
    return "\n".join(out) + "\n"

if os.path.isdir("/input") and os.listdir("/input"):
    os.makedirs("/output", exist_ok=True)
    for f in os.listdir("/input"):
        if f.endswith(".in"):
            with open("/input/" + f) as fh:
                result = solve(fh.read())
            with open("/output/" + f[:-3] + ".out", "w") as fh:
                fh.write(result)
else:
    sys.stdout.write(solve(sys.stdin.read()))
