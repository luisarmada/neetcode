class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        res = 0
        prefixsum = 0
        mapping = defaultdict(int)

        mapping[prefixsum] += 1

        for n in nums:
            prefixsum += n

            complement = prefixsum - k 

            res += mapping[complement]

            mapping[prefixsum] += 1
        
        return res