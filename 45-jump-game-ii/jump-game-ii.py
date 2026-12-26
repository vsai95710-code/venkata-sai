class Solution(object):
    def jump(self, nums):
        jumps = 0
        current_end = 0
        farthest = 0
        
        # Stop at len(nums) - 2 because once we reach or pass the last index, no more jumps are needed
        for i in range(len(nums) - 1):
            # Update the farthest index reachable from the current jump window
            farthest = max(farthest, i + nums[i])
            
            # Reached the end of the current jump's range; commit to a new jump
            if i == current_end:
                jumps += 1
                current_end = farthest
                
                # Optional early exit if the last index is already within reach
                if current_end >= len(nums) - 1:
                    break
                    
        return jumps
