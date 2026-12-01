class Solution:
    def minCost(self, n: int, cuts: List[int]) -> int:
        positions = [0] + sorted(cuts) + [n]
        memo = {}

        # dp[l][r] = the minimum total cost of performing all required cuts strictly between indices l and r, 
        # where l and r represent the boundaries of the current stick.
        ''' recurrence relation 
        
        dp[l][r] = min(dp[l][k] + dp[k][r] + cost(l,k,r))
        cost(l,k,r) = cost(r) - cost(l)
        
        '''
        def dp(l,r):
            if l+1 == r:
                return 0
            if (l,r) in memo:
                return memo[(l,r)]
            
            ans = float("inf")
            for k in range(l+1, r):
                cost = positions[r] - positions[l]
                ans = min(ans, cost + dp(l, k) + dp(k, r))

            memo[(l,r)] = ans        
            return ans
        
        return dp(0, len(positions) - 1)
