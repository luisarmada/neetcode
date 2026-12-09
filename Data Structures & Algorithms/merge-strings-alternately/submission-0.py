class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        w1ptr = 0
        w2ptr = 0
        res = ""

        while w1ptr < len(word1) or w2ptr < len(word2):

            if w1ptr < len(word1):
                res += word1[w1ptr]
                w1ptr += 1
            
            if w2ptr < len(word2):
                res += word2[w2ptr]
                w2ptr += 1
        
        return res