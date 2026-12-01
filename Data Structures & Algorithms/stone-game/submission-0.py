class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        cache = {}
        
        def memo(l,r):
            if l == r:
                return piles[l]
            if (l,r) in cache:
                return cache[(l,r)]
            
            ans = max(piles[r] - memo(l,r-1), piles[l] - memo(l+1, r))
            cache[(l,r)] = ans
            return ans
        
        return memo(0, len(piles) - 1) > 0