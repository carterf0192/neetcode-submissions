from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # rows
        for row in board:
            seen = set()
            for cell in row:
                if cell == ".":
                    continue
                if cell not in seen:
                    seen.add(cell)
                else:
                    return False

        # columns
        for column in range(9): 
            seen = set()
            for row in range(9):
                cell = board[row][column]
                if cell == ".":
                    continue 
                if cell not in seen:
                    seen.add(cell)
                else:
                    return False

        # 3x3 cells
        groups = defaultdict(set)
        for r in range(9):
            for c in range(9):
                cell = board[r][c]
                if cell == ".":
                    continue
                key = (r // 3, c // 3)
                if cell in groups[key]:
                    return False
                else:
                    groups[key].add(cell)
        return True

        
