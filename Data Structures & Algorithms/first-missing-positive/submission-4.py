class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # index marking

        for i in range(len(nums)):
            curr = nums[i]

            if curr <= 0 or curr > len(nums):
                nums[i] = 0
                continue
            
        for i in range(len(nums)):
            val = abs(nums[i])

            if val > len(nums) or val == 0:
                continue
            
            if nums[val - 1] == 0:
                nums[val - 1] = -(len(nums) + 1)
            elif nums[val - 1] > 0:
                nums[val - 1] *= -1
        
        for i in range(len(nums)):
            if nums[i] >= 0:
                return i + 1
        
        return len(nums) + 1