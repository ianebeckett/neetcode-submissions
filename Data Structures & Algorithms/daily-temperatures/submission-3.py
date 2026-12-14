class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        n = len(temperatures)
        result = [0] * n
        for j in range(n):
            while len(stack) and temperatures[j] > stack[-1][0]:
                _, i = stack.pop()
                result[i] = j - i
            stack.append((temperatures[j], j))
        return result