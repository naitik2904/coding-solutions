class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        freq = ans = 0

        for num in nums:

            if(freq == 0):
                ans = num
            
            if(ans == num):
                freq += 1
            else:
                freq -= 1

        return ans