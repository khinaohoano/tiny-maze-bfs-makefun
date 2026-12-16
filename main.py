import os
import sys

# Make sibling modules importable regardless of the working directory the
# judge launches us from.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from collections import deque

NEIGHBOR_OFFSETS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def find_start_and_end(grid):
    """Return the (row, col) positions of 'S' and 'E' in the grid."""
    start = end = None
    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            if cell == 'S':
                start = (y, x)
            elif cell == 'E':
                end = (y, x)
    return start, end


def shortest_path_length(grid, start, end):
    """BFS over open cells; return the fewest steps from start to end, or -1."""
    rows, cols = len(grid), len(grid[0])
    dist = [[-1] * cols for _ in range(rows)]
    dist[start[0]][start[1]] = 0
    queue = deque([start])
    while queue:
        y, x = queue.popleft()
        if (y, x) == end:  # BFS reaches each cell at its shortest distance, so stop early
            break
        for dy, dx in NEIGHBOR_OFFSETS:
            ny, nx = y + dy, x + dx
            if (0 <= ny < rows and 0 <= nx < cols
                    and dist[ny][nx] == -1 and grid[ny][nx] != '#'):
                dist[ny][nx] = dist[y][x] + 1
                queue.append((ny, nx))
    return dist[end[0]][end[1]]


def solve_all_mazes(tokens):
    """Parse every test case from the token list and return answers as strings."""
    num_cases = int(tokens[0])
    pos = 1
    answers = []
    for _ in range(num_cases):
        rows, cols = int(tokens[pos]), int(tokens[pos + 1])
        pos += 2
        grid = tokens[pos:pos + rows]
        pos += rows
        start, end = find_start_and_end(grid)
        answers.append(str(shortest_path_length(grid, start, end)))
    return answers


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    in_name = next(f for f in os.listdir(input_dir) if f.endswith('.in'))
    case_id = in_name[:-3]
    with open(os.path.join(input_dir, in_name)) as f:
        # Split on any whitespace: maze rows contain no spaces, so CRLF line
        # endings, blank lines and trailing blanks can't break parsing.
        answers = solve_all_mazes(f.read().split())
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, case_id + '.out'), 'w', newline='\n') as f:
        f.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
