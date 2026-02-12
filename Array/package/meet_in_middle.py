nums = [2, 3, 7, 8, 10]
target = 11

def meet_in_middle(nums, target):
    n = len(nums)
    left = nums[:n//2]
    right = nums[n//2:]
    left_subset = get_subset_sum(left)
    right_subset = get_subset_sum(right)
    right_subset.sort()
    left_n, right_n = len(left_subset), len(right_subset)
    print(left_subset, right_subset)
    for i in range(left_n):
        low, high = 0, right_n-1
        print(low, high)
        print(left_subset[i])
        while low < high:
            mid = (low+high) // 2
            print(low, high)
            finder = target-left_subset[i]

            if finder == right_subset[mid]:
                return True
            elif right_subset[mid] < finder:
                low = mid+1
            else:
                high = mid
    return False

def get_subset_sum(nums):
    n = len(nums)
    subset = [0]
    print(nums)
    for i in range(n):
        val = 0
        for j in range(i, n):
            val += nums[j]
            subset.append(val)
    return subset

print(meet_in_middle(nums=nums, target=target))