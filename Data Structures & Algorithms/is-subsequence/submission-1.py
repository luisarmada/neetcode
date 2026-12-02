class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        tptr = 0

        for sc in s:

            found = False
            while tptr < len(t):
                if t[tptr] == sc:
                    found = True
                    tptr += 1
                    break
                else:
                    tptr += 1
            
            if not found:
                return False
        
        return True
        