class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       h = {}

       for i in range(len(nums)):
        h[nums[i]] = i

        for i in range(len(nums)):
            y = target - nums[i]

            if y in h and i != h[y]:
                return [h[y], i]

    
        