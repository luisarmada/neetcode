class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        i = 0
        write = 0
        curr = -101

        while i < len(nums):

            if nums[i] != curr:
                nums[write] = nums[i]
                curr = nums[i]
                write += 1
            
            i += 1
        
        return write
