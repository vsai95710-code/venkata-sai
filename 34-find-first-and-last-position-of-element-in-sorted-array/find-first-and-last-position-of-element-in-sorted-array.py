class Solution(object):
    def searchRange(self, nums, target):
        def findBound(is_first):
            left, right = 0, len(nums) - 1
            bound = -1
            
            while left <= right:
                mid = (left + right) // 2
                
                if nums[mid] == target:
                    bound = mid
                    if is_first:
                        # Keep searching left half for an earlier occurrence
                        right = mid - 1
                    else:
                        # Keep searching right half for a later occurrence
                        left = mid + 1
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
                    
            return bound
            
        first = findBound(True)
        # Early exit if target is not in nums at all
        if first == -1:
            return [-1, -1]
            
        last = findBound(False)
        return [first, last]
