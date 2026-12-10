"""
LeetCode 15: 3Sum (Medium)

Given an integer array `nums`, return all unique triplets [nums[i], nums[j],
nums[k]] such that i != j, i != k, j != k, and nums[i] + nums[j] + nums[k] == 0.

Approach:
    Sort the array, fix each distinct first value, and scan the remaining
    suffix with left/right pointers while skipping duplicate values.

Complexity:
    Time: O(n^2)
    Space: O(1) auxiliary (excluding output and sorting)
"""

from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        triplets: List[List[int]] = []
        n = len(nums)

        for i in range(n - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    triplets.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return triplets


if __name__ == "__main__":
    sol = Solution()
    assert sol.threeSum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert sol.threeSum([0, 1, 1]) == []
    assert sol.threeSum([0, 0, 0]) == [[0, 0, 0]]
    assert sol.threeSum([-2, 0, 0, 2, 2]) == [[-2, 0, 2]]
    print("0015_3sum.py: all tests passed")
