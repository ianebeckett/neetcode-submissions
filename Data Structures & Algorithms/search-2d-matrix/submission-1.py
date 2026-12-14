class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        top, bot = 0, len(matrix) - 1
        while top < bot:
            mid = top + (bot - top) // 2
            if matrix[mid][0] == target:
                return True
            elif matrix[mid][0] < target:
                if matrix[mid][-1] == target:
                    return True
                elif matrix[mid][-1] < target:
                    top = mid + 1
                elif matrix[mid][-1] > target:
                    bot = mid
                    top = mid
                    break
            elif matrix[mid][0] > target:
                bot = mid

        row = top

        l, r = 0, len(matrix[row]) - 1
        while l < r:
            mid = l + (r - l) // 2
            if matrix[row][mid] == target:
                return True
            elif matrix[row][mid] < target:
                l = mid + 1
            elif matrix[row][mid] > target:
                r = mid

        col = l

        return matrix[row][col] == target