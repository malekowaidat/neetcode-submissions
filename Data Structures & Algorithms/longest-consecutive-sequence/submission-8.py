class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        count = 0
        max = count
        for num in nums:
            if num - 1 not in s:
                val = num
                count = 1
                while val + 1 in s:
                    val += 1
                    count += 1
                if count > max:
                    max = count
        return max