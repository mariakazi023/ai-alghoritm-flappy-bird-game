"""This module defines some test examples for the flappy bird on grid problem."""
from flappy_board import FlappyBirdBoard
tables = [
    [
        ["O", " ", "X", " ", " ", " ", " "],
        [" ", " ", "X", " ", "X", " ", " "],
        [" ", " ", " ", " ", "X", "X", " "],
        [" ", " ", "X", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", " "]
    ],
    [
        ["O", " ", "X", " ", " ", " ", " ", " ", " ", " "],
        [" ", " ", "X", " ", "X", " ", " ", " ", " ", " "],
        [" ", " ", " ", " ", "X", "X", " ", "X", " ", " "],
        [" ", " ", " ", " ", "X", "X", " ", "X", " ", " "],
        [" ", " ", "X", " ", " ", " ", " ", "X", " ", " "]
    ],
    [
        ["O", " ", " ", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", " "]
    ],
    [
        ["O", " ", " ", "X", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", "X", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", "X", " ", " ", "X", "X", "X", " "],
        [" ", " ", " ", " ", " ", " ", "X", "X", "X", " "],
        [" ", " ", " ", " ", " ", " ", "X", "X", "X", " "],
        [" ", " ", " ", "X", " ", " ", "X", "X", "X", " "],
        [" ", " ", " ", "X", " ", " ", " ", " ", " ", " "]
    ],
    [
        ["O", " ", "X", " ", " ", " ", " ", " ", " ", " ", " ", "X", "X", " ", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", " ", " ", " ", " ", " ", " ", "X", "X", " ", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", "X", " ", " ", "X", "X", "X", " ", "X", "X", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", "X", " ", " ", "X", "X", " ", "X", " ", "X", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", "X", " ", " ", "X", "X", " ", " ", "X", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", "X", " ", " ", "X", "X", " ", "X", " ", "X", "X", " ", " "],
        [" ", " ", "X", " ", " ", " ", " ", " ", " ", " ", " ", " ", "X", " ", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", " ", " ", " ", " ", " ", " ", "X", " ", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", " ", " ", " ", "X", " ", " ", "X", " ", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", " ", " ", " ", "X", " ", " ", "X", " ", " ", " ", " ", " "],
        [" ", " ", "X", " ", " ", " ", " ", " ", " ", "X", " ", " ", "X", " ", " ", " ", " ", " "],
    ],
    [
        ["O", " ", "X", " "],
        [" ", " ", " ", " "],
        [" ", " ", "X", " "],
        [" ", " ", " ", " "],
        [" ", " ", "X", " "]
    ]
]

# use this list of boards to test your code
boards = [FlappyBirdBoard(table, len(table), len(table[0])) for table in tables]
boards[1].board


from collections import deque

# modified bfs test
game_board = boards[0].board
rows, cols = len(game_board), len(game_board[0])

positions = [(1, 1), (-1, 1)]

que = deque()
que.append((0, 0, 0, [(0, 0)]))

visited = dict()

best_path = None
min_jumps = float('inf')

while que:
    r, c, jumps, path = que.popleft()

    if c == cols - 1:
        if jumps < min_jumps:
            min_jumps = jumps
            best_path = path
        continue

    for dr, dc in positions:
        nr, nc = r + dr, c + dc

        if 0 <= nr < rows and 0 <= nc < cols and game_board[nr][nc] != 'X':
            njumps = jumps + (1 if dr == -1 else 0)

            if (nr, nc) not in visited or njumps < visited[(nr, nc)]:
                visited[(nr, nc)] = njumps
                que.append((nr, nc, njumps, path + [(nr, nc)]))

print("Minimum jumps:", min_jumps)
print("Best path:", best_path)
if best_path is not None:
    prev = None
    for pos in best_path:
        print(pos)
        if prev is not None:
            game_board[prev[0]][prev[1]] = " "
        game_board[pos[0]][pos[1]] = "O"
        for x in range(len(game_board)):
            print(game_board[x])
        prev = pos
        print("----")