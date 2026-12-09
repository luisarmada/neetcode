class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        lptr = 0
        rptr = len(s) - 1

        sc = s.casefold()

        while lptr < rptr:

            while not sc[lptr].isalnum() and lptr < rptr:
                lptr += 1
            
            while not sc[rptr].isalnum() and lptr < rptr:
                rptr -= 1
            
            if sc[lptr] != sc[rptr]:
                return False
            
            lptr += 1
            rptr -= 1
        
        return True

    def validPalindrome(self, s: str) -> bool:

        lptr = 0
        rptr = len(s) - 1

        sc = s.casefold()

        while lptr < rptr:

            while not sc[lptr].isalnum() and lptr < rptr:
                lptr += 1
            
            while not sc[rptr].isalnum() and lptr < rptr:
                rptr -= 1
            
            if sc[lptr] != sc[rptr]:
                print("At: " + sc[lptr] + " != " + sc[rptr])
                print(s[lptr + 1: rptr + 1])
                print(s[lptr: rptr])
                return self.isPalindrome(s[lptr + 1: rptr + 1]) or self.isPalindrome(s[lptr: rptr])
            
            lptr += 1
            rptr -= 1
        
        return True
        