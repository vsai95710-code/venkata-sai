class Solution(object):
    def convert(self, s, numRows):
        if numRows == 1 or numRows >= len(s):
            return s
            
        rows = [''] * numRows
        curr_row = 0
        step = 1
        
        for char in s:
            rows[curr_row] += char
            
            # Reverse direction at the top or bottom boundary
            if curr_row == 0:
                step = 1
            elif curr_row == numRows - 1:
                step = -1
                
            curr_row += step
            
        return ''.join(rows)
