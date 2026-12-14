class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c == '[' or c == '(' or c == '{':
                stack.append(c)
                continue
            if len(stack) == 0:
                return False
            t = stack.pop()
            if c == ']' and t != '[':
                return False
            elif c == ')' and t != '(':
                return False
            elif c == '}' and t != '{':
                return False
        return len(stack) == 0