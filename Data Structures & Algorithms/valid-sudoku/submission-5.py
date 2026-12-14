class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        def isValidSection(cells: List[str]) -> bool:
            occupied_cells = [cell for cell in cells if cell != '.']
            unique_cells = set(occupied_cells)
            return len(occupied_cells) == len(unique_cells)
        
        cols = zip(*board)

        top_lefts: List[List[int]] = [
            [r, c]
            for r in map(
                lambda x: x * 3,
                range(3)
            )
            for c in map(
                lambda x: x * 3,
                range(3)
            )
        ]
        
        squares: List[List[str]] = [
            [
                board[r + dr][c + dc]
                for dr in range(3)
                for dc in range(3)
            ]
            for r, c in top_lefts
        ]

        return (
            all(
                isValidSection(row) for row in board
            )
            and all(
                isValidSection(col) for col in cols
            )
            and all(
                isValidSection(square) for square in squares
            )
        )