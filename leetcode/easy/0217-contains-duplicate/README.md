# Contains Duplicate

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer array `nums`, return `true` if any value appears **at least twice** in the array, and return `false` if every element is distinct.

 

Original
Python3
 **Example 1:** 

 **Input:** nums = [1,2,3,1]

 **Output:** true

 **Explanation:** 

The element 1 occurs at the indices 0 and 3.

 **Example 2:** 

 **Input:** nums = [1,2,3,4]

 **Output:** false

 **Explanation:** 

All elements are distinct.

 **Example 3:** 

 **Input:** nums = [1,1,1,3,3,4,3,2,4,2]

 **Output:** true

 

 **Constraints:** 

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Solution

**Language:** Python  
**Runtime:** 17 ms (beats 54.76%)  
**Memory:** 33.2 MB (beats 33.42%)  
**Submitted:** 2026-12-27T07:45:34.266Z  

```py
class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        n = len(nums)
        s = set()

        for num in nums:
            if num in s:
                return True
            s.add(num)
        
        return False

```

---

[View on LeetCode](https://leetcode.com/problems/contains-duplicate/)