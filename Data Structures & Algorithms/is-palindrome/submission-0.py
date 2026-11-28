class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s=""
        for char in s:
            if char.isalnum():
                clean_s+=char
        n=len(clean_s)
        print(clean_s)
        for i, char in enumerate(clean_s):
            if char.lower() != clean_s[n-i-1].lower():
                return False
        return True