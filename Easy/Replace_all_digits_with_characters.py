"""
LeetCode 1844 - Replace All Digits with Characters (Easy)
Topics: String, Simulation

Approach:
- Even indices hold letters, odd indices hold digits
- For each odd index i: s[i] = shift(s[i-1], s[i]) = chr(ord(s[i-1]) + int(s[i]))
- Strings are immutable in Python, so work on a list and join at the end

Time: O(n) | Space: O(n)
"""


class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        for i in range(1, len(res), 2):
            res[i] = chr(ord(res[i - 1]) + int(res[i]))
        return "".join(res)


if __name__ == "__main__":
    sol = Solution()
    print(sol.replaceDigits("a1c1e1"))     # abcdef
    print(sol.replaceDigits("a1b2c3d4e"))  # abbdcfdhe
