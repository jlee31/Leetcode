class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        n = len(nums)
        memo = {}

        def dp(i, remaining):
            if remaining == 0:
                return True
            if remaining < 0 or i >= n:
                return False
            if (i, remaining) in memo:
                return memo[(i, remaining)]

            if nums[i] - remaining == 0:
                return True
            else:
                ret = dp(i+1, remaining-nums[i]) or dp(i+1, remaining)
                memo[(i, remaining)] = ret
                return ret

        total = sum(nums)

        if total % 2 != 0:
            return False

        return dp(0, total // 2)
        