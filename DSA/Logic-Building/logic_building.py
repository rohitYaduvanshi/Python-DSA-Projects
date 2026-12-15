"""
Logic Building Templates - Core DSA Patterns in Python
Run this file to see each pattern's mental model in action.
"""

from collections import deque


# 1. Brute Force -> Hashing (Two Sum)
def two_sum(nums, target):
    seen = {}  # value -> index
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i
    return []


# 2. Two Pointers (Opposite Ends - Sorted Pair Sum)
def has_pair_with_sum(sorted_nums, target):
    left, right = 0, len(sorted_nums) - 1
    while left < right:
        curr = sorted_nums[left] + sorted_nums[right]
        if curr == target:
            return True
        if curr < target:
            left += 1
        else:
            right -= 1
    return False


# 3. Sliding Window (Variable Size - Longest Subarray with Sum <= k)
def longest_subarray_at_most_k(nums, k):
    left = 0
    curr_sum = 0
    best = 0
    for right, val in enumerate(nums):
        curr_sum += val
        while curr_sum > k and left <= right:
            curr_sum -= nums[left]
            left += 1
        best = max(best, right - left + 1)
    return best


# 4. Prefix Sum (Range Sum Query in O(1))
def range_sum_queries(nums, queries):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    return [prefix[r + 1] - prefix[l] for l, r in queries]


# 5. Binary Search (Lower Bound - First Index >= target)
def lower_bound(sorted_nums, target):
    low, high = 0, len(sorted_nums)
    while low < high:
        mid = (low + high) // 2
        if sorted_nums[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


# 6. Monotonic Stack (Next Greater Element)
def next_greater_elements(nums):
    ans = [-1] * len(nums)
    stack = []  # stores indices in decreasing value order
    for i, val in enumerate(nums):
        while stack and nums[stack[-1]] < val:
            idx = stack.pop()
            ans[idx] = val
        stack.append(i)
    return ans


# 7. Backtracking (Choose -> Explore -> Un-choose: All Subsets)
def all_subsets(nums):
    res = []

    def backtrack(idx, path):
        if idx == len(nums):
            res.append(path[:])
            return
        # Include nums[idx]
        path.append(nums[idx])
        backtrack(idx + 1, path)
        path.pop()
        # Exclude nums[idx]
        backtrack(idx + 1, path)

    backtrack(0, [])
    return res


# 8. BFS Template (Shortest Path in Unweighted Graph)
def bfs_shortest_distances(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        for nei in graph.get(node, []):
            if nei not in dist:
                dist[nei] = dist[node] + 1
                q.append(nei)
    return dist


# 9. Dynamic Programming (1D Bottom-Up: House Robber / Non-Adjacent Max Sum)
def max_non_adjacent_sum(nums):
    prev2, prev1 = 0, 0
    for x in nums:
        curr = max(prev1, prev2 + x)
        prev2, prev1 = prev1, curr
    return prev1


if __name__ == "__main__":
    print("Two Sum:", two_sum([2, 7, 11, 15], 9))
    print("Sorted Pair Sum:", has_pair_with_sum([1, 2, 4, 6, 10], 8))
    print("Longest Subarray <= 7:", longest_subarray_at_most_k([2, 1, 5, 1, 3, 2], 7))
    print("Range Sums:", range_sum_queries([1, 2, 3, 4, 5], [(1, 3), (0, 4)]))
    print("Lower Bound of 4:", lower_bound([1, 2, 4, 4, 7], 4))
    print("Next Greater:", next_greater_elements([2, 1, 2, 4, 3]))
    print("Subsets:", all_subsets([1, 2, 3]))
    print("BFS Distances:", bfs_shortest_distances({0: [1, 2], 1: [3], 2: [3], 3: []}, 0))
    print("Max Non-Adjacent Sum:", max_non_adjacent_sum([2, 7, 9, 3, 1]))
