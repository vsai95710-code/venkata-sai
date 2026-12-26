class Solution(object):
    def canJump(self, nums):
        max_reach = 0
        last_index = len(nums) - 1
        
        for i, jump in enumerate(nums):
            # If the current index is beyond the farthest point we can reach, we are stuck
            if i > max_reach:
                return False
            
            # Update the farthest reachable index
            max_reach = max(max_reach, i + jump)
            
            # Early exit as soon as the last index is reachable
            if max_reach >= last_index:
                return True
                
        return True
