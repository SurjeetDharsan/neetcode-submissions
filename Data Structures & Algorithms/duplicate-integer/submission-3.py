class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        freq = {}

        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0) + 1

        for i in freq.values():
            if i > 1:
                return True
            
        return False
       