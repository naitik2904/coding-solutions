class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        n = len(nums)
        i = k = 0

        while(i < n):

            if(nums[i] != val):
                nums[k] = nums[i]
                k += 1
            i += 1
        
        return k
