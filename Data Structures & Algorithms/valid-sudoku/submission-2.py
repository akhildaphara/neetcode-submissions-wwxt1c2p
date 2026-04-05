class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # for row in board:
        #     if self.isUnique(row):
        #         continue
        #     else:
        #         return False
        # for col in self.getListOfCols(board):
        #     if self.isUnique(col):
        #         continue
        #     else:
        #         return False
        squares = self.validate(board)
        return squares


    def isUnique(self, l:List[str]):
        seen = set()
        for char in l:
            if char == ".":
                continue
            if char in seen:
                return False
            seen.add(char)
        return True
    
    def getListOfCols(self, board:List[List[str]]):
        cols = []
        for i in range(0, 9):
            cols.append([board[x][i] for x in range(0,9)])
        return cols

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

        