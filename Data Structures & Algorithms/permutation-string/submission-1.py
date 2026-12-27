class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        r = len(s1) - 1
        s1Frq = Counter(s1)
        windowFrq = Counter(s2[l:r])
        while r < len(s2):
            windowFrq[s2[r]] += 1
            if s1Frq == windowFrq:
                return True
            windowFrq[s2[l]] -= 1
            l += 1
            r += 1
        return False

