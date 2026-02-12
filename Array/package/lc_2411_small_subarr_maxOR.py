from typing import List
data = [[1,0,2,1,3],[1,2]]

def smallestSubarrays(nums: List[int]) -> List[int]:
    n = len(nums)
    max_or = [0]*n
    result = []
    for i in range(n):
        for j in range(i,n):
            max_or[i] |= nums[j]
    for i in range(n):
        val = 0
        for j in range(i,n):
            val |= nums[j]
            if val == max_or[i]:
                result.append((j-i)+1)
                break
    return result
print(smallestSubarrays(data[0]))