"""
Problem: Excel Sheet Column Title (LC #168)
Difficulty: Easy
Link: https://leetcode.com/problems/excel-sheet-column-title/

Approach:
- Base-26 conversion with no zero digit (A=1 ... Z=26)
- Each step: subtract 1, take % 26 for the letter, then // 26
- Letters come out last-to-first, so reverse at the end
- Time: O(log26 n) | Space: O(log26 n)

ML Connection:
- Converting an integer index back into a symbol string is the
  decoding side of token/category ID encoding.
"""

class Solution:
    def convertToTitle(self, columnNumber):
        result = []
        while columnNumber > 0:
            columnNumber -= 1
            result.append(chr(ord('A') + columnNumber % 26))
            columnNumber //= 26
        return ''.join(reversed(result))
