class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # top down
        nums = [1] + nums + [1]

        # Define dp[l][r] as the maximum coins we can obtain by bursting every balloon strictly between 
        # indices l and r, while keeping the boundary balloons intact.

        max_coins = 0

        memo = {}

        def dp(l,r):
            if l + 1 == r:
                return 0
            if (l, r) in memo:
                return memo[(l, r)]

            ans = 0

            for k in range(l + 1, r):
                coins = nums[l] * nums[k] * nums[r]
                coins += dp(l, k) + dp(k, r)
                ans = max(ans, coins)

            memo[(l, r)] = ans
            return ans
        
        return dp(0,len(nums)-1)