class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        complement = {}

        for i in range(len(nums)):

            need = target - nums[i]

            if need in complement:
                return [complement[need], i]
            else:
                complement[nums[i]] = i
        
        return -1
        