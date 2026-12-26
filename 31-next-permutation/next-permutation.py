class Solution(object):
    def nextPermutation(self, nums):
        n = len(nums)
        i = n - 2
        
        # 1. Find the first index from the right where nums[i] < nums[i + 1]
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
            
        # 2. If such a pivot exists, find the rightmost element greater than nums[i] and swap
        if i >= 0:
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
            
        # 3. Reverse the descending suffix from i + 1 to the end to get the smallest order
        left, right = i + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
