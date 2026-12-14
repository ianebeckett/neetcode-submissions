class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)
        result = [0] * n
        for j in range(n):
            if j == 0:
                stack.append((temperatures[j], j))
                continue
            while len(stack) and temperatures[j] > stack[-1][0]:
                i = stack[-1][1]
                result[i] = j - i
                _ = stack.pop()
            stack.append((temperatures[j], j))
        
        greatest = None
        while len(stack):
            tj, j = stack.pop()
            if greatest and greatest[0] > tj:
                result[j] = greatest[1] - j
            else:
                result[j] = 0
                greatest = (tj, j)

        return result