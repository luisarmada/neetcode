class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rowCount = len(board)
        colCount = len(board[0])
        mRows = [{} for _ in range(rowCount)]
        mCols = [{} for _ in range(colCount)] 
        mGrids = [{} for _ in range(9)]

        for row in range(rowCount):
            for col in range(colCount):
                cell = board[row][col]

                if cell == ".":
                    continue
                
                grid = (row // 3) * 3 + (col // 3)

                print("Row: " + str(row) + ", Col: " + str(col) + ", Grid: " + str(grid))
                if cell in mRows[row] or cell in mCols[col] or cell in mGrids[grid]:
                    return False
                
                mRows[row][cell] = True
                mCols[col][cell] = True
                mGrids[grid][cell] = True
        
        return True
        