class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}
        n = len(nums)

        def dp(i, remaining):
            if i > n:
                return 0
            if i == n:
                if remaining == 0:
                    return 1
                else:
                    return 0

            if (i, remaining) in memo:
                return memo[(i, remaining)]
            
            ret = dp(i+1, remaining - nums[i]) + dp(i+1, remaining + nums[i])

            memo[(i,remaining)] = ret
            return ret

        return dp(0, target)