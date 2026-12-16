from typing import List

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # Build Trie
        trie = {}
        for word in words:
            node = trie
            for char in word:
                node = node.setdefault(char, {})
            node["$"] = word          # mark end of word

        rows, cols = len(board), len(board[0])
        result = []

        def dfs(r: int, c: int, node: dict) -> None:
            char = board[r][c]
            if char not in node:
                return

            next_node = node[char]
            word_match = next_node.pop("$", False)
            if word_match:
                result.append(word_match)

            # Mark as visited
            board[r][c] = "#"

            for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                    dfs(nr, nc, next_node)

            # Backtrack
            board[r][c] = char

            # Optional optimization: prune empty nodes
            if not next_node:
                node.pop(char)

        for i in range(rows):
            for j in range(cols):
                if board[i][j] in trie:
                    dfs(i, j, trie)

        return result