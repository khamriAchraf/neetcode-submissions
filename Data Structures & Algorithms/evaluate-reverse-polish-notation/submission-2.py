class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def doOperation(a: str, b: str, operator: str) -> str:
            if operator == '+':
                return str(int(a)+(int(b)))
            elif operator =='-':
                return str(int(a)-(int(b)))
            elif operator =='*':
                return str(int(a)*(int(b)))
            elif operator =='/':
                return str(int(int(a)/(int(b))))

        operators={'+','-','*','/'}
        stack=[]
        for token in tokens:
            if token not in operators:
                stack.append(token)
            else:
                result=doOperation(stack[-2],stack[-1],token)
                stack.pop()
                stack.pop()
                stack.append(result)
        return int(stack[0])
