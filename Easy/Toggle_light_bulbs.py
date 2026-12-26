"""
LeetCode 3842 - Toggle Light Bulbs (Easy)
Topics: Array, Hash Table, Simulation, Sorting

Approach:
- Keep a set of bulbs that are currently on
- For each bulbs[i]: if it is in the set, switch it off (remove); otherwise switch it on (add)
- Return the set sorted in ascending order

Time: O(n + k log k), k = bulbs left on (k <= 100) | Space: O(k)
"""

from typing import List


class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        on = set()
        for b in bulbs:
            if b in on:
                on.remove(b)  # bulb is on -> switch off
            else:
                on.add(b)     # bulb is off -> switch on
        return sorted(on)


if __name__ == "__main__":
    sol = Solution()
    print(sol.toggleLightBulbs([10, 30, 20, 10]))  # [20, 30]
    print(sol.toggleLightBulbs([100, 100]))        # []
