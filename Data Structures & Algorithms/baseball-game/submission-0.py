class Solution:
    def calPoints(self, operations: List[str]) -> int:

        stack = []

        res = 0

        for s in operations:

            match s:
                case "+":
                    stack.append(stack[-1] + stack[-2])
                    res += stack[-1]
                case "C":
                    res -= stack[-1]
                    stack.pop()
                case "D":
                    stack.append(stack[-1] * 2)
                    res += stack[-1]
                case _:
                    val = int(s)
                    res += val
                    stack.append(val)
        
        return res
        