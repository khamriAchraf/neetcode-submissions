class Solution:
    def isValid(self, s: str) -> bool:

        paren_dict={')':'(', ']':'[', '}':'{'}

        A = ['{', '}']
        B = ['[', ']']
        C = ['(', ')']
        par_open = [A[0]]+[B[0]]+[C[0]]
        par_close = [A[1]]+[B[1]]+[C[1]]
        stack=[]
        for char in s:
            print(stack)
            if char in paren_dict.values():
                stack.append(char)
            if char in paren_dict.keys():
                if not stack:
                    return False
                if paren_dict[char]!=stack[-1]:
                    return False
                stack.pop()
        if stack == []:
            return True
        return False



