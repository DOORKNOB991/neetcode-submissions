class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # answer = [0,0]
        # l = len(nums)
        # for i in range(l):
        #     for j in range(i+1, l):
        #        if nums[i] + nums[j] == target:
        #             answer = [i,j]
        
        # return answer
        seen = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen:
                return [seen[diff], i]
            seen[n] = i #{"value": index}
        return 



        