"""64-Maze Blitz solver: shortest path (4-directional BFS) for a batch of mazes.

Reads the single batch file in /input (<id>.in) and writes one answer line
per maze to /output/<id>.out: the minimum number of steps from 'S' to 'E',
or -1 when 'E' is unreachable. Standard input/output are never used.

Speed notes: each maze is copied once into a flat bytearray padded with a
one-cell wall border, so neighbour checks need no bounds tests. BFS runs
layer by layer over integer cell indices; visited cells are marked by
writing a wall into the grid copy, so each cell costs one byte test.
"""

import os

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')


def bfs(grid, start, goal, width):
    """Shortest 4-directional distance from start to goal, or -1."""
    grid[start] = WALL
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for u in frontier:
            v = u - 1
            if grid[v] != WALL:
                if v == goal:
                    return dist
                grid[v] = WALL
                append(v)
            v = u + 1
            if grid[v] != WALL:
                if v == goal:
                    return dist
                grid[v] = WALL
                append(v)
            v = u - width
            if grid[v] != WALL:
                if v == goal:
                    return dist
                grid[v] = WALL
                append(v)
            v = u + width
            if grid[v] != WALL:
                if v == goal:
                    return dist
                grid[v] = WALL
                append(v)
        frontier = nxt
    return -1


def solve():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    toks = data.split()
    t = int(toks[0])
    k = 1
    answers = []
    for _ in range(t):
        rows = int(toks[k])
        cols = int(toks[k + 1])
        k += 2
        width = cols + 2
        grid = bytearray(b"#" * ((rows + 2) * width))
        pos = width + 1
        for _ in range(rows):
            row = toks[k]
            k += 1
            grid[pos:pos + cols] = row
            pos += width
        start = grid.find(START)
        goal = grid.find(EXIT)
        answers.append(str(bfs(grid, start, goal, width)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(("\n".join(answers) + "\n").encode())


solve()
