# Majority Element

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array `nums` of size `n`, return *the majority element*.

The majority element is the element that appears more than `⌊n / 2⌋` times. You may assume that the majority element always exists in the array.

 

Original
Python3
 **Example 1:** 

```
Input: nums = [3,2,3]
Output: 3

```

 **Example 2:** 

```
Input: nums = [2,2,1,1,1,2,2]
Output: 2

```

 

 **Constraints:** 

- `n == nums.length`
- `1 <= n <= 5 * 104`
- `-109 <= nums[i] <= 109`
- The input is generated such that a majority element will exist in the array.

 

 **Follow-up:** Could you solve the problem in linear time and in `O(1)` space?

## Solution

**Language:** Python  
**Runtime:** 8 ms (beats 84.07%)  
**Memory:** 21.3 MB (beats 85.85%)  
**Submitted:** 2026-12-29T09:18:33.362Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/majority-element/)