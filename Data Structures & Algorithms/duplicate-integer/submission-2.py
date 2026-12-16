class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # for i in nums:
        #     if nums.count(numsi) > 1:
        #         return False

        # return True
        if len(set(nums)) != len(nums):
            return True
        return False
        