"""
LeetCode 278 - First Bad Version (Easy)
Topics: Binary Search, Interactive

Approach:
- Versions are [good, good, ..., bad, bad, ...], so binary search applies
- If mid is bad, the first bad version is mid or earlier -> right = mid
- If mid is good, the first bad version is after mid  -> left = mid + 1
- When left == right, that is the first bad version

Time: O(log n) API calls | Space: O(1)
"""


# The isBadVersion API is provided by LeetCode:
# def isBadVersion(version: int) -> bool:


class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left < right:
            mid = left + (right - left) // 2  # avoids overflow in other languages
            if isBadVersion(mid):
                right = mid      # mid could be the first bad one
            else:
                left = mid + 1   # first bad version is after mid
        return left


if __name__ == "__main__":
    bad = 4

    def isBadVersion(version):
        return version >= bad

    sol = Solution()
    print(sol.firstBadVersion(5))  # 4
