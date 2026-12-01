class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [nums[0]]
        postfix = [nums[-1]] * len(nums)

        for i in range(1, len(nums)):
            prefix.append(prefix[i-1] * nums[i])

        for i in range(len(nums) -2, -1, -1):
            postfix[i] = postfix[i+1] * nums[i]

        result = []
        for i in range(len(nums)):
            pre,post = 1,1
            if i > 0:
                pre = prefix[i-1]
            if i < len(nums) -1:
                post = postfix[i+1]    
            result.append(pre*post)
        return result          