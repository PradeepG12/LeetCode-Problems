from typing import List

"""
Input: ratings = [1,0,2]
Output: 5
"""
from typing import List

def candy(ratings: List[int]) -> int:
    n = len(ratings)
    candies = [1] * n
    # Left to Right
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]:
            candies[i] = candies[i - 1] + 1
    # Right to Left
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]:
            candies[i] = max(candies[i], candies[i + 1] + 1)
    return sum(candies)

res = candy([1, 0, 2])
print(res)