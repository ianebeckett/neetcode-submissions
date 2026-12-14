class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols  = defaultdict(set)
        boxes = defaultdict(set)
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == '.': continue
                if (val in rows[c]
                    or val in cols[r]
                    or val in boxes[(r//3, c//3)]):
                    return False 
                rows[c].add(val)
                cols[r].add(val)
                boxes[(r//3, c//3)].add(val)
        return True