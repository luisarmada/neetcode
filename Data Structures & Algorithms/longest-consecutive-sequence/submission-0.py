class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numset = set(nums)

        res = 0
        
        for i in numset:
            if i - 1 in numset:
                continue
            
            curr = i
            counter = 1
            while curr + 1 in numset:
                curr += 1
                counter += 1
            
            res = max(res, counter)
        
        return res