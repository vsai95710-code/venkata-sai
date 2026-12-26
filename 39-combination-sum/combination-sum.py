class Solution(object):
    def combinationSum(self, candidates, target):
        candidates.sort()
        res = []
        
        def backtrack(start, remaining, path):
            # Base case: exact target sum reached
            if remaining == 0:
                res.append(list(path))
                return
            
            for i in range(start, len(candidates)):
                num = candidates[i]
                # Pruning: since candidates is sorted, no subsequent number can fit
                if num > remaining:
                    break
                
                path.append(num)
                # Pass `i` (not `i + 1`) because the same number can be reused
                backtrack(i, remaining - num, path)
                path.pop()  # Backtrack to try the next candidate
                
        backtrack(0, target, [])
        return res
