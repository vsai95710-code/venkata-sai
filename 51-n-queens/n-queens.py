class Solution(object):
    def solveNQueens(self, n):
        cols = set()
        pos_diag = set()  # r + c (anti-diagonals: bottom-left to top-right)
        neg_diag = set()  # r - c (main diagonals: top-left to bottom-right)
        
        res = []
        board = [["."] * n for _ in range(n)]
        
        def backtrack(r):
            # Base case: all n queens have been placed validly
            if r == n:
                res.append(["".join(row) for row in board])
                return
            
            for c in range(n):
                if c in cols or (r + c) in pos_diag or (r - c) in neg_diag:
                    continue
                
                # Place queen
                cols.add(c)
                pos_diag.add(r + c)
                neg_diag.add(r - c)
                board[r][c] = "Q"
                
                # Move to the next row
                backtrack(r + 1)
                
                # Backtrack: remove queen and unmark sets
                cols.remove(c)
                pos_diag.remove(r + c)
                neg_diag.remove(r - c)
                board[r][c] = "."
                
        backtrack(0)
        return res
