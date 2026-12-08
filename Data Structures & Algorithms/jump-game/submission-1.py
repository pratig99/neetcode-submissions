class Solution:
    def canJump(self, nums: List[int]) -> bool:
        memo = {}
        def dfs(index):
            if index >= len(nums):
                return False

            if index == len(nums) - 1:
                return True

            if index in memo:
                return memo[index]    

            canJump = False
            for jump in range(1, nums[index] + 1):
                canJump = canJump | dfs(index + jump)

            memo[index] = canJump
            return canJump

        return dfs(0)        
        