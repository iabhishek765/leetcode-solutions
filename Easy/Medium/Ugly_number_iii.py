
"""
Problem: Ugly Number III (LC #1201)
Difficulty: Medium
Link: https://leetcode.com/problems/ugly-number-iii/

Approach:
- Binary search on the answer x
- count(x) = numbers <= x divisible by a, b or c, computed with
  inclusion-exclusion using pairwise and triple LCMs
- Find the smallest x where count(x) >= n
- Upper bound: n * min(a, b, c)
- Time: O(log(n * min(a,b,c))) | Space: O(1)

ML Connection:
- Binary search over a monotonic count function is the same
  technique used to find thresholds (e.g. a score cutoff that
  yields a target number of positives).
"""

from math import gcd

class Solution:
    def nthUglyNumber(self, n, a, b, c):
        def lcm(x, y):
            return x * y // gcd(x, y)

        ab, bc, ac = lcm(a, b), lcm(b, c), lcm(a, c)
        abc = lcm(ab, c)

        def count(x):
            return (x // a + x // b + x // c
                    - x // ab - x // bc - x // ac
                    + x // abc)

        lo, hi = 1, n * min(a, b, c)
        while lo < hi:
            mid = (lo + hi) // 2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo
