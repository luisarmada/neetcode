class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        mapping = defaultdict(int)
        numset = set(nums)

        # everytime we see the value, we add it to the map twice
        # when we don't see, we remove  

        for n in nums:
            if n in mapping:
                mapping[n] += 2
            else:
                mapping[n] = 2

            for v in numset:
                if v == n:
                    continue
                mapping[v] -= 1
            
        
        return [k for k, v in mapping.items() if v > 0]