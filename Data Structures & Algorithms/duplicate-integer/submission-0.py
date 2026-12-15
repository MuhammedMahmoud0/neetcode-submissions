class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        m = set(nums)
        return False if len(m) == len(nums) else True
