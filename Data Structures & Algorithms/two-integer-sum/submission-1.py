class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res_ind = []
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    res_ind.append(i), res_ind.append(j)
        return res_ind
        