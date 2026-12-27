class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if not s:
            return 0

        l = 0
        maxWindow = 1
        charFreqs = Counter()
        for r in range(len(s)):
            charFreqs[s[r]] += 1
            maxFreq = max(charFreqs.values())
            windowLen = r - l + 1
            if windowLen - maxFreq > k:
                charFreqs[s[l]] -= 1
                l += 1
                windowLen = r - l + 1
            maxWindow = max(windowLen, maxWindow)
        return maxWindow