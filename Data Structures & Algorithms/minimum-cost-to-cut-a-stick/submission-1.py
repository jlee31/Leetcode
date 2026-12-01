class Solution:
    def minCost(self, n: int, cuts: List[int]) -> int:
        costs = [0] + sorted(cuts) + [n]
        memo = {}

        def dp(l,r):
            if l+1 == r:
                return 0
            if (l,r) in memo:
                return memo[(l,r)]
            
            ans = float("inf")
            for k in range(l+1, r):
                cost = costs[r] - costs[l]
                ans = min(ans, cost + dp(l, k) + dp(k, r))

            memo[(l,r)] = ans        
            return ans
        
        return dp(0, len(costs) - 1)
