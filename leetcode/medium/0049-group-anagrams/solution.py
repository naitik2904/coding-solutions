class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        n = len(str)
        map = {}

        for str in strs:

            arr = sorted(str)

            word = ''.join(arr)

            if word not in map:
                map[word] = []
            
            map[word].append(str)

        return list(map.values())