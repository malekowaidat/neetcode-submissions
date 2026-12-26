class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracketmap = {'(':')', '{':'}', '[':']'}
        
        for char in s:
            if char in bracketmap:
                stack.append(char)
            elif (not stack) or bracketmap[stack.pop()] != char:
                return False

        if not stack:  
            return True
        else:
            return False