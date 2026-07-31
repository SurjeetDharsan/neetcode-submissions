class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        test = set(nums)
        return False if len(nums) == len(test) else True