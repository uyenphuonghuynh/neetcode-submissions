class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        visited = set()

        def dfs(x, y, i):
            if i >= len(word):
                return True
            if (x, y) in visited:
                return 
            if x < 0 or x >= rows or y < 0 or y >= cols:
                return 
            visited.add((x, y))
            if board[x][y] == word[i]:
                dir = [(-1, 0), (1, 0), (0, 1), (0, -1)]
                for nr, nc in dir:
                    if dfs(x+nr, y+nc, i+1):
                        visited.remove((x, y))
                        return True
            visited.remove((x, y))
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False
        

                

                    
