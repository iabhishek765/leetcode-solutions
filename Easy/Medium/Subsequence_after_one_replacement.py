"""
LeetCode 3983 - Subsequence After One Replacement (Medium)
Topics: String, Two Pointers, Greedy, Prefix/Suffix

Approach:
- pre[i]: index in t right after greedily matching s[:i] from the left
- suf[i]: start index in t where s[i:] can be greedily matched from the right
- Replace s[i] if pre[i] < suf[i+1], meaning a free character of t sits between them

Time: O(n + m) | Space: O(n)
"""


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # Left-to-right greedy match
        pre = [m + 1] * (n + 1)
        pre[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            pre[i + 1] = j

        # Right-to-left greedy match
        suf = [-1] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1

        # Try replacing each index i
        for i in range(n):
            if pre[i] <= m and suf[i + 1] >= 0 and pre[i] < suf[i + 1]:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    print(sol.canMakeSubsequence("cat", "chat"))     # True
    print(sol.canMakeSubsequence("plane", "apple"))  # False
