class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        
        def dfs(i: int, j: int, k: int) -> bool:
            # Base cases
            if k == len(word):
                return True
            if (i < 0 or i >= m or j < 0 or j >= n or 
                board[i][j] != word[k]):
                return False
            
            # Mark as visited
            temp = board[i][j]
            board[i][j] = '#'
            
            # Explore 4 directions
            found = (dfs(i + 1, j, k + 1) or
                     dfs(i - 1, j, k + 1) or
                     dfs(i, j + 1, k + 1) or
                     dfs(i, j - 1, k + 1))
            
            # Backtrack (restore)
            board[i][j] = temp
            return found
        
        # Try every starting cell
        for i in range(m):
            for j in range(n):
                if dfs(i, j, 0):
                    return True
        return False