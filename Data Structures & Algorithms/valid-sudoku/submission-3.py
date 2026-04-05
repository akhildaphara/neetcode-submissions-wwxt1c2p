class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        squares = self.validate(board)
        return squares

    def validate(self, board):
        squares = {x: set() for x in range(9)}
        cols = {x: set() for x in range(9)}
        rows = {x: set() for x in range(9)}
        for r in range(9):
            for c in range(9):
                ch = board[r][c]
                if ch == ".":
                    continue
                
                if ch in rows[r]:
                    return False
                if ch in cols[c]:
                    return False
                
                group = (r//3) * 3 + c//3
                values = squares[group]
                if ch in values:
                    return False
                
                rows[r].add(ch)
                cols[c].add(ch)
                squares[group].add(ch)
        return True

        