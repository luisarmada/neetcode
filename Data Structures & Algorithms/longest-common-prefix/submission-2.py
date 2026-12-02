class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        # start with longest prefix as first entry
        prefix = strs[0]

        for i in range(1, len(strs)):
            
            for pi in range(len(prefix)):
                if pi >= len(strs[i]):
                    prefix = strs[i]
                    break
                
                if prefix[pi] != strs[i][pi]:
                    prefix = prefix[0:pi]
                    break
        
        return prefix
        