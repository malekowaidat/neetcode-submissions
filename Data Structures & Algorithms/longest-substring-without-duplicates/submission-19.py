class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        substr = set()
        maxlen = 0
        for r in range(len(s)):
            while s[r] in substr:
                substr.remove(s[l])
                l += 1
            substr.add(s[r])
            maxlen = max(r - l + 1, maxlen)
        return maxlen