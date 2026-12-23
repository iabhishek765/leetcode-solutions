"""
LeetCode 2262 - Total Appeal of A String (Hard)
Topics: Hash Table, String, Dynamic Programming

Approach:
- cur = total appeal of all substrings ending at index i
- Adding s[i] raises the appeal by 1 for every substring that starts after
  the previous occurrence of s[i]: that is i - last[s[i]] substrings
- ans += cur at every index

Time: O(n) | Space: O(1) (at most 26 letters)
"""


class Solution:
    def appealSum(self, s: str) -> int:
        last = {}  # last seen index of each character
        cur = 0    # sum of appeals of substrings ending at i
        ans = 0
        for i, c in enumerate(s):
            cur += i - last.get(c, -1)
            ans += cur
            last[c] = i
        return ans


if __name__ == "__main__":
    sol = Solution()
    print(sol.appealSum("abbca"))  # 28
    print(sol.appealSum("code"))   # 20
