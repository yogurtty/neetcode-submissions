class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        memo = {}
        memo[-1] = 0
        memo[0] = nums[0]
        memo[1] = nums[1]
        for i, num in enumerate(nums):
            if i not in memo:
                memo[i] = max(memo[i-2], memo[i-3])
                memo[i] += num
        return max(memo[len(nums)-1], memo[len(nums)-2])



            


        