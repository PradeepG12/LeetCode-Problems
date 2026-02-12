from typing import List

datas = [
    [[0,1,1,1],[1,1,1,1],[0,1,1,1]],
    [[1,0,1],[1,1,0],[1,1,0]]
]

def countSquares(matrix: List[List[int]]) -> int:
    m = len(matrix)
    n = len(matrix[0])
    def helper(size):
        for i in range(m-size):
            for j in range(n-size):
                if matrix[i][j] == 1: count += 1
    count = 0
    print(count)
countSquares(datas[0])