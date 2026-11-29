class Solution:
    def calPoints(self, operations: List[str]) -> int:
        opStack=[]
        for op in operations:
            if op=='D':
                opStack.append(opStack[-1]*2)
            elif op=='C':
                opStack.pop()
            elif op=='+':
                opStack.append(opStack[-1]+opStack[-2])
            else:
                opStack.append(int(op))
        return sum(opStack)