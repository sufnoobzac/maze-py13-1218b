# Maze solver candidates (u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

## Kept: bidirectional level BFS on padded `bytearray` grid

- **I/O**: read `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` (fallback `/input`, `/output`); split file on `\n\n`; one answer line per maze.
- **Search**: 1-cell `#` border; 4-neighbor moves; expand the smaller frontier each step; `array.array('I')` distances; meet-in-the-middle return `d_s + d_e + 1`.
- **Micro**: module-level `_expand`; adjacent S–E returns `1` without allocating distance arrays.

## Benchmarked and not kept

| Approach | Why dropped |
|----------|-------------|
| Plain BFS from S | RULES reference ~1.75s CPU (10 hidden); slower than bi-BFS ~1.62s. |
| Integer bitboard level BFS | Correct but fails 1.9s cap on long-corridor hidden test (path × area). |
| A* / unidirectional set BFS | RULES timings 3.0s+ on hidden set. |
| Nested `expand` closure per maze | ~same wall time as hoisted `_expand` on `p1-practice`. |

## Local timing (this VM, `python3.13 -P -s main.py`, median of 15 runs)

| Input | Wall median |
|-------|-------------|
| `p1-practice` | ~95 ms |
| `ex2-edges` | ~85 ms (many small mazes) |

## Correctness gate

- `grade-local --driver process` on committed tree (public examples).
- 2500+ random mazes + edge layouts vs deque BFS reference (`/tmp/stress_maze.py`, not in repo).