class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows, cols = len(matrix), len(matrix[0])
        self.prefix = [[0] * cols for _ in range(rows)] 

        for row in range(rows):
            for col in range(cols):
                above = 0 if row == 0 else self.prefix[row-1][col]
                left = 0 if col == 0 else self.prefix[row][col - 1]
                overlap = 0 if row == 0 or col == 0 else self.prefix[row - 1][col - 1]

                self.prefix[row][col] = matrix[row][col] + above + left - overlap

        print(self.prefix)

                

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:

        fullregion = self.prefix[row2][col2]
        upperregion = 0 if row1 == 0 else self.prefix[row1-1][col2]
        leftregion = 0 if col1 == 0 else self.prefix[row2][col1-1]
        overlap = 0 if (row1 == 0 or col1 == 0) else self.prefix[row1-1][col1-1]

        print(fullregion)
        print(upperregion)
        print(leftregion)
        print(overlap)
        return fullregion - ((upperregion + leftregion) - overlap)
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)