class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def doOperation(a: int, b: int, operator: str) -> str:
            if operator == '+':
                return a+b
            elif operator =='-':
                return a-b
            elif operator =='*':
                return a*b
            elif operator =='/':
                return int(a/b)

        operators={'+','-','*','/'}
        stack=[]
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                result=doOperation(stack[-2],stack[-1],token)
                stack.pop()
                stack.pop()
                stack.append(result)
        return stack[0]
