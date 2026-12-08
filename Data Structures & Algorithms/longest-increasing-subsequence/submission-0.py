class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        memo = {}
        def dfs(index):

            if index in memo:
                return memo[index]

            best = 1
            for j in range(index+1, len(nums)):
                if nums[j] > nums[index]:
                    best = max(best, 1+ dfs(j))
            memo[index] = best
            return best        

        result = float('-inf')
        for n in range(len(nums)):
            result = max(result, dfs(n))

        return result    

        