class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = 0

        for i in range(0, n):
            if(nums[i] != 0):
                nums[k], nums[i] = nums[i], nums[k]
                k += 1
