import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from collections import deque


def solve(tok):
    # tok: whitespace-separated tokens (rows contain no spaces), so CR/LF,
    # blank lines and trailing blanks cannot break parsing.
    t = int(tok[0]); idx = 1
    out = []
    for _ in range(t):
        r, c = int(tok[idx]), int(tok[idx + 1]); idx += 2
        grid = tok[idx:idx + r]; idx += r
        start = end = None
        for y in range(r):
            row = grid[y]
            for x in range(c):
                if row[x] == 'S':
                    start = (y, x)
                elif row[x] == 'E':
                    end = (y, x)
        dist = [[-1] * c for _ in range(r)]
        sy, sx = start
        dist[sy][sx] = 0
        q = deque([start])
        while q:
            y, x = q.popleft()
            d = dist[y][x]
            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                ny, nx = y + dy, x + dx
                if 0 <= ny < r and 0 <= nx < c and dist[ny][nx] == -1 and grid[ny][nx] != '#':
                    dist[ny][nx] = d + 1
                    q.append((ny, nx))
        ey, ex = end
        out.append(str(dist[ey][ex]))
    return out


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    in_name = next(f for f in os.listdir(input_dir) if f.endswith('.in'))
    case_id = in_name[:-3]
    with open(os.path.join(input_dir, in_name)) as f:
        answers = solve(f.read().split())
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, case_id + '.out'), 'w', newline='\n') as f:
        f.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
