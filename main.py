from flappy_board import FlappyBirdBoard
from problem import Problem
from search import Search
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




try:
    board = FlappyBirdBoard(tables[2], len(tables[2]), len(tables[2][2]))

    problem = Problem(board)
    search = Search(problem)
    min_jumps, best_path = search.min_jumps_modified_bfs()

    print("Minimum jumps:", int(min_jumps))
    print("Best path:", [str(state) for state in best_path])
    if best_path:
        prev = None
        for state in best_path:
            if prev is not None:
                board.set_value(prev.row, prev.column, " ")
            board.set_value(state.row, state.column, "O")
            prev = state
            
            print(board)

    bfs_jumps, bfs_path = search.bfs()
    print("Jumps:", int(bfs_jumps))
    print("Path:", [str(state) for state in bfs_path])
    if bfs_path:
        prev_bfs = None
        for state in bfs_path:
            if prev_bfs is not None:
                board.set_value(prev_bfs.row, prev_bfs.column, " ")
            board.set_value(state.row, state.column, "O")
            prev_bfs = state
            
            print(board)
except:
    print("There is not a solution for this table") 



