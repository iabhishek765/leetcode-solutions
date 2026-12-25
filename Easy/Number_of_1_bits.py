"""
LeetCode 191 - Number of 1 Bits (Easy)
Topics: Divide and Conquer, Bit Manipulation

Approach (Brian Kernighan's algorithm):
- n & (n - 1) clears the lowest set bit of n
- Repeat until n becomes 0; the number of repeats = number of set bits

Time: O(k), where k = number of set bits (at most 31) | Space: O(1)
"""


class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n:
            n &= n - 1  # drop the lowest set bit
            count += 1
        return count


if __name__ == "__main__":
    sol = Solution()
    print(sol.hammingWeight(11))   # 3
    print(sol.hammingWeight(128))  # 1
