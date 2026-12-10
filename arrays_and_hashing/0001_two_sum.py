"""
LeetCode 1: Two Sum (Easy)

Given an array of integers `nums` and an integer `target`, return indices
of the two numbers such that they add up to `target`.

Approach:
    Single-pass hash map storing each value's index as we iterate.
    For each number, check if `target - num` has already been seen.

Complexity:
    Time: O(n)
    Space: O(n)
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen: dict[int, int] = {}
        for idx, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], idx]
            seen[num] = idx
        return []


if __name__ == "__main__":
    sol = Solution()
    assert sol.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert sol.twoSum([3, 2, 4], 6) == [1, 2]
    assert sol.twoSum([3, 3], 6) == [0, 1]
    assert sol.twoSum([-3, 4, 3, 90], 0) == [0, 2]
    print("0001_two_sum.py: all tests passed")
