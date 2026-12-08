class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        #xor
        xor = len(nums)

        for i, num in enumerate(nums):
            result = i ^ num
            xor = result ^ xor

        return xor             
        