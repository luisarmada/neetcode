class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        queue = []

        for i in range(len(nums)):
            curr = nums[i]

            if curr == val:
                # add to queue
                queue.append(i)
            else:
                if len(queue) > 0:
                    # perform a swap
                    nums[queue.pop(0)] = curr
                    nums[i] = val
                    queue.append(i)
        
        if len(queue) > 0:
            return queue.pop(0)
        else:
            return len(nums)

