class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2==1: return False
        parenthesis={')':'(',']':'[','}':'{'}
        stack=[]
        for char in s:
            if char not in parenthesis:
                stack.append(char)
            else:
                if not stack or parenthesis[char] != stack[-1]:
                    return False
                else: stack.pop()
        return not stack