class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        elif len(s) == 1:
            return 1
        l, r = 0, 1
        substr = [s[l]]
        maxlen = 0
        while r < len(s):
            while s[r] in substr:
                l += 1
                substr = s[l:r]
            r += 1
            substr = s[l:r]
            maxlen = max(len(substr), maxlen)
        return maxlen