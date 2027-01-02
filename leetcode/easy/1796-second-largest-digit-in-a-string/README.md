# Second Largest Digit in a String

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an alphanumeric string `s`, return *the **second largest** numerical digit that appears in* `s` *, or* `-1` *if it does not exist*.

An **alphanumeric** string is a string consisting of lowercase English letters and digits.

 

Original
Python3
 **Example 1:** 

```
Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.

```

 **Example 2:** 

```
Input: s = "abc1111"
Output: -1
Explanation: The digits that appear in s are [1]. There is no second largest digit. 

```

 

 **Constraints:** 

- `1 <= s.length <= 500`
- `s` consists of only lowercase English letters and digits.

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 96.51%)  
**Memory:** 19.4 MB (beats 17.16%)  
**Submitted:** 2027-01-02T15:15:11.993Z  

```py
class Solution:
    def secondHighest(self, s: str) -> int:
        n = len(s)
        first = -1
        second = -1

        for ch in s:

            if(ch.isdigit()):

                num = ord(ch) - ord('0')

                if(num > first):
                    second = first
                    first = num

                elif(num < first and num > second):
                    second = num
        
        return second
```

---

[View on LeetCode](https://leetcode.com/problems/second-largest-digit-in-a-string/)