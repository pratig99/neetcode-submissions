class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #find the min/pivot

        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        pivot = left

        nl, nr = 0, 0

        if target > nums[-1]:
            nl = 0
            nr = pivot - 1

        else:
            nl = pivot
            nr = len(nums) - 1

        while nl <= nr:
            mid = (nl + nr) // 2

            if nums[mid] == target:
                return mid

            if nums[mid] > target:
                nr = mid - 1
            else:
                nl = mid + 1

        return -1                                    


