class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        res = [1] * len(nums)

        lptr = 1

        for i in range(len(nums)):
            res[i] *= lptr
            lptr *= nums[i]

        rptr = 1

        for i in range (len(nums) - 1, -1, -1):
            res[i] *= rptr
            rptr *= nums[i]

        return res