class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            res += str(len(s)) + ";" + s

        return res

    def decode(self, s: str) -> List[str]:

        ptr = 0
        strlen = ""
        res = []

        while ptr < len(s):

            # parse length
            while s[ptr] != ";":
                strlen += s[ptr]
                ptr += 1
            
            slen = int(strlen)
            ptr += 1

            res.append(s[ptr: ptr + slen]) 
            ptr += slen
            strlen = ""
        
        return res
            