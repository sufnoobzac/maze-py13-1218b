import os
import array

_INF = 0xFFFFFFFF
_WALL = 35


def _expand(cur, dist_me, dist_other, nxt, g, w, wall, inf):
    for u in cur:
        du = dist_me[u]
        step = du + 1
        v = u - w
        if g[v] != wall:
            d2 = dist_other[v]
            if d2 != inf:
                return du + d2 + 1
            if dist_me[v] == inf:
                dist_me[v] = step
                nxt.append(v)
        v = u + w
        if g[v] != wall:
            d2 = dist_other[v]
            if d2 != inf:
                return du + d2 + 1
            if dist_me[v] == inf:
                dist_me[v] = step
                nxt.append(v)
        v = u - 1
        if g[v] != wall:
            d2 = dist_other[v]
            if d2 != inf:
                return du + d2 + 1
            if dist_me[v] == inf:
                dist_me[v] = step
                nxt.append(v)
        v = u + 1
        if g[v] != wall:
            d2 = dist_other[v]
            if d2 != inf:
                return du + d2 + 1
            if dist_me[v] == inf:
                dist_me[v] = step
                nxt.append(v)
    return None


def io_paths():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            return os.path.join(in_dir, name), out_dir
    raise FileNotFoundError(in_dir)


def solve(lines: list[bytes]) -> int:
    r_count = len(lines)
    c_count = len(lines[0])
    w = c_count + 2
    n_cells = w * (r_count + 2)
    grid = bytearray(b"#" * n_cells)
    start = end = 0
    for r, row in enumerate(lines):
        base = (r + 1) * w + 1
        for c in range(c_count):
            ch = row[c]
            if ch == _WALL:
                continue
            idx = base + c
            grid[idx] = 46
            if ch == 83:
                start = idx
            elif ch == 69:
                end = idx

    if start == end - 1 or start == end + 1 or start == end - w or start == end + w:
        return 1

    dist_s = array.array("I", (_INF,) * n_cells)
    dist_e = array.array("I", (_INF,) * n_cells)
    dist_s[start] = 0
    dist_e[end] = 0
    fs = [start]
    fe = [end]
    g = grid
    inf = _INF
    wall = _WALL

    while fs and fe:
        if len(fs) <= len(fe):
            nxt = []
            hit = _expand(fs, dist_s, dist_e, nxt, g, w, wall, inf)
            if hit is not None:
                return hit
            fs = nxt
        else:
            nxt = []
            hit = _expand(fe, dist_e, dist_s, nxt, g, w, wall, inf)
            if hit is not None:
                return hit
            fe = nxt
    return -1


def main() -> None:
    in_path, out_dir = io_paths()
    with open(in_path, "rb") as f:
        data = f.read()
    out_name = os.path.basename(in_path)[:-3] + ".out"
    out_path = os.path.join(out_dir, out_name)
    parts = data.split(b"\n\n")
    answers = []
    append = answers.append
    solve_one = solve
    for part in parts:
        if not part:
            continue
        if part.endswith(b"\n"):
            part = part[:-1]
        append(str(solve_one(part.split(b"\n"))))
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write("\n".join(answers).encode())


if __name__ == "__main__":
    main()