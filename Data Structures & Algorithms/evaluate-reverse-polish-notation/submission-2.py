class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        stack = []

        for t in tokens:

            match t:
                case "+":
                    stack.append(stack.pop() + stack.pop())
                case "*":
                    stack.append(stack.pop() * stack.pop())
                case "-":
                    temp = stack.pop()
                    stack.append(stack.pop() - temp)
                case "/":
                    temp = stack.pop()
                    stack.append(int(stack.pop() / temp))
                case _:
                    stack.append(int(t))
        
        return stack[-1]
        