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