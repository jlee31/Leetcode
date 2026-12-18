#
# @lc app=leetcode id=877 lang=python3
#
# [877] Stone Game
#

# @lc code=start
class Solution:
    def stoneGame(self, piles: list[int]) -> bool:

        cache = {}

        def dp(l,r):
            if l == r:
                return piles[l]

            if (l,r) in cache:
                return cache[(l,r)]

            ans = 0

            

                # recurrence:
                # dp[l][r] = max(piles[l] - dp(l+1, r)
                #                piles[r] - dp(l, r-1)) 

            ans = max(
                    piles[l] - dp(l+1, r),
                    piles[r] - dp(l, r-1)
                )


            cache[(l,r)] = ans
            return ans

        if dp(0, len(piles) - 1) > 0:
            return True
        else:
            return False
# @lc code=end

