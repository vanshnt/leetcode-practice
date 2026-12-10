"""
LeetCode 217: Contains Duplicate (Easy)

Given an integer array `nums`, return True if any value appears at least twice
in the array, and return False if every element is distinct.

Approach:
    Track visited numbers in a set and return early on the first duplicate.

Complexity:
    Time: O(n)
    Space: O(n)
"""

from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen: set[int] = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.containsDuplicate([1, 2, 3, 1]) is True
    assert sol.containsDuplicate([1, 2, 3, 4]) is False
    assert sol.containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) is True
    assert sol.containsDuplicate([]) is False
    assert sol.containsDuplicate([42]) is False
    print("0217_contains_duplicate.py: all tests passed")
