class Solution(object):
    def solveSudoku(self, board):
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty_cells = []
        
        # Pre-populate sets with initial digits and collect all empty cell coordinates
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == '.':
                    empty_cells.append((r, c))
                else:
                    rows[r].add(val)
                    cols[c].add(val)
                    boxes[(r // 3) * 3 + (c // 3)].add(val)
                    
        def backtrack(idx):
            # Base case: all empty cells have been filled validly
            if idx == len(empty_cells):
                return True
            
            r, c = empty_cells[idx]
            box_idx = (r // 3) * 3 + (c // 3)
            
            for digit in "123456789":
                if digit not in rows[r] and digit not in cols[c] and digit not in boxes[box_idx]:
                    # Place digit
                    board[r][c] = digit
                    rows[r].add(digit)
                    cols[c].add(digit)
                    boxes[box_idx].add(digit)
                    
                    # Recurse to the next empty cell
                    if backtrack(idx + 1):
                        return True
                    
                    # Backtrack: undo placement if it led to a dead end
                    board[r][c] = '.'
                    rows[r].remove(digit)
                    cols[c].remove(digit)
                    boxes[box_idx].remove(digit)
                    
            return False
            
        backtrack(0)
