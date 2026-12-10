"""
LeetCode 125: Valid Palindrome (Easy)

Given a string `s`, return True if it is a palindrome after converting all
uppercase letters into lowercase letters and removing all non-alphanumeric
characters, or False otherwise.

Approach:
    Converge left and right pointers from both ends, skipping non-alphanumeric
    characters and comparing lowercased characters in O(1) extra space.

Complexity:
    Time: O(n)
    Space: O(1)
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.isPalindrome("A man, a plan, a canal: Panama") is True
    assert sol.isPalindrome("race a car") is False
    assert sol.isPalindrome(" ") is True
    assert sol.isPalindrome("0P") is False
    print("0125_valid_palindrome.py: all tests passed")
