class Solution:
    def isPalindrome(self, s: str) -> bool:
        alpha = (
            list(range(ord('0'), ord('9') + 1)) +
            list(range(ord('A'), ord('Z') + 1)) +
            list(range(ord('a'), ord('z') + 1))
        )
        left, right = 0, len(s)-1
        while left<right:
            while ord(s[left]) not in alpha and left<right:
                left+=1
            while ord(s[right]) not in alpha and left<right:
                right-=1
            if s[left].lower() != s[right].lower():
                return False
            left+=1
            right-=1
        return True