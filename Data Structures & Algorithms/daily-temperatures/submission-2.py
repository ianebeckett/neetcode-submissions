class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)
        result = [0] * n
        for j in range(n):
            while len(stack) and temperatures[j] > stack[-1][0]:
                i = stack[-1][1]
                result[i] = j - i
                _ = stack.pop()
            stack.append((temperatures[j], j))
        return result