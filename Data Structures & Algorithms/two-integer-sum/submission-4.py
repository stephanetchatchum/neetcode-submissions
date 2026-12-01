class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            res = target - nums[i]
            if res in nums:
                j = nums.index(res)
                if i != j:
                    return [min(i,j), max(i,j)]