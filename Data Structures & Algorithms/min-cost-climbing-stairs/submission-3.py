class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = {}
        def recur(cos: int) -> int:
            if cos in memo:
                return memo[cos]
            if cos < 2:
                memo[cos] = 0
                return 0
            left = recur(cos-2) 
            left += cost[cos-2]
            right = recur(cos-1)
            right += min(cost[cos-1], cost[cos-2])
            memo[cos] = min(left, right)
            return memo[cos]
            
        return recur(len(cost))