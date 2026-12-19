class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo = {}
        def recur(cos: List[int]) -> int:
            if tuple(cos) in memo:
                return memo[tuple(cos)]
            if len(cos) < 2:
                memo[tuple(cos)] = 0
                return 0
            left = recur(cos[:-2]) 
            left += cos[-2]
            right = recur(cos[:-1])
            right += min(cos[-1], cos[-2])
            memo[tuple(cos)] = min(left, right)
            return memo[tuple(cos)]
            
        return recur(cost)