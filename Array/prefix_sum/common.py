arr = [2, 5, 1, 6, 3]
queries = [(0,2), (1,4), (2,3)]

def get_sum(arr, queries):
    prefix_sum = [0]*(len(arr)+1)
    for idx, num in enumerate(arr):
        prefix_sum[idx+1] = prefix_sum[idx] + num
    result = []
    for left, right in queries:
        result.append(prefix_sum[right+1]-prefix_sum[left])
    return result

# print(get_sum(arr, queries))
arr = [1, 1, 1]
k = 2
def get_subarr_sum_count(arr, k):
    prefix_sum = {0:1}
    tot = count = 0
    for num in arr:
        tot += num
        val = tot-k
        if val in prefix_sum:
            count += prefix_sum[val]
        if tot in prefix_sum:
            prefix_sum[tot] += 1
        else:
            prefix_sum[tot] = 1
    return count
d  = get_subarr_sum_count(arr, k)
print(d)