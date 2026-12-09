from typing import List

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        ROWS, COLS = len(matrix), len(matrix[0])
        
        # Track whether the first row / first column originally contain zeros
        rowZero = False
        
        # Use first row and first column as markers
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0          # mark column
                    if r > 0:
                        matrix[r][0] = 0      # mark row
                    else:
                        rowZero = True
        
        # Zero out cells based on markers (skip first row/col for now)
        for r in range(1, ROWS):
            for c in range(1, COLS):
                if matrix[0][c] == 0 or matrix[r][0] == 0:
                    matrix[r][c] = 0
        
        # Zero out the first column if needed
        if matrix[0][0] == 0:
            for r in range(ROWS):
                matrix[r][0] = 0
        
        # Zero out the first row if needed
        if rowZero:
            for c in range(COLS):
                matrix[0][c] = 0