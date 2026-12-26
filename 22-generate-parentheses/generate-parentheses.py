class Solution(object):
    def generateParenthesis(self, n):
        res = []
        
        def backtrack(open_count, close_count, path):
            # Base case: all n pairs have been placed
            if len(path) == 2 * n:
                res.append("".join(path))
                return
            
            # We can add an opening bracket if we haven't used all n
            if open_count < n:
                path.append("(")
                backtrack(open_count + 1, close_count, path)
                path.pop()
                
            # We can add a closing bracket only if it matches an unclosed opening bracket
            if close_count < open_count:
                path.append(")")
                backtrack(open_count, close_count + 1, path)
                path.pop()
                
        backtrack(0, 0, [])
        return res
