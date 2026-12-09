class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        mapping = {}

        for i in range(len(numbers)):

            complement = target - numbers[i]

            if complement in mapping:
                return [mapping[complement] + 1, i + 1]
            else:
                mapping[numbers[i]] = i
        
        return -1