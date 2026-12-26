class Solution(object):
    def totalNQueens(self, n):
        cols = set()
        pos_diag = set()  # r + c (anti-diagonals)
        neg_diag = set()  # r - c (main diagonals)
        
        def backtrack(r):
            # Base case: all n queens placed validly; count 1 complete solution
            if r == n:
                return 1
            
            count = 0
            for c in range(n):
                if c in cols or (r + c) in pos_diag or (r - c) in neg_diag:
                    continue
                
                # Place queen
                cols.add(c)
                pos_diag.add(r + c)
                neg_diag.add(r - c)
                
                # Accumulate valid configurations from subsequent rows
                count += backtrack(r + 1)
                
                # Backtrack: remove queen
                cols.remove(c)
                pos_diag.remove(r + c)
                neg_diag.remove(r - c)
                
            return count
            
        return backtrack(0)
