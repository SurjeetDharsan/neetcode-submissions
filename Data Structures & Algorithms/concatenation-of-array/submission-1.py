class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        res = []
        n = len(nums)
        for k, v in enumerate(nums):
            res.insert(k , v)
            res.insert(k + n, v)
        return res
        
        
