from typing import List
N = 10
K = 1
M = 2
S = [2, 6]
def getMaxAdditionalDinersCount(N: int, K: int, M: int, S: List[int]) -> int:
    pre_populate = [1 if i in S else 0 for i in range(1,N+1)]
    available_seat = 0
    count_zeros = 0
    for val in pre_populate:
        if val == 0:
            count_zeros += 1
        elif count_zeros > 0 and val == 1:
            print("count", count_zeros, "(K*2)+1", (K*2)+1)
            if count_zeros >= (K*2)+1:
                available_seat += 1
            count_zeros = 0
    print(available_seat)
    print(pre_populate)
getMaxAdditionalDinersCount(N, K, M, S)