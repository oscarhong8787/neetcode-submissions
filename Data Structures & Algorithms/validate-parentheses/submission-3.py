class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in range(len(s)):
            if s[i] == "[" or s[i] == "{" or s[i] == "(":
                stack.append(s[i])
            else:
                if stack == []: return False
                char = stack.pop()
                if s[i] =="]":
                    if char != "[":
                        return False
                if s[i] =="}":
                    if char != "{":
                        return False
                if s[i] ==")":
                    if char != "(":
                        return False
        if stack != []: return False
        return True