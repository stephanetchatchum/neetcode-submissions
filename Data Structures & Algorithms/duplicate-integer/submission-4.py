class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new_arr = set()
        for n in nums:
            if n in new_arr:
                return True
            else: 
                new_arr.add(n)
        return False