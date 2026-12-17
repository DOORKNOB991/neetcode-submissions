class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # for i in nums:
        #     if nums.count(numsi) > 1:
        #         return False

        # return True
        # if len(set(nums)) != len(nums):
        #     return True
        # return False
        
        seen = set()
        for n in nums:
            if n in seen:
                return True
            seen.add(n)
        return False