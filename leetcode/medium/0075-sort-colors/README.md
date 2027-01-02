# Sort Colors

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an array `nums` with `n` objects colored red, white, or blue, sort them **in-place** so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function.

 

Original
Python3
 **Example 1:** 

 **Input:** nums = [2,0,2,1,1,0]

 **Output:** [0,0,1,1,2,2]

 **Explanation:** 

The array has two 0s, two 1s, and two 2s. Sorting them in-place places all 0s first, then all 1s, then all 2s.

 **Example 2:** 

 **Input:** nums = [2,0,1]

 **Output:** [0,1,2]

 **Explanation:** 

The array has one each of 0, 1, and 2, arranged in-place in the order 0, 1, 2.

 

 **Constraints:** 

- `n == nums.length`
- `1 <= n <= 300`
- `nums[i]` is either 0, 1, or 2.

 

 **Follow up:**  Could you come up with a one-pass algorithm using only constant extra space?

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.5 MB (beats 5.27%)  
**Submitted:** 2027-01-02T16:34:57.534Z  

```py
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        low = mid = 0
        high = n - 1

        while(mid <= high):

            if(nums[mid] == 0):
                nums[low], nums[mid] = nums[mid], nums[low]
                mid += 1
                low += 1
            
            elif(nums[mid] == 1):
                mid += 1
            
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1
        
```

---

[View on LeetCode](https://leetcode.com/problems/sort-colors/)