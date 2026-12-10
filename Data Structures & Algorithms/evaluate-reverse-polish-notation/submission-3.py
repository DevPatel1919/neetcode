class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in tokens:
            if i in {'+', '-', '*', '/'}:
                a = stack.pop()
                b = stack.pop()
                if i == '+':
                    val = a + b
                    stack.append(val)
                elif i == '*':
                    val = b * a
                    stack.append(val)
                elif i == '-':
                    val = b - a
                    stack.append(val)
                elif i == '/':
                    val = int(b / a)
                    stack.append(val)
            else:
                stack.append(int(i))
        return stack[0]