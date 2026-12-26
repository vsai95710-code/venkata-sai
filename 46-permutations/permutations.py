class Solution(object):
    def permute(self, nums):
        res = []
        used = [False] * len(nums)
        
        def backtrack(path):
            # Base case: all elements have been placed into the current permutation
            if len(path) == len(nums):
                res.append(list(path))
                return
            
            for i in range(len(nums)):
                if used[i]:
                    continue
                
                # Choose element
                used[i] = True
                path.append(nums[i])
                
                # Explore remaining positions
                backtrack(path)
                
                # Backtrack: undo choice
                path.pop()
                used[i] = False
                
        backtrack([])
        return res
