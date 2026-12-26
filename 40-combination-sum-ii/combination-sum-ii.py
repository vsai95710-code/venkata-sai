class Solution(object):
    def combinationSum2(self, candidates, target):
        candidates.sort()
        res = []
        
        def backtrack(start, remaining, path):
            if remaining == 0:
                res.append(list(path))
                return
            
            for i in range(start, len(candidates)):
                # Skip duplicate values at the same tree level to avoid duplicate combinations
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                
                num = candidates[i]
                # Pruning: since candidates is sorted, no subsequent number can fit
                if num > remaining:
                    break
                
                path.append(num)
                # Pass `i + 1` because each element can only be used once
                backtrack(i + 1, remaining - num, path)
                path.pop()
                
        backtrack(0, target, [])
        return res
