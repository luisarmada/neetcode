class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:

        #
        ptr = 0

        while ptr < len(nums):

            curr = nums[ptr]

            if curr < 1 or curr > len(nums):
                ptr += 1
                continue
            
            if curr == ptr + 1:
                ptr += 1
                continue

            # otherwise, swap

            # if current == nums[current - 1], continue
            if curr == nums[curr - 1]:
                ptr += 1
                continue

            # store nums[current - 1] in tmp
            # move current to nums[current - 1]
            # move tmp to nums[ptr]

            tmp = nums[curr - 1]
            nums[curr - 1] = curr
            nums[ptr] = tmp
        
        mini = 0
        while mini < len(nums):
            if mini + 1 != nums[mini]:
                return mini + 1
            mini += 1
        
        return mini + 1
