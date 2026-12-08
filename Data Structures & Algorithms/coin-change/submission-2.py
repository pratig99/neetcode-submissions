class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        memo = {}
        
        def dfs(remain):
            
            if remain < 0:
                return float('inf')

            if remain == 0:
                return 0

            if remain in memo:
                return memo[remain]

            best = float('inf')

            for c in coins:
                best = min(best, 1+ dfs(remain - c))
                memo[remain] = best 
                
            return memo[remain]            

        result = dfs(amount)

        if result != float('inf'):
            return result
        else:
            return -1    
        
        