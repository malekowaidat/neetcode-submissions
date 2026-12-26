class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return False

        stack = []
        for i in range(len(s)):
            if s[i] == "{" or s[i] == "[" or s[i] == "(":
                stack.append(s[i])
            elif not stack:
                return False
            elif s[i] == "}" and stack[-1] != "{":
                return False
            elif s[i] == "]" and stack[-1] != "[":
                return False
            elif s[i] == ")" and stack[-1] != "(":
                return False
            else:
                stack.pop()

        if not stack:  
            return True
        else:
            return False