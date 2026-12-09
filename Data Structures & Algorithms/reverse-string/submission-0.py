class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        lptr = 0
        rptr = len(s) - 1

        while lptr < rptr:
            #swap
            tmp = s[lptr]
            s[lptr] = s[rptr]
            s[rptr] = tmp

            lptr += 1
            rptr -= 1
        