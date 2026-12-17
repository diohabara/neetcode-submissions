class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            if t == "+":
                op1 = int(stack.pop())
                op2 = int(stack.pop())
                stack.append(op1+op2)
            elif t == "-":
                op1 = int(stack.pop())
                op2 = int(stack.pop())
                stack.append(op2-op1)
            elif t == "*":
                op1 = int(stack.pop())
                op2 = int(stack.pop())
                stack.append(op2*op1)
            elif t == "/":
                op1 = int(stack.pop())
                op2 = int(stack.pop())
                stack.append(int(op2/op1))
            else:
                stack.append(t)
        return int(stack[-1])
