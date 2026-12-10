"""
LeetCode 49: Group Anagrams (Medium)

Given an array of strings `strs`, group the anagrams together.

Approach:
    Use a 26-element character frequency tuple as a hashable key for each word,
    grouping words with identical letter counts in a defaultdict(list).

Complexity:
    Time: O(n * k), where n is the number of strings and k is max string length
    Space: O(n * k)
"""

from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups: dict[tuple[int, ...], List[str]] = defaultdict(list)
        for word in strs:
            counts = [0] * 26
            for ch in word:
                counts[ord(ch) - ord("a")] += 1
            groups[tuple(counts)].append(word)
        return list(groups.values())


if __name__ == "__main__":
    sol = Solution()
    result = sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    normalized = sorted(sorted(group) for group in result)
    assert normalized == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert sol.groupAnagrams([""]) == [[""]]
    assert sol.groupAnagrams(["a"]) == [["a"]]
    print("0049_group_anagrams.py: all tests passed")
