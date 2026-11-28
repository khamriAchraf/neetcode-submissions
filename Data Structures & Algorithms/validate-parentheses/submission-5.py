class Solution:
    def isValid(self, s: str) -> bool:
        A = ['{', '}']
        B = ['[', ']']
        C = ['(', ')']
        par_open = [A[0]]+[B[0]]+[C[0]]
        par_close = [A[1]]+[B[1]]+[C[1]]
        stack=[]
        for char in s:
            print(stack)
            if char in par_open:
                print("found opening bracket, adding to stack")
                stack.append(char)
            if char in par_close:
                if stack == []:
                    return False
                print("found closing bracket, verifying corectness")
                if stack[-1] in A and char!=A[1]:
                    print("Error in A")
                    return False
                if stack[-1] in B and char!=B[1]:
                    print("Error in B", stack[-1], B[1])
                    return False
                if stack[-1] in C and char!=C[1]:
                    print("Error in C")
                    return False
                stack.pop()
        if stack == []:
            return True
        return False



