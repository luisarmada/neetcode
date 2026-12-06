class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for c in s:
            match c:
                case ')':
                    if len(stack) == 0 or stack.pop() != '(':
                        return False
                case '}':
                    if len(stack) == 0 or stack.pop() != '{':
                        return False
                case ']':
                    if len(stack) == 0 or stack.pop() != '[':
                        return False
                case _:
                    stack.append(c)

        return len(stack) == 0