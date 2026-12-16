class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        n = len(temperatures)
        res = [0] * n
        stack = [] # a stack containing tuples

        for a, t in enumerate(reversed(temperatures)):
            i = n - a - 1
            
            while stack:

                if stack[-1][1] <= t:
                    stack.pop()
                else:
                    res[i] = stack[-1][0] - i
                    break
            
            stack.append((i, t))

            

        
        return res
        