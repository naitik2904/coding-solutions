class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        freq = Counter(nums)

        sorted_freq = sorted(freq, key=freq.get, reverse=True)

        return sorted_freq[0:k]
        