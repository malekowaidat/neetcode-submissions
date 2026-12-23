class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        count = 0
        longestseq = count
        for num in s:
            if num - 1 not in s:
                count = 1
                while num + count in s:
                    count += 1
                longestseq = max(longestseq, count)
        return longestseq