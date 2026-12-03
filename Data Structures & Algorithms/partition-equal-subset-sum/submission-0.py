class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)

        memo = {}

        def dp(i, remaining):
            if i >= n:
                return False
            if nums[i] - remaining == 0:
                return True
            if (i, remaining) in memo:
                return memo[(i, remaining)]
            
            ret = dp(i+1, remaining - nums[i]) or dp(i+1, remaining)
            memo[(i, remaining)] = ret
            return ret
        
        s = sum(nums)
        if s % 2 != 0:
            return False
        return dp(0, s//2)