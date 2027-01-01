class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        maxSum = float("-inf")
        sum = 0

        for num in nums:
            sum +=num
            maxSum = max(maxSum,sum)
            
            if(sum < 0):
                sum = 0
        
        return maxSum
        