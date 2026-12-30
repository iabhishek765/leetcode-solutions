"""
LeetCode 2053 - Kth Distinct String in an Array (Easy)
Topics: Array, Hash Table, String, Counting

Approach:
- Count the frequency of every string using a hash map (Counter)
- Traverse arr in original order; a string with frequency 1 is distinct
- Decrement k for each distinct string; when k hits 0, return it
- If fewer than k distinct strings exist, return ""

Time: O(n) | Space: O(n)
"""

from collections import Counter
from typing import List


class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        freq = Counter(arr)
        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""


if __name__ == "__main__":
    sol = Solution()
    print(sol.kthDistinct(["d", "b", "c", "b", "c", "a"], 2))  # a
    print(sol.kthDistinct(["aaa", "aa", "a"], 1))              # aaa
    print(repr(sol.kthDistinct(["a", "b", "a"], 3)))           # ''
