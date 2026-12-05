class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = ['+', '-', '*', '/']
        stack = []

        for item in tokens:
            if item in operands:
                if item == '+':
                    stack.append(stack.pop() + stack.pop())
                if item == '-':
                    a, b = stack.pop(), stack.pop()
                    stack.append(b - a)
                if item == '*':
                    stack.append(stack.pop() * stack.pop())
                if item == '/':
                    a, b = stack.pop(), stack.pop()
                    stack.append(int(float(b)/a))
            else:
                stack.append(int(item))
        return stack[0]