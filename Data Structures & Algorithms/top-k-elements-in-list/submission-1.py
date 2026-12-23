class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        arr = [0] * k
        d = {}
        karr = []
        for num in nums:
            if num not in d:
                d[num] = 1
            else:
                d[num] += 1
        for i in range(k):
            karr.append(max(d, key=d.get))
            d.pop(max(d, key=d.get))
        return karr