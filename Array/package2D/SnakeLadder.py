from typing import List
"""
[[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,35,-1,-1,13,-1],[-1,-1,-1,-1,-1,-1],[-1,15,-1,-1,-1,-1]]
[[-1,-1],[-1,3]]
"""
def snakesAndLadders(board: List[List[int]]) -> int:
    n = len(board)
    row = len(board)
    print(row)
    col = len(board[0])
    print(col)

    for i in range(row):
        for j in range(col):
            if not board[i][j] == -1:
                next = board[i][j]
                row = board[i]
                col = board[i]


ip1 = [[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,35,-1,-1,13,-1],[-1,-1,-1,-1,-1,-1],[-1,15,-1,-1,-1,-1]]
snakesAndLadders(ip1)