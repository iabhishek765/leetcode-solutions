"""
LeetCode 1992 - Find All Groups of Farmland (Medium)
Topics: Array, Matrix, Depth-First Search, Breadth-First Search

Approach:
- A cell is a group's top-left corner if it is 1 and the cells above and left are 0 (or out of bounds)
- From that corner, move down to find the bottom row and right to find the right column
- Groups are rectangles and never adjacent, so this gives the bottom-right corner directly

Time: O(m * n) | Space: O(1) extra (excluding output)
"""


class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        res = []

        for i in range(m):
            for j in range(n):
                # Check for top-left corner of a group
                if land[i][j] == 1 and (i == 0 or land[i - 1][j] == 0) and (j == 0 or land[i][j - 1] == 0):
                    r, c = i, j
                    while r + 1 < m and land[r + 1][j] == 1:
                        r += 1
                    while c + 1 < n and land[i][c + 1] == 1:
                        c += 1
                    res.append([i, j, r, c])

        return res


if __name__ == "__main__":
    sol = Solution()
    print(sol.findFarmland([[1, 0, 0], [0, 1, 1], [0, 1, 1]]))  # [[0, 0, 0, 0], [1, 1, 2, 2]]
    print(sol.findFarmland([[1, 1], [1, 1]]))                   # [[0, 0, 1, 1]]
    print(sol.findFarmland([[0]]))                              # []
