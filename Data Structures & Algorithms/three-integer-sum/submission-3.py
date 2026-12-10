class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        res = []

        nums.sort()

        for i, a in enumerate(nums):

            # if a is positive, can never reach 0
            if a > 0:
                break

            if i > 0 and a == nums[i - 1]:
                continue
            
            j = i + 1
            k = len(nums) - 1

            while j < k:

                b = nums[j]
                c = nums[k]

                while j > i + 1 and b == nums[j - 1] and j < k:
                    j += 1
                    b = nums[j]
                
                if j >= k:
                    break

                if a + b + c == 0:
                    res.append([a, b, c])
                    j += 1
                    k -= 1
                elif a + b + c < 0:
                    j += 1
                else:
                    k -= 1
            
        return res
