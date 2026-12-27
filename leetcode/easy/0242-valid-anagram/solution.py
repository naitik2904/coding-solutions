class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
            
        n = len(s)
        freq = [0] * 26

        for i in range(0, n):

            freq[ord(s[i]) - ord('a')] += 1
            freq[ord(t[i]) - ord('a')] -= 1
        
        if not any(freq):
            return True
        
        return False