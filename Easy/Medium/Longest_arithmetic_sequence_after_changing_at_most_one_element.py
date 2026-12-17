"""
LeetCode 3872 - Longest Arithmetic Sequence After Changing At Most One Element (Medium)
Topics: Array, Dynamic Programming, Prefix/Suffix

Approach:
- L[i]: longest arithmetic subarray ending at i
- R[i]: longest arithmetic subarray starting at i
- For each index i that we change:
  1. Extend left part:  L[i-1] + 1
  2. Extend right part: R[i+1] + 1
  3. Bridge both sides: needs nums[i+1] - nums[i-1] to be even,
     d = (nums[i+1] - nums[i-1]) // 2; left and right parts count only
     if their own difference equals d, otherwise just 1 element each

Time: O(n) | Space: O(n)
"""

from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        L = [1] * n
        R = [1] * n
        L[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2

        R[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2

        ans = max(L)  # no change needed
        for i in range(n):
            if i >= 1:
                ans = max(ans, L[i - 1] + 1)
            if i <= n - 2:
                ans = max(ans, R[i + 1] + 1)
            if 1 <= i <= n - 2 and (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                left = L[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
                right = R[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
                ans = max(ans, left + 1 + right)

        return ans


if __name__ == "__main__":
    sol = Solution()
    print(sol.longestArithmetic([9, 7, 5, 10, 1]))  # 5
    print(sol.longestArithmetic([1, 2, 6, 7]))      # 3
