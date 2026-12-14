class Solution:
    def isValid(self, s: str) -> bool:
        
        def is_open(c):
            return c == '(' or c == '[' or c == '{'

        def is_matching(s, t):
            return (
            (s == '(' and t == ')')
            or ( t ==  '(' and s == ')')

            or ( s ==  '[' and t == ']')
            or ( t ==  '[' and s == ']')

            or ( s ==  '{' and t == '}')
            or ( t ==  '{' and s == '}')
            )

        stack = []
        for ch in s:
            if is_open(ch):
                stack.append(ch)
            else:
                if len(stack) == 0 or not is_matching(ch, stack.pop()):
                    return False
                    
        return len(stack) == 0