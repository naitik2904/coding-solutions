# Maximum Subarray

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array `nums`, find the subarray with the largest sum, and return *its sum*.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.

```

 **Example 2:** 

```
Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.

```

 **Example 3:** 

```
Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.

```

 

 **Constraints:** 

- `1 <= nums.length <= 105`
- `-104 <= nums[i] <= 104`

 

 **Follow up:** If you have figured out the `O(n)` solution, try coding another solution using the **divide and conquer** approach, which is more subtle.

## Solution

**Language:** Python  
**Runtime:** 29 ms (beats 78.88%)  
**Memory:** 31.5 MB (beats 10.19%)  
**Submitted:** 2027-01-01T08:13:43.402Z  

```py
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
        
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-subarray/)