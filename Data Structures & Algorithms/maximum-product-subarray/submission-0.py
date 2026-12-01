class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxP = resultP = minP = nums[0]

        for i in range(1, len(nums)):
            candidates = (maxP * nums[i], minP * nums[i], nums[i])
            maxP = max(candidates)
            minP = min(candidates)
            resultP = max(resultP, maxP)
        return resultP    
        