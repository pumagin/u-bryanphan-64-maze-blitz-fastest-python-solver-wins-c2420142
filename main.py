import os

# Distance-list sentinels (one flat list per search side, padded grid layout):
#   255 = open cell, not yet visited by this side
#   254 = wall ('#', including the padding border)
#   >=256 = visited, holding (true distance + 256); distances can exceed 254,
#           so they are stored offset and un-offset on meeting (bv - 256).
_TAB = bytes([255] * 35 + [254] + [255] * 220)
_OFF = 256


def solve(g, w):
    """Shortest S->E steps in one padded maze grid (bytearray g, width w).

    Bidirectional BFS, strictly one layer per side per round (A from S, then
    B from E). When a layer's expansion first meets the other side, the
    minimum meeting length over that whole layer is the shortest path: any
    meeting found in an earlier layer would already be that short, and any
    meeting found later is no shorter. Unreachable -> -1.
    Hot loop: distances are stored offset by 256 (OFF) so the wall/unvisited
    sentinels stay single list-index tests; OFF, ndo and ndm are bound once
    per layer so no global lookup or repeated arithmetic happens per cell.
    """
    da = list(g.translate(_TAB))
    db = da.copy()
    OFF = _OFF
    s = g.find(b"S")
    e = g.find(b"E")
    da[s] = OFF
    db[e] = OFF
    fa = [s]
    fb = [e]
    d = 0
    while fa and fb:
        nd = d + 1
        ndo = nd + OFF
        ndm = nd - OFF
        # --- expand one layer from S ---
        best = -1
        nxt = []
        ap = nxt.append
        for u in fa:
            v = u - 1
            if da[v] == 255:
                bv = db[v]
                if bv >= OFF:
                    m = ndm + bv
                    if best < 0 or m < best:
                        best = m
                else:
                    da[v] = ndo
                    ap(v)
            v = u + 1
            if da[v] == 255:
                bv = db[v]
                if bv >= OFF:
                    m = ndm + bv
                    if best < 0 or m < best:
                        best = m
                else:
                    da[v] = ndo
                    ap(v)
            v = u - w
            if da[v] == 255:
                bv = db[v]
                if bv >= OFF:
                    m = ndm + bv
                    if best < 0 or m < best:
                        best = m
                else:
                    da[v] = ndo
                    ap(v)
            v = u + w
            if da[v] == 255:
                bv = db[v]
                if bv >= OFF:
                    m = ndm + bv
                    if best < 0 or m < best:
                        best = m
                else:
                    da[v] = ndo
                    ap(v)
        if best >= 0:
            return best
        fa = nxt
        if not fa:
            return -1
        # --- expand one layer from E ---
        best = -1
        nxt = []
        ap = nxt.append
        for u in fb:
            v = u - 1
            if db[v] == 255:
                av = da[v]
                if av >= OFF:
                    m = ndm + av
                    if best < 0 or m < best:
                        best = m
                else:
                    db[v] = ndo
                    ap(v)
            v = u + 1
            if db[v] == 255:
                av = da[v]
                if av >= OFF:
                    m = ndm + av
                    if best < 0 or m < best:
                        best = m
                else:
                    db[v] = ndo
                    ap(v)
            v = u - w
            if db[v] == 255:
                av = da[v]
                if av >= OFF:
                    m = ndm + av
                    if best < 0 or m < best:
                        best = m
                else:
                    db[v] = ndo
                    ap(v)
            v = u + w
            if db[v] == 255:
                av = da[v]
                if av >= OFF:
                    m = ndm + av
                    if best < 0 or m < best:
                        best = m
                else:
                    db[v] = ndo
                    ap(v)
        if best >= 0:
            return best
        fb = nxt
        if not fb:
            return -1
        d += 1
    return -1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    if not os.path.isabs(in_dir):
        in_dir = os.path.join(here, in_dir)
    out_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_env:
        out_dir = out_env if os.path.isabs(out_env) else os.path.join(here, out_env)
    else:
        out_dir = os.path.join(here, "out")
    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    t = int(lines[0])
    pos = 1
    answers = []
    for _ in range(t):
        parts = lines[pos].split()
        r = int(parts[0])
        c = int(parts[1])
        pos += 1
        w = c + 2
        g = bytearray(b"#" * ((r + 2) * w))
        base = w + 1
        for i in range(r):
            row = lines[pos + i]
            g[base + i * w:base + i * w + c] = row
        pos += r
        answers.append(solve(g, w))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, in_name[:-3] + ".out"), "wb") as f:
        f.write("\n".join(str(a) for a in answers).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
