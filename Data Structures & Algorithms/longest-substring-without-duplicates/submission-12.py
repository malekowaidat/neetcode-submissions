class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        elif len(s) == 1:
            return 1

        substr = set()
        maxlen = 0
        j = 0
        for i in range(len(s)):
            if s[i] not in substr:
                substr.add(s[i])
                maxlen = max(maxlen, len(substr))
            else:
                while s[j] != s[i]:
                    substr.remove(s[j])
                    j += 1
                j += 1
        return maxlen