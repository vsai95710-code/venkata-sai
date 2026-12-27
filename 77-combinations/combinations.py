class Solution(object):
    def combine(self, n, k):
        res = []
        
        def backtrack(start, path):
            if len(path) == k:
                res.append(list(path))
                return
            
            need = k - len(path)
            max_start = n - need + 1
            
            for i in range(start, max_start + 1):
                path.append(i)
                backtrack(i + 1, path)
                path.pop()
                
        backtrack(1, [])
        return res
