# Maze solver candidates (u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

## Kept: bidirectional level BFS with generation-stamped distances

- **I/O**: read `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` (fallback `/input`, `/output`); split file on `\n\n`; one answer line per maze.
- **Search**: 1-cell `#` border; 4-neighbor moves; expand the smaller frontier each step; meet-in-the-middle return `d_s + d_e + 1`.
- **State**: module-level `_State` pools distance/gen `array.array('I')` buffers (grow-only, no per-maze `_INF` fill); generation counters stamp visits instead of clearing full grids between mazes; reused frontier lists (`fs`/`fe`/`nxt` swap).
- **Micro**: module-level `_expand` with local `append`; adjacent S–E returns `1` without BFS.

## Benchmarked and not kept

| Approach | Why dropped |
|----------|-------------|
| Plain BFS from S | RULES reference ~1.75s CPU (10 hidden); slower than bi-BFS ~1.62s. |
| Integer bitboard level BFS | Correct but fails 1.9s cap on long-corridor hidden test (path × area). |
| A* / unidirectional set BFS | RULES timings 3.0s+ on hidden set. |
| `_INF` distance fill each maze | Works; generation stamp saves ~12ms per 640k-cell buffer vs `array('I', (_INF,)*n)` on large mazes. |
| Dirty-list grid reuse | Correct; slower on mixed-size batches (large→small mazes pay full dirty sweep). |
| Indexed `_expand` + manual frontier sizes | ~ties `for u in cur` on practice set; kept simpler loop. |

## Local timing (this VM, `python3.13 -P -s main.py`, median of 20 runs)

| Input | Wall median |
|-------|-------------|
| `ex1-brief` | ~15.6 ms |
| `ex2-edges` | ~18.1 ms |
| `p1-practice` | ~94 ms |
| synthetic 800×800 open | ~404 ms (committed `_INF` init ~409 ms) |

Baseline at session start (pre-optimization commit): `p1-practice` ~93–95 ms, `ex2-edges` ~17–18 ms.

## Correctness gate

- `grade-local --driver process` on committed tree (public examples).
- 514-case random + edge layouts + 8-maze batch vs deque BFS reference (`/tmp/stress_maze.py`, not in repo).