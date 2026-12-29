class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""

        tFrq = Counter(t)
        windowCount = Counter()
        start, end = 0, 0
        have = 0
        l = 0
        for r in range(len(s)):
            windowCount[s[r]] += 1
            if s[r] in tFrq and windowCount[s[r]] <= tFrq[s[r]]:
                have += 1
            while have == len(t):
                if not end or end - start > r - l + 1:
                    start, end = l, r + 1
                windowCount[s[l]] -= 1
                if s[l] in tFrq and windowCount[s[l]] < tFrq[s[l]]:
                    have -= 1    
                l += 1
        return s[start:end]