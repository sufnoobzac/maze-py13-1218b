import os
import array

_WALL = 35
_DOT = 46


class _State:
    __slots__ = (
        "dist_s",
        "dist_e",
        "gen_s",
        "gen_e",
        "g_s",
        "g_e",
        "fs",
        "fe",
        "nxt",
    )

    def __init__(self) -> None:
        self.dist_s = array.array("I")
        self.dist_e = array.array("I")
        self.gen_s = array.array("I")
        self.gen_e = array.array("I")
        self.g_s = 1
        self.g_e = 1
        self.fs: list[int] = []
        self.fe: list[int] = []
        self.nxt: list[int] = []

    def ensure_cells(self, n: int) -> None:
        cur = len(self.dist_s)
        if cur < n:
            z = [0] * (n - cur)
            self.dist_s.extend(z)
            self.dist_e.extend(z)
            self.gen_s.extend(z)
            self.gen_e.extend(z)

    def bump(self) -> None:
        self.g_s += 1
        self.g_e += 1
        if self.g_s == 0:
            n = len(self.gen_s)
            self.gen_s = array.array("I", [0]) * n
            self.gen_e = array.array("I", [0]) * n
            self.g_s = 1
            self.g_e = 1


_state = _State()


def _expand(
    cur: list[int],
    dist_me: array.array,
    gen_me: array.array,
    gen_other: array.array,
    dist_other: array.array,
    g_me: int,
    g_other: int,
    nxt: list[int],
    g,
    w: int,
) -> int | None:
    wall = _WALL
    append = nxt.append
    for u in cur:
        du = dist_me[u]
        step = du + 1
        v = u - w
        if g[v] != wall:
            if gen_other[v] == g_other:
                return du + dist_other[v] + 1
            if gen_me[v] != g_me:
                gen_me[v] = g_me
                dist_me[v] = step
                append(v)
        v = u + w
        if g[v] != wall:
            if gen_other[v] == g_other:
                return du + dist_other[v] + 1
            if gen_me[v] != g_me:
                gen_me[v] = g_me
                dist_me[v] = step
                append(v)
        v = u - 1
        if g[v] != wall:
            if gen_other[v] == g_other:
                return du + dist_other[v] + 1
            if gen_me[v] != g_me:
                gen_me[v] = g_me
                dist_me[v] = step
                append(v)
        v = u + 1
        if g[v] != wall:
            if gen_other[v] == g_other:
                return du + dist_other[v] + 1
            if gen_me[v] != g_me:
                gen_me[v] = g_me
                dist_me[v] = step
                append(v)
    return None


def io_paths() -> tuple[str, str]:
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
    st = _state
    st.ensure_cells(n_cells)
    st.bump()
    g_s = st.g_s
    g_e = st.g_e

    grid = bytearray(b"#" * n_cells)
    wall = _WALL
    dot = _DOT
    start = end = 0
    for r, row in enumerate(lines):
        base = (r + 1) * w + 1
        for c in range(c_count):
            ch = row[c]
            if ch == wall:
                continue
            idx = base + c
            grid[idx] = dot
            if ch == 83:
                start = idx
            elif ch == 69:
                end = idx

    if start == end - 1 or start == end + 1 or start == end - w or start == end + w:
        return 1

    dist_s = st.dist_s
    dist_e = st.dist_e
    gen_s = st.gen_s
    gen_e = st.gen_e

    dist_s[start] = 0
    dist_e[end] = 0
    gen_s[start] = g_s
    gen_e[end] = g_e

    fs = st.fs
    fe = st.fe
    nxt = st.nxt
    fs.clear()
    fe.clear()
    fs.append(start)
    fe.append(end)
    g = grid

    while fs and fe:
        if len(fs) <= len(fe):
            nxt.clear()
            hit = _expand(fs, dist_s, gen_s, gen_e, dist_e, g_s, g_e, nxt, g, w)
            if hit is not None:
                return hit
            fs, nxt = nxt, fs
        else:
            nxt.clear()
            hit = _expand(fe, dist_e, gen_e, gen_s, dist_s, g_e, g_s, nxt, g, w)
            if hit is not None:
                return hit
            fe, nxt = nxt, fe
    return -1


def main() -> None:
    in_path, out_dir = io_paths()
    with open(in_path, "rb") as f:
        data = f.read()
    out_name = os.path.basename(in_path)[:-3] + ".out"
    out_path = os.path.join(out_dir, out_name)
    parts = data.split(b"\n\n")
    answers: list[str] = []
    append = answers.append
    solve_one = solve
    for part in parts:
        if not part:
            continue
        if part[-1] == 10:
            part = part[:-1]
        append(str(solve_one(part.split(b"\n"))))
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write("\n".join(answers).encode())


if __name__ == "__main__":
    main()