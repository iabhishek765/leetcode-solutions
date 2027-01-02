"""
LeetCode 1796 - Second Largest Digit in a String (Easy)
Topics: Hash Table, String

Approach:
- Track the largest (first) and second largest distinct (second) digit, both start at -1
- New digit larger than first: second = first, first = digit
- Digit between second and first (strictly): second = digit
- Equal digits are ignored, so duplicates never count twice

Time: O(n) | Space: O(1)
"""


class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > first:
                    second = first
                    first = d
                elif first > d > second:
                    second = d
        return second


if __name__ == "__main__":
    sol = Solution()
    print(sol.secondHighest("dfa12321afd"))  # 2
    print(sol.secondHighest("abc1111"))      # -1
