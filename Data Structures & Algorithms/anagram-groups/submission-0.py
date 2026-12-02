class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        mappings = defaultdict(list)

        for i in strs:
            mappings[''.join(sorted(i))].append(i)
        
        return [x for x in mappings.values()]