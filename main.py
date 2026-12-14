#!/usr/bin/env python3
"""64 Maze Blitz: fastest minimum-steps maze solver.

Reads the single input file in /input (<id>.in), writes /output/<id>.out
with one line per maze: the minimum 4-directional steps from S to E, or
-1 when E is unreachable. Python 3.13 standard library only, no network.

Local testing overrides: argv[1] = input file (or directory), argv[2] =
output file (or directory); MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR are
also honoured. With no overrides the defaults are /input and /output.
"""
import os
import sys


def solve(data):
    """Return the list of answers for the whole input bytes.

    Speed notes (benchmarked against deque BFS and bidirectional BFS,
    which lost on open and corridor mazes): the input is split once in
    C; each maze is copied into a flat bytearray padded with a wall
    border, so neighbours are plain +/-1 and +/-width index arithmetic
    with no bounds or modulo checks; visited cells are marked by
    overwriting them with '#', so there is no distance array; BFS runs
    level by level over two lists with the four neighbours unrolled.
    """
    tokens = data.split()
    if not tokens:
        return []
    answers = []
    append_answer = answers.append
    pos = 1
    for _ in range(int(tokens[0])):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        width = cols + 2
        wall_row = b"#" * width
        grid = bytearray(wall_row)
        if len(tokens[pos]) == cols:
            for row in tokens[pos:pos + rows]:
                grid.append(35)  # '#'
                grid += row
                grid.append(35)
            pos += rows
        else:
            # Fallback for space-separated cells (not in the spec, but
            # free to support: one length check per maze).
            cells = tokens[pos:pos + rows * cols]
            pos += rows * cols
            for r in range(rows):
                grid.append(35)
                grid += b"".join(cells[r * cols:(r + 1) * cols])
                grid.append(35)
        grid += wall_row

        start = grid.find(83)  # 'S'
        goal = grid.find(69)   # 'E'
        grid[start] = 35
        frontier = [start]
        dist = 0
        answer = -1
        while frontier:
            dist += 1
            nxt = []
            append = nxt.append
            for cell in frontier:
                nb = cell - 1
                if grid[nb] != 35:
                    if nb == goal:
                        answer = dist
                        frontier = ()
                        break
                    grid[nb] = 35
                    append(nb)
                nb = cell + 1
                if grid[nb] != 35:
                    if nb == goal:
                        answer = dist
                        frontier = ()
                        break
                    grid[nb] = 35
                    append(nb)
                nb = cell - width
                if grid[nb] != 35:
                    if nb == goal:
                        answer = dist
                        frontier = ()
                        break
                    grid[nb] = 35
                    append(nb)
                nb = cell + width
                if grid[nb] != 35:
                    if nb == goal:
                        answer = dist
                        frontier = ()
                        break
                    grid[nb] = 35
                    append(nb)
            else:
                frontier = nxt
        append_answer(answer)
    return answers


def main(argv):
    in_path = argv[1] if len(argv) > 1 else os.environ.get(
        "MAKEFUN_INPUT_DIR", "/input")
    if os.path.isdir(in_path):
        names = sorted(os.listdir(in_path))
        in_names = [n for n in names if n.endswith(".in")] or names
        in_file = os.path.join(in_path, in_names[0])
    else:
        in_file = in_path
    with open(in_file, "rb") as fh:
        answers = solve(fh.read())

    out_path = argv[2] if len(argv) > 2 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output")
    if out_path.endswith(".out"):
        out_file = out_path
    else:
        base = os.path.splitext(os.path.basename(in_file))[0]
        out_file = os.path.join(out_path, base + ".out")
    os.makedirs(os.path.dirname(out_file) or ".", exist_ok=True)
    with open(out_file, "w") as fh:
        fh.write("\n".join(map(str, answers)))
        if answers:
            fh.write("\n")


if __name__ == "__main__":
    main(sys.argv)
